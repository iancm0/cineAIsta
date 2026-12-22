"""Transforma uma pagina HTML com window.seek(segundos) em MP4 ou folha de quadros.
uso: python render.py pagina.html saida.mp4 [--fps 30] [--dur 15] [--de 0] [--ate 15] [--som trilha.mp3 --som-inicio 8.6]
     python render.py pagina.html folha.png --folha 24
--partes 3 divide o trabalho em 3 janelas ao mesmo tempo. --query "seq=../saida/3d" passa opcoes para a pagina. --invisivel nao abre janela.
Precisa de playwright (com Google Chrome) e ffmpeg. Se a pagina tiver window.quadro(segundos), ele e usado."""
import argparse, base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
q = argparse.ArgumentParser(); q.add_argument('pagina'); q.add_argument('saida'); q.add_argument('--fps', type=int, default=30); q.add_argument('--dur', type=float); q.add_argument('--de', type=float, default=0); q.add_argument('--ate', type=float)
q.add_argument('--som'); q.add_argument('--som-inicio', type=float, default=0); q.add_argument('--folha', type=int, default=0); q.add_argument('--largura', type=int, default=1080); q.add_argument('--altura', type=int, default=1920); q.add_argument('--partes', type=int, default=1); q.add_argument('--query', default=''); q.add_argument('--grao', type=int, default=2); q.add_argument('--invisivel', action='store_true'); a = q.parse_args()
SOM = lambda n: ['-af', f'afade=t=out:st={max(0, n/a.fps-1)}:d=1,loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.76:level=0:attack=2:release=60,apad', '-c:a', 'aac', '-b:a', '256k', '-t', str(n/a.fps)]
if a.partes > 1 and not a.folha:   # varias janelas; cada uma faz um trecho e no fim tudo e juntado sem recomprimir
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome', headless=True, args=['--allow-file-access-from-files']); g = b.new_page(); g.goto(pathlib.Path(a.pagina).resolve().as_uri()+'?ui=0'+('&'+a.query if a.query else '')); g.wait_for_function('!!window.seek'); dur = a.dur or g.evaluate('window.DUR||window.DURACAO||0') or sys.exit('informe --dur'); b.close()
    fim = min(a.ate or dur, dur); n = round((fim-a.de)*a.fps); S = pathlib.Path(a.saida); c = [n*k//a.partes for k in range(a.partes+1)]; F = [S.with_name(f'_parcial-{k}-{S.name}') for k in range(a.partes)]; lista = S.with_name(f'_parcial-{S.stem}.txt'); junto = S.with_name('_parcial-'+S.name)
    base = [sys.executable, __file__, a.pagina]; op = ['--fps', str(a.fps), '--dur', str(dur), '--largura', str(a.largura), '--altura', str(a.altura), '--grao', str(a.grao), '--query', a.query]+(['--invisivel'] if a.invisivel else [])
    try:
        R = [subprocess.Popen(base+[str(f)]+op+['--de', repr(a.de+c[k]/a.fps), '--ate', repr(a.de+c[k+1]/a.fps)]) for k, f in enumerate(F)]
        if any([r.wait() for r in R]): sys.exit('uma das partes falhou')
        lista.write_text(''.join(f"file '{f.name}'\n" for f in F), encoding='utf8')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lista)]+(['-ss', str(a.som_inicio+a.de), '-t', str(n/a.fps), '-i', a.som, '-map', '0:v', '-map', '1:a']+SOM(n) if a.som else [])+['-c:v', 'copy', '-movflags', '+faststart', str(junto)], check=True); junto.replace(S)
    finally: [x.unlink(missing_ok=True) for x in F+[lista, junto]]
    print(n, 'quadros em', a.partes, 'partes'); sys.exit()
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=a.invisivel, args=['--allow-file-access-from-files']); g = b.new_page(viewport={'width': a.largura, 'height': a.altura}); erros = []; g.on('pageerror', lambda e: erros.append(str(e)))
    g.goto(pathlib.Path(a.pagina).resolve().as_uri()+'?ui=0'+('&'+a.query if a.query else '')); g.wait_for_function('!!window.seek'); g.evaluate('document.fonts.ready')
    dur = a.dur or g.evaluate('window.DUR||window.DURACAO||0') or sys.exit('informe --dur'); fim = min(a.ate or dur, dur); sozinho = g.evaluate("document.querySelectorAll('canvas').length===1&&!window.quadro")
    n = a.folha or round((fim-a.de)*a.fps); T = [a.de+(fim-a.de)*(i+.5)/n for i in range(n)] if a.folha else [a.de+(i+.5)/a.fps for i in range(n)]
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(a.fps), '-c:v', 'png', '-i', '-']
    if a.folha: cmd += ['-vf', f'scale=240:-1,tile=8x{-(-n//8)}:padding=4', '-frames:v', '1', a.saida]
    else:
        if a.som: cmd += ['-ss', str(a.som_inicio+a.de), '-t', str(n/a.fps), '-i', a.som]+SOM(n)
        cmd += ['-vf', 'scale=out_color_matrix=bt709:out_range=tv,'+(f'noise=alls={a.grao}:allf=t,' if a.grao else '')+'format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-movflags', '+faststart', a.saida]
    saida = pathlib.Path(a.saida); parcial = saida.with_name('_parcial-'+saida.name); cmd[-1] = str(parcial)
    # prazo de 60 s por quadro: pagina travada vira erro em vez de esperar para sempre
    prazo = "const lim=(p)=>Promise.race([p,new Promise((_,e)=>setTimeout(()=>e(new Error('quadro passou de 60 s')),60000))]);"
    f = subprocess.Popen(cmd, stdin=subprocess.PIPE); ok = False
    try:
        for t in T:
            if sozinho: d = base64.b64decode(g.evaluate("async t=>{"+prazo+"await lim(seek(t));return document.querySelector('canvas').toDataURL('image/png').split(',')[1]}", t))
            else: g.evaluate('async t=>{'+prazo+'await lim((window.quadro||window.seek)(t))}', t); d = g.screenshot(type='png')
            f.stdin.write(d)
        f.stdin.close(); ok = f.wait() == 0
    finally:
        if not ok:
            if f.poll() is None: f.kill()
            f.wait(); parcial.unlink(missing_ok=True)
    b.close()
if ok and not erros: parcial.replace(saida)
else: parcial.unlink(missing_ok=True); print('NAO SALVO: a pagina ou o ffmpeg deu erro')
print(n, 'quadros', 'erros:', erros or 'nenhum'); sys.exit(0 if ok and not erros else 1)
