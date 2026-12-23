<p align="center"><img src="assets/capa.png" alt="cineAIsta: vídeo de produto feito por código" width="100%"></p>

# cineAIsta

Skill para Claude, GPT e Gemini criarem **vídeo profissional de produto por código e edição**. Não usa geradores de vídeo por IA: logo, rótulo, número e texto vêm dos arquivos reais da marca.

Você manda imagens do produto, uma referência e responde a um briefing curto. A skill escolhe estilo e música com a cara do produto, monta, mostra a prévia, corrige e entrega.

![Quadros do modelo de lançamento, com marca fictícia](assets/lancamento.png)

## Plataforma recomendada: um agregador de IAs
Use a skill em um agregador que rode agentes de várias empresas, como o [T3 Code](https://t3.codes) (código aberto). O melhor resultado vem da soma: um agente dirige e monta, o Gemini assiste e **ouve**, e um modelo de outra empresa critica o vídeo antes da entrega.

| Papel | Quem costuma fazer |
|---|---|
| Direção, roteiro, código e 3D | Claude ou GPT |
| Ouvir referências, música e voz; assistir ao vídeo | Gemini |
| Conferência final | Modelo de empresa diferente de quem montou |

O agregador usa as contas que você já tem em cada serviço. Com um agente só a skill também funciona, mas a escuta e a segunda opinião viram etapas manuais.

## Instalar
```bash
git clone https://github.com/iancm0/cineAIsta.git
cd cineAIsta
python instalar.py                              # copia para Claude, GPT e Gemini
python skills/cineaista/scripts/preparar.py     # mostra o que falta no computador
python -m pip install -r skills/cineaista/requirements.txt
```

| Agente | Pasta | Como chamar |
|---|---|---|
| Claude Code | `~/.claude/skills/cineaista` | `/cineaista` |
| GPT (Codex) | `~/.agents/skills/cineaista` | `$cineaista` |
| Gemini CLI e Antigravity | `~/.agents/skills/cineaista` | pelo assunto ou `/cineaista` no Antigravity |

Programas: Python 3.10+, Google Chrome e FFmpeg. Blender para 3D; com placa RTX fica muito mais rápido.

## Como funciona
1. **Briefing com imagens:** produto de frente, logo, referência, benefícios e música.
2. **Produto parado:** você aprova a embalagem antes de animar.
3. **Prévia do filme inteiro com som.**
4. **Render final**, conferência técnica e crítica por outro modelo.

Do briefing à entrega, um modelo que ouve áudio avalia as referências, a música e a prévia: `referencias/escuta.md`.

## O que vem dentro
| Pasta | Conteúdo |
|---|---|
| `SKILL.md` | O fluxo e os pontos de aprovação |
| `referencias/` | Briefing, 10 estilos, música, caso prático, 3D, técnicas e qualidade |
| `biblioteca/` | 35 referências em folhas de quadros, organizadas por estilo em `referencias/biblioteca.md` |
| `scripts/` | 4 modelos animados e os programas: imagens, logo, música, render e conferência |
| `scripts/3d/` | Estúdio no Blender, lata, fruta e tomadas animadas |
| `banco/` | Pesquisa com links: estúdios, comerciais, técnicas, bancos e licenças |
| `marcas/` | Modelo de ficha. As preenchidas ficam só no seu computador |

![Outros modelos em código](assets/exemplos.png)

## Uso responsável
As referências servem para estudar técnica, não para copiar obra, trilha, frase ou visual de outra marca. As marcas citadas pertencem aos seus donos. **A pasta `biblioteca/` tem folhas de quadros de vídeos de terceiros, só para estudo de técnica, com link para cada original em `referencias/biblioteca.md`. Os direitos são dos autores e das marcas; não reutilize os quadros em peças. É titular e quer que uma imagem saia? Abra uma issue.** TOMBO é uma marca inventada para os exemplos. Confira a licença de cada foto, fonte e música antes de publicar.
