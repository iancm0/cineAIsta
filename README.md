<p align="center"><img src="assets/capa.png" alt="cineAIsta: vídeo de produto feito por código" width="100%"></p>

# cineAIsta

Skill para agentes de IA (Claude Code, Codex, Antigravity) criarem **vídeo profissional de produto por código e edição**. Não usa geradores de vídeo por IA: logo, rótulo, número e texto vêm dos arquivos reais da marca.

Você entrega a referência e o conteúdo. A skill pergunta o que importa sobre a marca, lê a referência, propõe a ideia, monta, critica e corrige.

![Quadros dos três modelos em código, com marca fictícia](assets/exemplos.png)

## Instalar
Copie a pasta `skills/cineaista` para:

| Agente | Destino |
|---|---|
| Claude Code | `~/.claude/skills/cineaista` ou `<projeto>/.claude/skills/cineaista` |
| Codex e Antigravity | `<projeto>/.agents/skills/cineaista` |

Depois peça: *"use a cineaista para fazer o vídeo de lançamento deste produto"* e anexe a referência.

## O que ela precisa
- Python 3.10+, FFmpeg com `ffprobe` e `libx264` no PATH, Google Chrome e `playwright` para Python
- Blender 5.3 para produto em 3D (opcional; com placa RTX o render fica muito mais rápido)

## O que vem dentro
| Pasta | Conteúdo |
|---|---|
| `SKILL.md` | O fluxo: entender, ler a referência, propor, montar, criticar e entregar |
| `referencias/` | Vídeo de produto, estilo da casa, 3D, técnicas, som, qualidade e entrevista |
| `banco/` | Pesquisa com links: estúdios, comerciais analisados, técnicas, bancos de imagem e licenças |
| `scripts/` | Três modelos animados, analisador de referência e `render.py` (HTML para MP4) |
| `scripts/3d/` | Estúdio no Blender, lata de exemplo e pêssego realista |
| `marcas/` | Modelo de ficha. As fichas preenchidas ficam só no seu computador |

## Testar
```bash
cd skills/cineaista/scripts
mkdir saida
python render.py demo-maxima.html saida/folha.png --folha 24
python render.py demo-maxima.html saida/demo.mp4
blender -b --python-exit-code 1 -P 3d/exemplo_produto.py -- saida/produto.png
```

<p align="center"><img src="assets/exemplo-3d.png" alt="Lata de exemplo com pêssego em 3D" width="320"></p>

## Uso responsável
As referências servem para estudar técnica, não para copiar obra, trilha, frase ou visual de outra marca. As marcas citadas pertencem aos seus donos. TOMBO é uma marca inventada para os exemplos. Confira a licença de cada foto, fonte e música antes de publicar.
