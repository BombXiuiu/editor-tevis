---
tipo: guia
etapa: geral
---
# Cérebro do editor de vídeo longo (Tevis)

Este cofre do Obsidian é o **cérebro**: as regras de edição (o quando e o porquê). Ele viaja entre os PCs dos dois
editores. Por isso aqui não entra nada que seja só de um PC (caminho de programa, placa de vídeo, Premiere): isso fica
no `CLAUDE.md` do `.claude` de cada PC.

## Por onde começar
1. Ler [[Protocolo]]. Ele diz as 3 etapas, a nota de cada etapa e onde mora cada coisa.
2. Antes de cada etapa, ler a nota da etapa e as notas que ela manda ler. Uma etapa por vez.
3. Regra aprendida vai para a nota certa e para a [[Caixa de aprendizados]] (data, vídeo, minuto, quem ensinou).

## Como mexer no cérebro
- **Cada regra mora num lugar só.** Este arquivo só aponta; não copia regra.
- Renomear ou mover nota: pelo Obsidian CLI (`obsidian rename` / `obsidian move`), que corrige os links. Nunca pelo
  Explorador ou por script.
- Toda nota tem propriedades no topo (`tipo`, `etapa`; situações também `estado`). Nota nova: usar um modelo de
  `_modelos` ou rodar `_ferramentas\propriedades.py --aplicar`.
- O que o Claude **gera** (check-up, relatórios, mapas) vai para `0 Claude`. O que o editor aprova fica nas pastas de
  regra.
- Depois de mexer: rodar o check-up (`_ferramentas\checkup_cerebro.py`) e os testes de regressão.
- Versões: [[Versões]].

## Telas para o editor ver
- Desenho geral: [[Cérebro v3.0 - edição longo.canvas]] · mapa das notas: [[Mapa.canvas]]
- Tabelas vivas (Bases): `Painel do cérebro.base`, `Situações.base`, `Projetos finalizados.base`
- Mapa situação → edição → som: `Mapa situação-edição-som.canvas`
