"""Análise local de referências curtas. Requer Python 3.10+, ffmpeg e ffprobe."""
import argparse
import array
import csv
import json
import math
from collections import Counter
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile


def run(*args, data=None, cwd=None):
    return subprocess.run(args, input=data, stdout=subprocess.PIPE, cwd=cwd,
                          check=True).stdout


def probe(src, *options):
    return json.loads(run("ffprobe", "-v", "error", *options, "-of", "json", str(src)))


def save(path, value):
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)


def audio(cmd, out, offset):
    # 80 amostras a 8 kHz = janela de 10 ms.
    samples = array.array("h", run(*cmd, "-map", "0:a:0", "-ac", "1", "-ar", "8000",
                                   "-f", "s16le", "-"))
    if sys.byteorder != "little":
        samples.byteswap()
    levels, flux = [], []
    with (out / "volume.csv").open("x", newline="", encoding="utf-8") as f:
        table = csv.writer(f)
        table.writerow(["s", "rms_dBFS"])
        for i in range(0, len(samples), 80):
            chunk = samples[i:i+80]
            rms = math.sqrt(sum(x*x for x in chunk)/len(chunk))/32768
            flux.append(max(0, rms - statistics.mean(levels[-5:] or [0])))
            levels.append(rms)
            table.writerow([round(offset+i/8000, 6), round(20*math.log10(max(1e-6, rms)), 2)])
    threshold = max(.001, statistics.median(flux)*4, max(flux, default=0)*.12)
    hits = []
    for i, x in enumerate(flux):
        if x >= threshold and x == max(flux[max(0,i-3):i+4]):
            if not hits or i-hits[-1] >= 22:
                hits.append(i)
            elif x > flux[hits[-1]]:
                hits[-1] = i
    beats = [round(offset+i/100, 6) for i in hits]
    save(out/"ataques.json", beats)
    gaps = [b-a for a, b in zip(hits, hits[1:])]
    valid = [d for d in gaps if 30 <= d <= 100]
    period = max(valid, key=lambda d: sum(abs(x-d)<=3 for x in valid), default=0)
    group = [x for x in valid if abs(x-period)<=3]
    bpm = round(6000/statistics.mean(group), 2) if len(group)>=max(3,len(gaps)*.4) else None
    return dict(bpm_estimado=bpm, ataques_s=beats[:64], total_ataques=len(hits),
                intervalos_compativeis=len(group), envelope="volume.csv", todos="ataques.json")


# Dígitos 3x5 para não depender de fontes ou de drawtext.
DIGITS = ("75557","26227","71747","71717","55711","74717","74757","71111","75757","75717")


def sheet(cmd, out, indices, w, h):
    cols = min(5, len(indices))
    width = cols*w
    height = math.ceil(len(indices)/cols)*(h+22)
    canvas = bytearray(width*height*3)
    expr = "+".join(f"eq(n,{i})" for i in indices)
    frames = run(*cmd, "-map", "0:v:0", "-vf", f"select='{expr}',scale={w}:{h}",
                 "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-")
    if len(frames) != len(indices)*w*h*3:
        raise ValueError("A folha não corresponde aos quadros pedidos.")
    for k, n in enumerate(indices):
        left, top = k%cols*w, k//cols*(h+22)
        for y in range(h):
            p = ((top+y)*width+left)*3
            q = (k*h+y)*w*3
            canvas[p:p+w*3] = frames[q:q+w*3]
        for j, digit in enumerate(str(n)):
            for y, row in enumerate(DIGITS[int(digit)]):
                for x in range(3):
                    if int(row) & (4 >> x):
                        for dy in range(3):
                            p = ((top+h+3+y*3+dy)*width+left+5+j*12+x*3)*3
                            canvas[p:p+9] = b"\xff"*9
    run("ffmpeg","-v","error","-n","-f","rawvideo","-pix_fmt","rgb24","-s",
        f"{width}x{height}","-i","-","-frames:v","1","contato.png", data=canvas,cwd=out)


def find_cuts(diffs, hists, sens):
    """Diferença absoluta e relativa aos vizinhos: também acha corte em cena escura."""
    def ratio(values, i):
        near = [values[j] for j in range(max(1,i-6),min(len(values),i+7)) if abs(i-j)>1]
        return values[i]/max(.004, statistics.median(near) if near else 0)
    score = [m+.35*h for m,h in zip(diffs,hists)]
    found = []
    for i in range(1,len(diffs)):
        m, h = diffs[i]*sens, hists[i]*sens
        hit = (m>=.20 or (m>=.14 and h>=.45) or (m>=.055 and ratio(diffs,i)>=4)
               or (m>=.04 and h>=.35 and ratio(hists,i)>=4))
        # Um corte por grupo de quadros vizinhos.
        if hit and score[i]==max(score[max(1,i-3):i+4]) and (not found or i-found[-1]>3):
            found.append(i)
    return found


