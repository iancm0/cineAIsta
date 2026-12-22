# Ferramentas

Comece por `python scripts/preparar.py`. Ele só confere e mostra o comando do que falta. **Peça OK antes de instalar.** Pacotes do Python: `python -m pip install -r requirements.txt`.

| Preciso | Obrigatório? | Sem isso |
|---|---|---|
| Python 3.10+, numpy, pillow, playwright | Sim | Só entrego HTML e roteiro |
| Google Chrome | Sim | Abrir o HTML em outro navegador, sem gerar MP4 |
| FFmpeg com ffprobe e libx264 | Sim | HTML com prévia no navegador |
| Blender 4.5+ (testado no 5.3) | Para 3D | Foto recortada em alta |
| Placa RTX | Não | 3D no processador, muitas vezes mais lento |
| pymupdf, svgelements | Para logo em PDF ou SVG | Logo em PNG oficial de alta |
| Fontes e vetores da marca | Sim, de quem tem licença | Fonte livre parecida, avisando |

## O caminho completo
Rode dentro de `scripts/`. Saídas vão para uma pasta do projeto, não para a pasta da skill.

| Etapa | Comando |
|---|---|
| 1. Computador | `python preparar.py` |
| 2. Imagens recebidas | `python material.py conferir <pasta>` |
| 3. Logo oficial | `python marca.py logo.pdf --nome LOGO_MARCA` (e `--nome LOGO_NOVA` para o nome novo). Copie os `.js` ao lado do HTML e ative as duas linhas no alto do modelo |
| 4. Forma do produto | `python material.py silhueta packshot.png` |
| 5. Posições do rótulo | `python material.py desenrolar packshot.png --topo 0.3 --base 0.52` |
| 6. Música | `python trilha.py medir musica.mp3 --batidas 42` |
| 7. Produto parado | `blender -b --python-exit-code 1 -P 3d/exemplo_produto.py -- produto.png` |
| 8. Efeitos | `python trilha.py mixar mapa.json <projeto>/som.wav` |
| 9. Conferência | `python conferir_video.py <projeto>/final.mp4 --dur <segundos>` |

O **BPM medido na etapa 6 é o mesmo em tudo**: 3D, página e mapa de efeitos. Exemplo com 139 BPM e música começando em 8,68 s:

**Prévia** (rascunho rápido)
```
blender -b --python-exit-code 1 -P 3d/tomadas.py -- todas <projeto>/previa --escala 40 --passo 3 --amostras 24 --bpm 139
python render.py <projeto>/video.html <projeto>/previa.mp4 --partes 3 --query "seq=previa&passo=3&bpm=139" --som musica.mp3 --som-inicio 8.68
```

**Final** (tamanho inteiro, todos os quadros, pasta nova)
```
blender -b --python-exit-code 1 -P 3d/tomadas.py -- todas <projeto>/final3d --escala 100 --passo 1 --amostras 56 --bpm 139
python render.py <projeto>/video.html <projeto>/final.mp4 --partes 3 --query "seq=final3d&passo=1&bpm=139" --som <projeto>/som.wav
```
- Na placa RTX: `CINEAISTA_GPU=1` antes do Blender e `--amostras 256`.
- `som.wav` já sai cortado e no tempo: **sem** `--som-inicio`. Quem usa a música direto, sem efeitos, mantém `--som-inicio`.
- Trocou rótulo, forma ou luz: use outra pasta. O programa recusa misturar com quadros antigos.

`seq` é relativo à página HTML. Copie o modelo para a pasta do projeto antes de editar. Variável no Windows: `$env:CINEAISTA_GPU=1`.

## Dois computadores
Copie a pasta para o que tem a placa, rode com `--parte 0/2` em um e `--parte 1/2` no outro, ou tudo na RTX. Os quadros voltam por pasta compartilhada. Cada quadro só aparece quando está inteiro, então dá para copiar durante o render.

## Memória e tempo
3 partes no Chrome usam cerca de 1,5 GB. Render longo roda em segundo plano. Meça um quadro, multiplique e informe a previsão antes de começar.
