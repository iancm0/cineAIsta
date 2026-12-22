"""Transforma uma pagina HTML com window.seek(segundos) em MP4 ou folha de quadros.
uso: python render.py pagina.html saida.mp4 [--fps 30] [--dur 15] [--de 0] [--ate 15] [--som trilha.mp3 --som-inicio 8.6]
     python render.py pagina.html folha.png --folha 24
Precisa de playwright (com Google Chrome) e ffmpeg. Se a pagina tiver window.quadro(segundos), ele e usado."""
import argparse, base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
q = argparse.ArgumentParser(); q.add_argument('pagina'); q.add_argument('saida'); q.add_argument('--fps', type=int, default=30); q.add_argument('--dur', type=float); q.add_argument('--de', type=float, default=0); q.add_argument('--ate', type=float)
q.add_argument('--som'); q.add_argument('--som-inicio', type=float, default=0); q.add_argument('--folha', type=int, default=0); q.add_argument('--largura', type=int, default=1080); q.add_argument('--altura', type=int, default=1920); a = q.parse_args()
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=False); g = b.new_page(viewport={'width': a.largura, 'height': a.altura}); erros = []; g.on('pageerror', lambda e: erros.append(str(e)))
    g.goto(pathlib.Path(a.pagina).resolve().as_uri()+'?ui=0'); g.wait_for_function('!!window.seek'); g.evaluate('document.fonts.ready')
    dur = a.dur or g.evaluate('window.DUR||window.DURACAO||0') or sys.exit('informe --dur'); fim = min(a.ate or dur, dur); sozinho = g.evaluate("document.querySelectorAll('canvas').length===1&&!window.quadro")
    n = a.folha or round((fim-a.de)*a.fps); T = [a.de+(fim-a.de)*(i+.5)/n for i in range(n)] if a.folha else [a.de+(i+.5)/a.fps for i in range(n)]
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(a.fps), '-c:v', 'png', '-i', '-']
    if a.folha: cmd += ['-vf', f'scale=240:-1,tile=8x{-(-n//8)}:padding=4', '-frames:v', '1', a.saida]
    else:
        if a.som: cmd += ['-ss', str(a.som_inicio+a.de), '-t', str(n/a.fps), '-i', a.som, '-af', f'afade=t=out:st={max(0, n/a.fps-1)}:d=1,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,apad', '-c:a', 'aac', '-b:a', '256k', '-t', str(n/a.fps)]
        cmd += ['-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-movflags', '+faststart', a.saida]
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
if ok: parcial.replace(saida)
print(n, 'quadros', 'erros:', erros or 'nenhum'); sys.exit(0 if ok and not erros else 1)