def number(value, default):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def analyze(args):
    src = args.video.resolve(strict=True)
    meta = probe(src, "-show_streams", "-show_format")
    v = next(s for s in meta["streams"] if s["codec_type"]=="video")
    a = next((s for s in meta["streams"] if s["codec_type"]=="audio"), None)
    raw = probe(src, "-select_streams","v:0","-show_frames","-show_entries",
                "frame=best_effort_timestamp_time,duration_time")["frames"]
    start = float(raw[0]["best_effort_timestamp_time"])
    times = [round(float(f["best_effort_timestamp_time"])-start, 6) for f in raw]
    out = Path(tempfile.mkdtemp(prefix="analise-",dir=args.destino.resolve(strict=True)))
    print(out, flush=True)
    save(out/"tecnica.json",meta)
    cmd = ["ffmpeg","-nostdin","-v","error","-n","-i",str(src)]
    # Diferença RGB também detecta trocas entre cores de luminância semelhante.
    size = 48*48*3
    # Lê um quadro por vez: vídeo longo não enche a memória.
    leitor = subprocess.Popen([*cmd,"-map","0:v:0","-vf","scale=48:48:flags=area",
                 "-fps_mode","passthrough","-pix_fmt","rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE)
    colors = Counter()
    diffs, hists, old = [0.0], [0.0], None
    cuts, selected = [], set()
    prev = None
    for i, t in enumerate(times):
        frame = leitor.stdout.read(size)
        if len(frame) != size:
            leitor.kill()
            raise ValueError("Divergência entre o número de quadros do ffprobe e do ffmpeg.")
        hist = [0]*24
        for c in range(3):
            for value, count in Counter(frame[c::3]).items():
                hist[c*8+value//32] += count
        if prev is not None:
            diffs.append(sum(abs(x-y) for x,y in zip(frame,prev))/(size*255))
            hists.append(sum(abs(x-y) for x,y in zip(hist,old))/(2*size))
        prev, old = frame, hist
        for j in range(0,size,39):
            colors[tuple(c//32 for c in frame[j:j+3])] += 1
    sobra = leitor.stdout.read(1)
    if sobra:
        leitor.kill()
    leitor.stdout.close()
    if leitor.wait() or sobra:
        raise ValueError("Divergência entre o número de quadros do ffprobe e do ffmpeg.")
    for i in find_cuts(diffs,hists,args.sensibilidade):
        trio = list(range(i-1,min(i+2,len(times))))
        selected.update(trio)
        cuts.append(dict(frame=i,s=times[i],diferenca=round(diffs[i],4),
                         quadros=[f"f{n:07}.png" for n in trio]))
    save(out/"cortes.json",cuts)
    if selected:
        # Filtro em arquivo evita o limite de caracteres da linha de comando do Windows.
        expr = "+".join(f"eq(n,{i})" for i in sorted(selected))
        with (out/"selecao.txt").open("x", encoding="ascii") as f:
            f.write(f"select='{expr}'")
        def extract(option):
            run(*cmd,"-map","0:v:0",option,"selecao.txt","-fps_mode","passthrough",
                "-start_number","0","tmp%07d.png",cwd=out)
        try:
            extract("-/filter:v")  # FFmpeg 7 ou mais novo
        except subprocess.CalledProcessError:
            extract("-filter_script:v")  # versões anteriores
        for j,i in enumerate(sorted(selected)):
            (out/f"tmp{j:07}.png").rename(out/f"f{i:07}.png")
    indices = sorted({round(i*(len(times)-1)/29) for i in range(30)})
    ratio = v["width"]/v["height"]
    sar = v.get("sample_aspect_ratio","1:1")
    if sar not in ("N/A","0:1"):
        x,y = map(int,sar.split(":"))
        if x > 0 and y > 0:
            ratio *= x/y
    if any(abs(number(s.get("rotation"),0))%180==90 for s in v.get("side_data_list",[])):
        ratio = 1/ratio
    sheet(cmd,out,indices,max(96,round(min(320,320*ratio))),max(1,round(min(320,320/ratio))))
    sound = audio(cmd,out,number(a.get("start_time"),start)-start) if a else None
    summary = dict(fonte=src.name, largura_codificada=v["width"],altura_codificada=v["height"],
                   fps_medio=v["avg_frame_rate"],frames=len(times),ultimo_pts_s=times[-1],
                   duracao_container_s=meta["format"].get("duration"),codec=v["codec_name"],
                   folha_frames_s=[[i,times[i]] for i in indices],sensibilidade=args.sensibilidade,
                   total_cortes=len(cuts),cortes_frame_s=[[c["frame"],c["s"]] for c in cuts[:80]],
                   todos_cortes="cortes.json",paleta_aproximada=[
                       ["#"+"".join(f"{c*32+16:02X}" for c in key),round(count/colors.total(),4)]
                       for key,count in colors.most_common(8)],audio=sound)
    save(out/"resumo.json",summary)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--destino",type=Path,default=Path.cwd(),help="Pasta pai existente")
    parser.add_argument("--sensibilidade",type=float,default=1,
                        help="Maior que 1 acha mais cortes; menor que 1 acha menos")
    args = parser.parse_args()
    if not .2 <= args.sensibilidade <= 5:
        parser.error("Use sensibilidade entre 0.2 e 5.")
    try:
        analyze(args)
    except (OSError, subprocess.CalledProcessError, KeyError, ValueError, StopIteration, IndexError) as exc:
        sys.exit(f"Análise incompleta. Confira mídia, timestamps, destino e FFmpeg. {exc}")
