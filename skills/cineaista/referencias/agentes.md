# Claude, GPT e Gemini

A skill segue o padrão aberto Agent Skills: a mesma pasta serve para os três. Conferido na documentação oficial em 21/12/2026.

## Plataforma recomendada
Um agregador que rode agentes de várias empresas na mesma conversa, como o [T3 Code](https://t3.codes). Nenhum modelo faz tudo bem, e quem monta não enxerga os próprios erros.

| Papel | Quem | Quando |
|---|---|---|
| Direção, roteiro, montagem e 3D | Claude ou GPT | O projeto todo |
| Ouvido e olho em movimento | Gemini (`escuta.md`) | Referências, música, voz, prévia e final |
| Crítica e conferência final | Empresa diferente de quem montou | Prévia e entrega |

- No começo, veja quais agentes estão disponíveis e diga em uma linha quem fará cada papel. No T3 Code: `orchestrator_capabilities` e depois `delegate_task`.
- Passe ao outro agente só o briefing, os arquivos e a pergunta, sem a sua conclusão.
- Render pesado pode ir para outro computador ligado ao agregador, de preferência com placa RTX.
- Agente sem cota ou sem acesso: use outro e avise.
- Sem agregador, a skill funciona: abra uma conversa nova em cada serviço, anexe os arquivos e traga a resposta. Diga à pessoa o que se perde.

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
| Ouvir música, voz e som | Não ouve: mede e pede ao Gemini (`escuta.md`) | O mesmo, salvo se a sua versão ouvir | Ouve; peça a leitura do áudio de forma explícita |
| Abrir imagem | Ferramenta de leitura de arquivo | Ferramenta de ver imagem | Ferramenta de leitura de arquivo |
| Dividir trabalho | Subagentes | Subagentes, se disponíveis | Subagentes, se disponíveis |
| Rodar comando longo | Segundo plano | Sessão em segundo plano | Segundo plano |

Sem subagentes, faça as partes em sequência com o mesmo contrato. Para a crítica, abra uma conversa nova só com o vídeo e o briefing. De preferência, o crítico é de outra empresa.

Use o nome real da ferramenta que você tem. Se um passo pede algo que não existe aqui (ver imagem, rodar programa, navegador), diga qual passo ficou sem fazer.

## Sem terminal (chat comum ou computador restrito)
Anexe `SKILL.md`, `entrevista.md`, `estilos.md`, `musica.md`, `produto.md` e `demo-lancamento.html`. O modelo faz briefing, roteiro em batidas e HTML com prévia no navegador. O MP4 e o 3D ficam para um computador liberado.
