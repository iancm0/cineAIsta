"""Copia a skill para Claude, GPT (Codex) e Gemini neste computador. Nao instala programas.
uso: python instalar.py [--claude] [--gpt] [--gemini] [--projeto PASTA] [--mostrar]     sem opcao: os tres
Atualiza os arquivos da skill e nunca apaga nem troca fichas de marca que ja existem."""
import argparse, pathlib, shutil
q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); [q.add_argument('--'+x, action='store_true') for x in ('claude', 'gpt', 'gemini', 'mostrar')]; q.add_argument('--projeto'); a = q.parse_args()
O = pathlib.Path(__file__).resolve().parent/'skills'/'cineaista'; B = pathlib.Path(a.projeto).resolve() if a.projeto else pathlib.Path.home(); todos = not (a.claude or a.gpt or a.gemini); D = []
if a.claude or todos: D.append(B/'.claude/skills/cineaista')
if a.gpt or a.gemini or todos: D.append(B/'.agents/skills/cineaista')   # pasta comum a Codex, Gemini CLI e Antigravity
for d in D:
    n = 0
    for f in sorted(O.rglob('*')):
        r = f.relative_to(O)
        if f.is_dir() or '__pycache__' in r.parts or (r.parts[0] == 'marcas' and (d/r).exists()): continue
        n += 1
        if not a.mostrar: (d/r).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, d/r)
    print(('copiaria' if a.mostrar else 'copiados'), n, 'arquivos para', d)
print('Agora rode: python', D[0]/'scripts'/'preparar.py')
