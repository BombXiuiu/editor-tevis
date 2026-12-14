---
tipo: regras
etapa: montagem
---
Volta: [[Montagem]]

- Sequência 1920x1080, 60 fps, chamada `TIME LINE`.
- Gameplay em tela cheia, webcam pequena no canto.
- Dupla: a tela troca para quem está falando (base). Quando **acontece algo**, vale "Quem é o foco?" abaixo.

## Quem é o foco?
Dupla **Principal** (quem grava) + **Coadjuvante** (amigo, NPC, boss). O foco vai para **quem é refém do
acontecimento** que gera a emoção, não para quem está falando.
- Aconteceu com o coadjuvante (morreu, caiu, levou dano): foco **nele** no jogo; depois, a **reação** do principal.
- Aconteceu com o principal (caiu, perdeu, levou susto): foco na **cara dele** (webcam).
- Os dois ao mesmo tempo (troca de soco): o foco segue a ordem dos fatos, um de cada vez.
- Sem acontecimento (só conversa ou explicação): fica a base (jogo + webcam no canto).
Exemplos em [[Situações]].

## Minhas regras novas
- **Vídeo solo (webcam em cima + jogo embaixo no mesmo bruto 1920x2160)** — 1º vídeo oficial, 09/12:
  - V1 gameplay: Scale 100, Position (960, -3) → só o jogo em tela cheia (-3 evita filete no topo).
  - V1 é o nest `_nest gameplay`. Webcam: nest `_nest webcam` (dentro: Scale 100, Position 960×1080) na V2. Tamanho e posição no canto: ver [[Webcam]]
    (o valor atual mora lá; o do ovo, Scale 54 / 376 × 366, foi superado pelo preset do editor 2 em 12/12).
    - Superado: Scale 37, Position 253×193 — motivo: ele aumentou a webcam na revisão do ovo (09/12).
  - Áudio: do bruto ficam só as faixas com som (jogo = faixa 2, voz = faixa 4); as mudas saem. **Na timeline: A1 jogo,
    A2 voz**; SFX da montagem em A3–A6; a trilha vem depois, em faixas novas no fim (no ovo, A7/A8).
  - Sempre **backup + sequência nova** (`TIME LINE`) antes de montar.
