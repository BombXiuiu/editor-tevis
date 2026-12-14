---
tipo: etapa
etapa: montagem
---
Etapa 2. Volta: [[Estrutura do sistema de edição de vídeos longo no premiere]] · Antes: [[Decupagem]] · Próxima: [[Trilhagem]]
Ferramenta: **`longo-2-montar`** · 1º teste real: "roube um ovo" (09/12)

**Objetivo:** a imagem nunca fica parada e o olho vai para o que importa.

## Ordem da montagem em 2 subetapas
O jeito que funciona pra ele, editor humano. Uma subetapa por vez, o vídeo inteiro. No fim de cada uma o Claude
**para** e ele confere no Premiere (regra 7 de [[Regras principais da montagem]]).

**2.1 Zooms** (sequência nova)
0. **Base** — jogo em tela cheia + webcam no canto. [[Base da timeline]] · [[Webcam]]
1. **Zooms e webcam** — cada zoom pelo **contexto do momento** (o que ele percebe, cita ou sente); a webcam muda
   conforme a fala (parada, rápida, inteira). [[Zooms]] · [[Webcam]]

→ **Parar.** Ele confere os zooms. Nesta subetapa não entra preset nem som (no 12-12 Tevis: `TIME LINE (zooms 5)`).

**2.2 Efeitos** (outra sequência nova, a partir da 2.1 aprovada)
2. **Presets** (efeitos de vídeo) — só nos momentos que cabem. [[Presets]] · [[Catálogo de presets]]
3. **Efeitos sonoros** — por último; também **somam por cima** do som dos presets. O swoosh da webcam entrando
   também fica para aqui. [[Efeitos por momento]] · [[Catálogo de sons e músicas]]

→ **Parar.** Ele confere tudo antes da [[Trilhagem]].

Em cada momento: reconhecer a situação primeiro → [[Situações]].

## Consulta
- [[Efeitos por momento]]
- Momentos: [[Atenção]] · [[Reação]] · [[Comédia]] · [[Competição]] · molde: [[Categoria nova (molde)]]
- [[Regras principais da montagem]]

> Texto dele: "a montagem passou por etapas, etapas feita por um humano, sempre é feito primeiro o jogo de zooms, cada zoom
> vai ser feito em relação ao contexto do momento do vídeo, depois é feito a adição dos presets nos momentos cabíveis, e por
> fim entra adição dos efeitos sonoros que também adicionam sobre os efeitos sonoros dos presets"

## Skill
**`longo-2-montar`** · pasta `Desktop\ClaudeSkills\longo-2-montar`. Seção principal para vídeo solo: **"Vídeo solo: regras
do 1º vídeo oficial"** (resumo destas notas). Scripts em `scripts/` (`gatilhos.py`, `pausas.py`, `diff_ajustes.py`,
`checar_audio.py`, `lib_efeitos.jsx`, e do 12-12 Tevis: `lib_dump.jsx`, `lib_colocar.jsx`, `diff_dump.py`).
- **Entra:** sequência decupada aprovada.
- **Faz, em 2 subetapas:**
  - **2.1:** base (jogo em tela cheia + nest da webcam no canto) e zooms/webcam;
  - **2.2:** presets do [[Catálogo de presets]], copiados **igual ao molde**, e efeitos sonoros.
  Tudo por ExtendScript no Premiere (MCP `premiere-pro`).
- **Sai:** uma sequência `TIME LINE (...)` nova em cada subetapa + tabela por timecode.
- **Confere com:**
  - `audio_nest.py` (teste-010);
  - `sfx_silencio.py` (teste-011);
  - `transicao_meio.py` (teste-012);
  - `nest_sincronia.py` (teste-024): cópia do nest (zoom/preset) mostra o mesmo momento que está embaixo;
  - `situacoes.py` (teste-009);
  - `densidade.py` (testes 110 e 114): quantidade de zoom/preset/SFX por minuto comparada com o vídeo modelo 12-12
    Tevis ([[Regras principais da montagem]] item 6). No fim da 2.1: `--etapa zooms`; no fim da 2.2: `--etapa montagem`.
- **Armadilhas conhecidas:**
  - nest traz áudio junto;
  - som do preset sem o in point fica mudo;
  - still entra com 5 s;
  - empurrar a timeline = razor + mover de trás pra frente;
  - mexer em start/inPoint de cópia do nest desalinha o vídeo (ovo 2:47, erro do Claude): conferir com `nest_sincronia.py`;
  - camada de ajuste/imagem colocada sem marcar o tamanho antes apaga o resto da faixa (12-12 Tevis):
    `efeitos_sumiram.py` (teste-107);
  - impacto que não fecha em opacidade 0, shake com borda preta ou esticando, flash com duas cores:
    `conferir_efeitos.py` (teste-108).

## Resumo do 2º vídeo, "12-12 Tevis" (editor 2, 12–13/12)
Montagem completa revisada pelo editor 2 em várias passadas (zooms 1–5, presets 1–2, volume, revisão 1 e 2). As regras
estão nas notas, na seção "Minhas regras novas" de cada uma:
- [[Zooms]]: zoom suave "fenomenal", zoom é cena, 2 tempos, sem engasgo, composição, contador de dinheiro.
- [[Webcam]]: preset parado/rápido/inteira e qual usar em cada fala; o gancho (0:00 → 1:11) fica para a trilhagem.
- [[Catálogo de presets]]: impacto (cresce por igual e fecha em 0), esticada até o corte, entrei, banido, emoção muito
  forte, transição de riser, shake sem borda, Dinheiro Caixa.
- [[Efeitos por momento]]: efeito de impacto termina no fim da cena; som que passa do corte desce em fade.
- [[Volumes e transições]]: voz trecho por trecho e SFX na altura do ovo.
- Dúvida = perguntar com o minuto da sequência.
- Depois da trilha, ele ainda pediu 1 transição de riser em 4:06 (passou na montagem). **É o vídeo modelo** da
  quantidade de edição: [[Regras principais da montagem]] item 6.

## Antes de começar (cada subetapa)
- Rodar todos os testes; backup + **sequência nova**.
- **2.1** — ler, nesta ordem: [[Base da timeline]] → [[Zooms]] → [[Webcam]] → [[Situações]].
- **2.2** — ler, nesta ordem: [[Presets]] → [[Catálogo de presets]] → [[Efeitos por momento]] → [[Situações]].

## Ao terminar (cada subetapa)
- Parar e entregar a tabela (2.1: zooms e webcam por timecode; 2.2: presets e sons por timecode). Depois da revisão
  dele: comparar a timeline e anotar cada mudança como regra (com data, vídeo e timecode) na nota certa. Ver o
  protocolo em [[Protocolo]].
