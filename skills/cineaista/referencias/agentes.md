# Claude, GPT e Gemini

A skill segue o padrão aberto Agent Skills: a mesma pasta serve para os três. Conferido na documentação oficial em 21/12/2026.

## Onde colocar
| Agente | Para todos os projetos | Só neste projeto | Como chamar |
|---|---|---|---|
| Claude Code | `~/.claude/skills/cineaista` | `.claude/skills/cineaista` | `/cineaista` ou pelo assunto |
| GPT: Codex | `~/.agents/skills/cineaista` | `.agents/skills/cineaista` | `$cineaista` |
| GPT: app do ChatGPT no computador | pelo painel Skills | | `@cineaista` |
| Gemini CLI | `~/.agents/skills/cineaista` | `.agents/skills/cineaista` | pelo assunto; `/skills list` confere |
| Antigravity (Gemini) | `~/.agents/skills/cineaista` | `.agents/skills/cineaista` | `/cineaista` ou pelo assunto |

No Antigravity IDE separado, a pasta global é `~/.gemini/config/skills/`. **No Codex 0.176 ou mais novo, chame pelo nome:** o modelo recebe só o nome da skill, não a descrição.

## O que muda entre eles
| Tarefa | Claude | GPT | Gemini |
|---|---|---|---|
| Ver vídeo de referência | Não assiste: use `analisar_referencia.py` e abra a folha | O mesmo, salvo se a sua versão ler vídeo | Assiste direto; rode o analisador para ter tempos exatos |
| Abrir imagem | Ferramenta de leitura de arquivo | Ferramenta de ver imagem | Ferramenta de leitura de arquivo |
| Dividir trabalho | Subagentes | Subagentes, se disponíveis | Subagentes, se disponíveis |
| Rodar comando longo | Segundo plano | Sessão em segundo plano | Segundo plano |

Sem subagentes, faça as partes em sequência com o mesmo contrato. Para a crítica, abra uma conversa nova só com o vídeo e o briefing. De preferência, o crítico é de outra empresa.

Use o nome real da ferramenta que você tem. Se um passo pede algo que não existe aqui (ver imagem, rodar programa, navegador), diga qual passo ficou sem fazer.

## Sem terminal (chat comum ou computador restrito)
Anexe `SKILL.md`, `entrevista.md`, `estilos.md`, `musica.md`, `produto.md` e `demo-lancamento.html`. O modelo faz briefing, roteiro em batidas e HTML com prévia no navegador. O MP4 e o 3D ficam para um computador liberado.
