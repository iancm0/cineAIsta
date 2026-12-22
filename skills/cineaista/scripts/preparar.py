"""Confere se o computador tem tudo para fazer o video. Nao instala nada: mostra o comando e quem usa decide.
uso: python preparar.py"""
import importlib.util, os, pathlib, platform, shutil, subprocess, sys
S = platform.system(); falta = []
def roda(*c):
    try: r = subprocess.run(c, capture_output=True, text=True, encoding='utf8', errors='replace', timeout=40); return r.stdout+r.stderr
    except Exception: return ''
def acha(*op):
    for o in op:
        if not o: continue
        w = shutil.which(o)
        if w: return w
        base = pathlib.Path(o)
        if base.is_absolute() and base.exists(): return str(base)
def diz(nome, ok, det, para, como=''):
    print(('OK    ' if ok else 'FALTA ')+f'{nome}: {det}');
    if not ok: falta.append((nome, para, como))
def cmd(win, mac, lin): return {'Windows': win, 'Darwin': mac}.get(S, lin)
v = sys.version_info; diz('Python 3.10 ou mais novo', v >= (3, 10), platform.python_version(), 'todos os scripts', cmd('winget install Python.Python.3.12', 'brew install python', 'sudo apt install python3 python3-pip'))
mods = {'numpy': 'numpy', 'PIL': 'pillow', 'playwright': 'playwright', 'pymupdf': 'pymupdf', 'svgelements': 'svgelements'}; nao = [p for m, p in mods.items() if not importlib.util.find_spec(m)]
diz('Pacotes do Python', not nao, 'todos' if not nao else 'faltam '+', '.join(nao), 'render, medidas e logos', f'"{sys.executable}" -m pip install '+' '.join(nao))
ff = acha('ffmpeg'); enc = roda('ffmpeg', '-hide_banner', '-encoders') if ff else ''; fil = roda('ffmpeg', '-hide_banner', '-filters') if ff else ''
bom = bool(ff) and 'libx264' in enc and all(f' {x} ' in fil for x in ('loudnorm', 'ebur128', 'freezedetect', 'scdet')) and bool(acha('ffprobe'))
diz('FFmpeg completo e ffprobe', bom, ff or 'nao encontrado', 'juntar quadros, som e conferencia', cmd('winget install Gyan.FFmpeg', 'brew install ffmpeg', 'sudo apt install ffmpeg'))
pf = [os.environ.get(k, '') for k in ('ProgramFiles', 'ProgramFiles(x86)', 'LOCALAPPDATA')]
ch = acha('google-chrome', 'google-chrome-stable', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', *[p+r'\Google\Chrome\Application\chrome.exe' for p in pf if p])
diz('Google Chrome', bool(ch), ch or 'nao encontrado', 'desenhar os quadros', cmd('winget install Google.Chrome', 'brew install --cask google-chrome', 'https://www.google.com/chrome/'))
bl = acha(os.environ.get('BLENDER'), 'blender', '/Applications/Blender.app/Contents/MacOS/Blender', *[str(x) for x in sorted(pathlib.Path(pf[0] or '/nao').glob('Blender Foundation/Blender */blender.exe'), reverse=True)])
ver = (roda(bl, '--version').splitlines() or ['?'])[0] if bl else 'nao encontrado'; num = [int(n) for n in ver.replace('Blender', '').split()[0].split('.')[:2]] if bl and ver.startswith('Blender') else [0]
diz('Blender 4.5 ou mais novo (testado no 5.3)', num >= [4, 5], f'{ver} {bl or ""}'.strip(), 'produto e ingrediente em 3D. Sem ele: foto recortada em alta', cmd('winget install BlenderFoundation.Blender', 'brew install --cask blender', 'https://www.blender.org/download/'))
g = roda('nvidia-smi', '--query-gpu=name,memory.total', '--format=csv,noheader').strip() if shutil.which('nvidia-smi') else ''; rtx = 'RTX' in g
print('INFO  Placa de video:', g or 'sem NVIDIA', '-> use CINEAISTA_GPU=1' if rtx else '-> 3D no processador: funciona, bem mais lento. Pergunte se ha outro computador com RTX')
d = shutil.disk_usage('.').free/2**30; print(f'INFO  Processador: {os.cpu_count()} nucleos; disco livre: {d:.0f} GB'+(' (pouco: separe 5 GB)' if d < 5 else ''))
if falta:
    print('\nPeca OK antes de instalar:'); [print(f'- {n} (para {p})\n    {c}') for n, p, c in falta]; sys.exit(1)
print('\nTudo pronto.')
