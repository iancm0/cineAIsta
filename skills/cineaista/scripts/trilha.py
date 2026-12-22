"""Trilha e efeitos. Precisa de numpy e ffmpeg.
  python trilha.py medir musica.mp3 [--batidas 42]      BPM, grade, trechos bons para comecar e viradas
  python trilha.py mixar mapa.json saida.wav            trilha + efeitos no tempo certo
mapa.json: {"trilha":"m.mp3","inicio":8.63,"bpm":120,"batidas":42,"efeitos":[{"arquivo":"impacto.wav","batida":6,"ganho_db":-6}]}"""
import json, pathlib, subprocess, sys
import numpy as np
SR, PULO, N = 22050, 256, 1024; ATRASO = N/2/SR+.012  # aferido com batida sintetica
def onda(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def medir(f, batidas):
    y = onda(f); n = (len(y)-N)//PULO
    if n < 400: sys.exit('trilha curta demais para medir (minimo 5 s)')
    if y.std() < 1e-4: sys.exit('trilha em silencio: nao ha batida para medir')
    jan = np.hanning(N).astype(np.float32); at, gr, en = [], [], []; ant = None
    for i in range(0, n, 2000):
        S = np.abs(np.fft.rfft(y[np.arange(i, min(n, i+2000))[:, None]*PULO+np.arange(N)]*jan)); en.append((S**2).sum(1)); L = np.log1p(20*S); D = np.maximum(0, np.diff(L, axis=0, prepend=L[:1] if ant is None else ant)); ant = L[-1:]; at.append(D.mean(1)); gr.append(D[:, 1:8].mean(1))
    at, gr, en = map(np.concatenate, (at, gr, en)); T = SR/PULO; w = int(T*.5) | 1; e = at/at.std()+gr/gr.std(); e = np.maximum(0, e-np.convolve(e, np.ones(w)/w, 'same')); t = np.arange(n)
    # forca de cada andamento = quanto a energia se repete naquele periodo (projecao de Fourier no proprio ataque)
    b = np.arange(70, 181, .05); forca = np.array([abs(np.exp(-2j*np.pi*t*v/60/T)@e)+.5*abs(np.exp(-4j*np.pi*t*v/60/T)@e) for v in b])*np.exp(-.5*(np.log2(b/120)/.9)**2); bpm = float(b[forca.argmax()])
    v = np.linspace(bpm-.05, bpm+.05, 41); bpm = float(v[np.argmax([abs(np.exp(-2j*np.pi*t*q/60/T)@e) for q in v])]); per = 60/bpm
    clareza = max(abs(np.exp(-2j*np.pi*t*bpm*k/60/T)@e) for k in (1, 2))/e.sum()  # 0 = ruido, 1 = so batida
    if clareza < max(.12, .7/(n/T)**.5): print(f'AVISO: pulso fraco (clareza {clareza:.2f}). O BPM abaixo pode ser falso; so use se bater de ouvido.')
    if batidas*per > n/T: sys.exit(f'BPM {bpm:.2f}, mas {batidas} batidas pedem {batidas*per:.1f} s e a trilha tem {n/T:.1f} s. Use menos --batidas ou outra faixa.')
    o = np.interp; fs = np.linspace(0, per, 200, endpoint=False); G = np.arange(0, n/T-per, per); fase = float(fs[np.argmax([o((G+q)*T, t, e).sum() for q in fs])])+ATRASO
    outros = sorted({round(float(b[i]), 1) for i in np.argsort(forca)[::-1][:4000:200] if abs(b[i]/bpm-1) > .03})[:4]
    print(f'BPM {bpm:.2f}  batida {per:.4f} s = {per*30:.2f} quadros a 30 fps  primeira batida {fase:.3f} s'); print('outros andamentos possiveis:', outros or 'nenhum forte', '(metade ou dobro pode ser o certo: confira de ouvido)')
    def fino(i0):  # refaz andamento e fase so no trecho escolhido: erro pequeno na musica inteira vira quadro fora no fim
        a0 = max(0, int((i0-per/2-ATRASO)*T)); a1 = min(n, int((i0+batidas*per)*T)); tt = np.arange(a0, a1); z = e[a0:a1]; bs = np.arange(bpm-.4, bpm+.4, .01); q = float(bs[np.argmax([abs(np.exp(-2j*np.pi*tt*v/60/T)@z) for v in bs])]); pp = 60/q
        c = np.linspace(i0-per/2, i0+per/2, 300); g = np.arange(batidas)*pp; return q, float(c[np.argmax([np.interp((x-ATRASO+g)*T, tt, z, 0, 0).sum() for x in c])])
    K = np.arange(int((n/T-fase)/per)); E = np.array([10*np.log10(en[int(max(0, (fase+k*per-ATRASO)*T)):int((fase+(k+1)*per)*T)+1].mean()+1e-9) for k in K]); dur = batidas
    virada = [(E[k:k+4].mean()-E[k-4:k].mean(), k) for k in range(4, len(K)-4)]; virada.sort(reverse=True); vs = []
    for d, k in virada:
        if d > 1.5 and all(abs(k-q) >= 8 for _, q in vs): vs.append((d, k))
        if len(vs) == 6: break
    print('viradas (energia sobe):'); [print(f'  {fase+k*per:7.3f} s  +{d:.1f} dB') for d, k in sorted(vs, key=lambda q: q[1])] or print('  nenhuma clara')
    print(f'inicios sugeridos para {dur} batidas ({dur*per:.2f} s), com virada na batida 6 a 8:'); ok = 0
    for d, k in vs:
        for r in (8, 6):
            if k-r >= 0 and k-r+dur <= len(K): q, i0 = fino(fase+(k-r)*per); print(f'  inicio {i0:.3f} s  BPM {q:.2f} no trecho  virada na batida {r}'); ok = 1; break
    if not ok: print(f'  inicio {fase:.3f} s (sem virada clara que caiba)')
    print('Medido, nao escutado: a pessoa precisa ouvir e confirmar.')
def mixar(mapa, saida):
    p = pathlib.Path(mapa); m = json.loads(p.read_text(encoding='utf8')); per = 60/m['bpm']; dur = m['batidas']*per; ent = ['-ss', str(m.get('inicio', 0)), '-t', str(dur), '-i', str(p.parent/m['trilha'])]; F = [f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={m.get('ganho_db', 0)}dB,apad,atrim=0:{dur}[t]"]; tag = '[t]'
    for i, e in enumerate(m.get('efeitos', []), 1):
        s = e['batida']*per-e.get('antecipa', 0)
        if not 0 <= s < dur: sys.exit(f"efeito fora do video: {e}")
        ent += ['-i', str(p.parent/e['arquivo'])]; F.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={e.get('ganho_db', -6)}dB,adelay={round(s*1000)}:all=1[e{i}]"); tag += f'[e{i}]'
    n = len(m.get('efeitos', []))+1; F.append(f"{tag}amix=inputs={n}:duration=first:normalize=0,atrim=0:{dur},afade=t=out:st={max(0, dur-1)}:d=1,alimiter=limit=0.89:level=0[s]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', ';'.join(F), '-map', '[s]', '-c:a', 'pcm_s16le', saida], check=True); print(saida, f'{dur:.3f} s, {n-1} efeitos')
if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == 'medir': medir(a[1], int(a[a.index('--batidas')+1]) if '--batidas' in a else 42)
    elif len(a) == 3 and a[0] == 'mixar': mixar(a[1], a[2])
    else: sys.exit(__doc__)
