---
name: longo-2-montar
description: Montagem (etapa 2) dos vídeos longos de Roblox do canal Tevis no Premiere Pro, pelo MCP premiere-pro (ExtendScript) — vídeo solo (webcam e jogo no mesmo bruto) em 2 subetapas com parada para o editor conferir, 2.1 zooms (base, zooms sem HUD, webcam) e 2.2 efeitos (presets do molde universal e efeitos sonoros na altura da voz), conferindo a quantidade de edição com a régua do vídeo modelo. As receitas antigas de gameplay em dupla (POV SISI/TETE, troca de POV, Shakezinho) ficam em historico.md, só para consulta. Use quando o usuário pedir para montar ou preparar a timeline, fazer os zooms, pôr presets ou efeitos sonoros, posicionar a webcam ou "fazer a edição" no Premiere.
---

# Montagem padrão Tevis no Premiere

Etapa 2 dos vídeos longos (vídeo solo: webcam e jogo no mesmo bruto), em **2 subetapas** com parada: **2.1 zooms** e
**2.2 efeitos**. **O cérebro diz quando e por quê** (`Desktop\Editor\Protocolo.md` → nota `Montagem`); esta skill diz
**como** fazer no Premiere. Em conflito, vale o cérebro.

O que tem aqui:
- **Caminhos** e **Fluxo econômico** (scripts locais fazem o trabalho pesado e imprimem só o resumo);
- **Vídeo solo**: resumo das regras aprovadas, para executar (a fonte completa é o cérebro);
- **Armadilhas gerais** do Premiere por script;
- `historico.md` (nesta pasta): vídeos antigos (dupla SISI/TETE, MARIA MOLE, VIDEO, cucuzin) e o caminho por XML. Só
  consulta: receitas, valores e armadilhas daqueles vídeos.

## Caminhos (os mesmos nos dois PCs)
Preenchidos em 13/12/2026 pelo editor 2 (antes eram marcadores entre `< >`). Se um caminho não existir no PC, perguntar
ao editor e corrigir aqui.

| O quê | Onde |
|---|---|
| Músicas e sons (como usar: nota `Biblioteca de Arquivos` do cérebro) | `%USERPROFILE%\Desktop\Arquivos` |
| Molde universal de presets (cada preset tem a ficha num marcador; cérebro: `Catálogo de presets`) | `Desktop\Arquivos\PRESETS DE EFEITOS\PRESETS.prproj`, sequência `_MOLDE (duplique este)` |
| Sons dos presets (acerto `Correto`, erro `Resposta Errada`, dinheiro `Dinheiro Caixa`…) | `Desktop\Arquivos\PRESETS DE EFEITOS\ARQUIVOS DOS PRESETS\EFEITOS SONOROS` |
| Presets salvos do Premiere (o `preset.js` acha sozinho) | `Documents\Adobe\Premiere Pro\<versão>\Profile-<usuário>\Effect Presets and Custom Items.prfpset` |
| Trilha (etapa 3, skill `longo-3-trilhar`) | Preset de músicas + `Arquivos` por momento; o `L$.music` aceita o caminho completo do arquivo |
| Ferramentas de conferência (`densidade.py`, `nest_sincronia.py`…) | `Desktop\Editor\_ferramentas` |
| Vídeo modelo | `Desktop\EDITAR\12-12 Tevis` (cópia em `Desktop\PROJETOS FINALIZADOS\12-12 Tevis`) |
| Transcrição (`transcrever.py --por-palavra`) | skill `longo-1-decupar` (placa NVIDIA se houver; sem ela, no processador) |
| Ápice das músicas (`apice.py`) | skill `longo-3-trilhar` |

## Fluxo econômico (pedido dele em 2026-12-06: gastar poucos tokens sem perder qualidade)
O trabalho pesado vai para scripts locais (`scripts/`) que gravam tudo em arquivo e **imprimem só o resumo**.
O Claude lê resumos, decide e manda planos pequenos. No vídeo modelo (12-12 Tevis) a montagem usou
`scripts/lib_dump.jsx`, `scripts/lib_colocar.jsx` e os scripts de `scripts/exemplos-12-12/`; as receitas `L$.R` do
`lib_efeitos.jsx` (wow, money, quest…) clonam efeitos do projeto antigo "VIDEO" (ver `historico.md`).
Para editar um vídeo inteiro (ou um trecho), siga:

1. **Uma busca de ferramentas só:** carregue de uma vez, num único ToolSearch, `execute_extendscript`,
   `create_sequence_checkpoint`, `export_sequence`, `save_project`, `export_frame`, `inspect_operation_recovery` e
   `acknowledge_operation_recovery`. Quase tudo roda por ExtendScript + `lib_efeitos.jsx`; evite ferramentas que
   devolvem JSON grande (`get_full_sequence_info`, `get_timeline_summary` sem filtro).
2. **Checkpoint** (`include_snapshot:false`) + `L$.saveMap(pasta)` (grava `map_old.csv`) numa chamada.
3. **Áudio e falas, uma vez só:**
   - exporte o WAV uma vez (ou reaproveite um que já exista e ainda bata com a timeline);
   - transcreva com `longo-1-decupar\transcrever.py --por-palavra` (placa NVIDIA se houver; sem ela, no processador,
     mais lento: avise o tempo antes);
   - se a timeline mudou, use `remap.py` para levar as palavras ao tempo atual.
   **Não leia a transcrição inteira.** Rode
   `gatilhos.py <words.tsv> <ini> <fim> --resumo`: ele lista só os momentos-gatilho com a receita sugerida (wow, quest,
   money, errado, certo, gag "última vez", chat…) e uma linha a cada ~15 s para a trilha. Mais contexto só onde
   houver dúvida, lendo um intervalo curto do words.tsv.
4. **Pausas:** `pausas.py <fonte> map_old.csv <ini>` (imprime só a lista de cortes). Cortes de fala (muleta, enrolação,
   repetição): sugira numa lista curta e aplique **antes** dos efeitos.
5. **Plano em arquivo** (`exemplo_plano_VIDEO.txt`: `music` + `fx`). Ápice das trilhas com `longo-3-trilhar\scripts\apice.py`
   (todas numa chamada), não com earshot por faixa. Use `achar_frases.py` só para gatilhos que o `gatilhos.py` não pegou.
6. **Aplicar em 3–4 chamadas**, cada script terminando com `return __result({contagens, log})`:
   - trilha (modo 'A'; no vídeo solo de hoje a trilha é a etapa 3, `longo-3-trilhar`);
   - efeitos de vídeo (modo 'V', áudio travado, `cleanAudio`). Se passar de ~40 efeitos, divida em 2 metades.
   - SFX (modo 'A');
   - webcam (modo 'H').
   Nunca devolva listas de clipes inteiras.
7. **Conferir barato:**
   - `save_project`;
   - **um** export WAV e `checar_audio.py <wav> <ini> <fim>` (imprime só clipping e trechos altos);
   - no máximo 1–2 `export_frame` em efeitos novos ou arriscados (ex.: chroma do dinheiro);
   - `python -I Desktop\Editor\_ferramentas\nest_sincronia.py <prproj> "<nome da TIME LINE>"`: toda cópia do nest em
     cima de outra tem que mostrar o mesmo momento (teste-024; ovo 2:47 ficou 4 s fora). Nunca mexer em `start` e
     `inPoint` de uma cópia separados: para esticar/encurtar zoom, recrie a cópia com o in = in de baixo + diferença de início.
   - **Quantidade de edição** (vídeo modelo 12-12 Tevis):
     `python -I Desktop\Editor\_ferramentas\densidade.py <prproj> "<TIME LINE>" --ini <fim do gancho> --comparar Desktop\Editor\_ferramentas\regua_12-12_Tevis.json --etapa montagem`
     (teste-110). Aviso = 2 minutos seguidos com pouco zoom/preset/SFX: completar esse trecho antes de entregar.
8. **Feedback dele depois:** `L$.dump(pasta, plano, t0)` + `diff_ajustes.py <pasta> <t0>`. Ele mostra cortes de fala com
   o texto, efeitos que sumiram, mudanças de nível e clipes novos. Investigue só o que estiver ambíguo.
9. **Relatório curto:** tabela por tipo de efeito com timecodes `HH:MM:SS:FF`, o que não foi feito e o que conferir. Sem
   repetir o plano inteiro.

O que NÃO economizar (a qualidade depende disso):
- ler os gatilhos e escolher bem cada momento;
- conferir clipping;
- 1 frame do efeito mais arriscado;
- checkpoint antes de editar.

## Vídeo solo: regras do 1º vídeo oficial ("roube um ovo bosses sumiram", 5 revisões em 2026-12-09)
Aprovadas por ele, revisão por revisão. Vale **sobre** as regras do cucuzin (em `historico.md`) quando houver conflito. A fonte
completa, com exemplos e timecodes, é o cérebro: `Desktop\Editor\2 Montagem\` (Montagem, Base da timeline, Zooms,
Webcam, Presets, Efeitos por momento). Ao aprender regra nova, anotar **lá** (não aqui); esta seção é só o resumo para executar.
Projeto de referência: `Desktop\EDITAR\roube um ovo bosses sumiram\roube um ovo bosses sumiram.prproj`, sequência
"TIME LINE (teste presets)" (no PC do editor 1).

**Antes de começar:** rodar todos os testes; backup do projeto; **sequência nova**; parar no fim de cada etapa para ele
conferir no Premiere. **O gancho/introdução** (no 12-12 Tevis, 0:00 → 1:11) fica só com a base: o editor faz o início
na trilhagem. Na dúvida de onde acaba, perguntar. **Dúvida = perguntar, com o minuto da sequência.**

**Vídeo modelo: "12-12 Tevis"** (`Desktop\EDITAR\12-12 Tevis`, `TIME LINE (final 13-12)`, aprovado em 13/12). Todo
momento tem zoom, preset, SFX ou troca de música; o meio do vídeo não pode ficar com pouca edição. Adaptar, não copiar.
Números e regra no cérebro (`Regras principais da montagem`, item 6); conferir com `densidade.py` (passo 7 do fluxo).

**Ordem em 2 subetapas** (uma passada por vez, o vídeo inteiro; a regra mora no cérebro, `Montagem` e regra 7 das
`Regras principais da montagem`, editor 2, 13/12):
- **2.1 zooms:** 0. base → 1. zooms e webcam, sem preset e sem som → **parar**; conferir com `densidade.py --etapa zooms`.
- **2.2 efeitos** (sequência nova a partir da 2.1 aprovada): 2. presets → 3. efeitos sonoros (somam por cima do som dos
  presets; o swoosh da webcam entra aqui) → **parar**; conferir com `densidade.py --etapa montagem`.
Em cada momento, reconhecer a situação primeiro (`Editor\4 Situações`).

**Base (bruto 1920x2160: webcam em cima, jogo embaixo)**
- V1 nest `_nest gameplay` em tela cheia; V2 nest `_nest webcam` no canto: preset **"webcam zoom parado"**
  **Scale 53, Position (0,1828, 0,3833), Crop L11 T4 R20 B5** (12-12 Tevis; o antigo 54 / 0,196×0,339 foi superado).
  Áudio: A1 jogo, A2 voz; faixas mudas saem. Tempo do nest = tempo da timeline.
- Peças de zoom na V3 (gameplay) e V4 (webcam cheia / webcam entrando); presets em V5–V7; SFX em A3–A6.

**Zooms**
- Sempre dentro do nest; zoom parado é erro; chaves com **ease out na 1ª e ease in na última** (toda animação dele).
- **HUD nunca aparece no zoom.** Área limpa do Roblox: x 0,155–0,945, y 0,05–0,92. Escala mínima para o alvo caber:
  `smin = max(0,5/(cx−0,155), 0,5/(0,945−cx), 0,5/(cy−0,05), 0,5/(0,92−cy))`. Zoom no meio da tela começa em ~145%.
- **Zoom de destaque** (ele percebe algo, webcam fica): ~157%, alvo perto do centro e fora da webcam, ~1,6 s.
- **Zoom no elemento** (padrão "fenomenal" do 12-12 Tevis): começa sem HUD (~140%) e cresce **pouco e devagar**
  (~140 → 157) de corte a corte, com o elemento no meio do espaço livre. Personagens pequenos → bem mais perto
  (140 → 181 em 0,28 s → 187). O antigo "começa em 54% e chega em 0,37 s" foi superado (bruto).
- **Zoom é cena:** trocar de zoom = trocar de cena; nunca o mesmo movimento em zooms seguidos; ~5 s num zoom só é
  demais. **Zoom em 2 tempos** num balão longo (2º tempo suave: ×1,36 em ~1,2 s); se o 2º tempo corta personagens, não dá.
- **Sem engasgo:** duas cenas seguidas na mesma camada → a de baixo começa na escala (e velocidade) em que a anterior
  terminou.
- **Lendo fala de personagem = jogo** com zoom no personagem e no balão (nunca webcam inteira). Falando de um objeto,
  não de si = jogo. **Composição:** webcam à esquerda, elemento à direita, tudo centralizado no espaço livre.
- **Contador de dinheiro/velocidade:** preset "dinheiro e velocidade roube um ovo" (343 → 445 em 0,93 s → 521).
- **Legenda de NPC:** âncora na legenda (y ≈ 0,86), NPC visível, sem as laterais.
- **Zoom vai de corte a corte**: começa no corte e termina no próximo corte da decupagem.
- **Mostrar algo acontecendo** (porta/gaiola abrindo): **sem zoom**, a cena inteira para o público ver.
- **Fim do vídeo:** webcam em tela cheia com Transform Scale 100 → 115 até o fim (zoom no rosto dele). Card de inscreva-se: **não usar** até ele arrumar o preset no molde.
- **Trecho de ação que já se sustenta (luta final, fechamento): deixar mais limpo**, poucos efeitos, só no ápice.

**Webcam**
- Zoom longo no personagem/legenda (webcam escondida): a webcam **volta no canto** numa reação emocionada ou quando o
  zoom já está muito tempo só no personagem. Entra pela esquerda (x −0,183 → 0,196) em 0,4 s, com swoosh variando
  01/02/03; sai seca no próximo corte. Na legenda: entra quando ele para de ler e reage; sai quando volta a ler.
- **Webcam já visível = não entra** (nem o swoosh). Tirou o zoom? Tira a entrada junto.
- **Qual webcam em cada fala (12-12 Tevis):** falando com o público → **webcam inteira** (peça da V2 no meio, Position
  X ≈ 0,53–0,54 para o rosto ficar no centro, Scale com movimento in/out: 100 → 116,6 em 0,42 s → 120 etc.); falando
  com a câmera mas o jogo importa → **webcam rápido** (canto, Scale 53 → 58 em 0,37 s → 59, X 0,1828 → 0,212,
  "spamável"); fala sobre a tela → zoom no jogo. Sequência boa: parada → rápido → inteira. Nunca repetir o mesmo
  modelo em seguida; dentro da mesma fala, quando ele trava ou muda a entonação, troca (in numa, out na outra).

**Presets** (projeto universal `Desktop\Arquivos\PRESETS DE EFEITOS\PRESETS.prproj`, sequência `_MOLDE (duplique este)`)
- Ler as fichas (marcadores) do molde; copiar **igual ao molde**: tempos, faixas, keyframes e o **in point de cada
  som** (vários sons têm silêncio no começo; sem o in point ficam mudos: `teste-011`). Para saber os sons de cada
  preset sem abrir o Premiere: `python -I scripts/molde_sons.py` (preset → sons + linha SOM da ficha).
- Preset que atravessa uma **troca de situação** termina inteiro no corte (green screen e sons).
- Flash **vermelho** de dano/susto/morte e **verde** de correto/vitória/dinheiro = **uma piscada** (vermelho 0 → 80 →
  0 em 0,95 s; verde 0 → 34 → 0 em 1,03 s), junto do som. Várias piscadas só no card CERTO | ERRADO (quiz).
- Vignette: 0 → 90 no pico do som → 0 no próximo corte, com ease. Valores dos `.prfpset` são lidos e refeitos (script
  não aplica preset salvo).
- **Transição da propaganda (chroma key):** cena até o 1º corte da transição, **nada** em V1/V2/A1/A2 no meio,
  continuação no 2º corte (empurra o resto da timeline). `teste-012`.
- **Palavra forte = preset** (impossível, ganhei, secreto, socorro, rico...). Pensar no sentimento do espectador.
- **Efeito de impacto termina no fim da cena** (próximo corte): impacto, esticada, shake e speed line não passam do
  corte. A **esticada continua esticando até o corte** (último keyframe no corte). Clima (vignette, música triste)
  pode seguir.
- **IMPACTO:** camada de ajuste com Transform **Uniform Scale ligado** 100 → 162,5 em 1,13 s (cresce para cima e para
  os lados) e **Opacity 80 → 0**, com o último keyframe 0 no fim da camada. Som de impacto com fade longo (~2,3 s).
- **SHAKE com Camera Shake** numa camada de ajuste: Motion Scale **112** da camada (sem borda preta), Transform sem
  esticar (Uniform, 100), tremor como o dele (Master 30, Speed 140). `teste-108`.
- **ESTICADA** (percebe algo idiota): camada de ajuste, Scale Width 100 → 129 → 134 (Uniform desligado), até o corte.
- **ENTREI** ("entrei no servidor/chamada"): Discord Entrando + shake rápido que some (~0,7 s, escala 108 → 100).
- **BANIDO:** som Banido na palavra (−5 dB) + piscada vermelha única + Soco 1 (in 1,3 s, −8 dB). ERRADO é só quando
  ele erra algo.
- **EMOÇÃO MUITO FORTE** ("os melhores pets"): webcam inteira com zoom lento 100 → 112 + Camera Shake + speed line
  por cima + Anime Wow + MagicMoFlare.
- **TRANSIÇÃO DE RISER** (ele fecha um assunto e começa outro bem diferente; pouca, enjoa): riser até o corte +
  **uma** cor sólida branca (~0,32 s, 2 frames antes do corte) com fade out + CâmeraFlash.
- **Dinheiro / "ricas":** verde uma piscada + **Dinheiro Caixa** (preferido ao Magic Coin).

**Efeitos sonoros**
- Um SFX por momento (mais de um só quando a ficha do preset pede). Som de item só quando o item chega **na tela**.
- Som não atravessa troca de momento/emoção: termina no corte. Quebra com **Dj 2** (saída brusca de momento agitado;
  começa ~0,18 s antes do corte, −10,5 dB) ou **Bamboo Hit** (troca de assunto, mais leve), conforme o momento.
- **O barulho da troca cai em cima do corte:** adiantar o clipe pelo tempo em que o som acontece no arquivo
  (Bamboo Hit bate em 0,35 s).
- **Volume = altura da voz ou um pouquinho acima** (voz ≈ −20 dB de média em janelas de 0,4 s, pico ≈ −6 dB).
  Música de fundo fica mais baixa (~−27 dB de média). Medir antes de entregar.
- **Voz trecho por trecho** (12-12 Tevis): cada clipe de voz com Level próprio até −21,9 dB por trecho (média ≈ −20,5),
  nenhum pico acima de −1 dB; cada SFX na altura do mesmo som no ovo. Ferramentas: `Editor\_ferramentas\nivelar_voz.py`
  e `nivelar_sfx.py` (ver o cérebro, `3 Trilhagem\Volumes e transições`).
- **Som que passa do corte** para a cena seguinte desce num fade a partir do corte e fica mais baixo.
- **Sonoplastia: quanto mais ambientação, melhor** (ex.: Discord Entrando no "entrei").

**Armadilhas de script (já viraram teste)**
- Colocar nest no vídeo com `overwriteClip` traz o **áudio do nest** junto: apagar os `_nest*` das faixas de áudio
  (`teste-010`).
- Mover clipe: `start` **e** `inPoint` juntos; still entra com 5 s e sobrescreve o que vem depois (ajustar `end` logo).
- Empurrar a timeline: razor por QE no corte e `trackItem.move()` de trás para frente, conferindo cada início.
- **Camada de ajuste / imagem com `overwriteClip`:** marcar `setInPoint/setOutPoint` no item **antes** (base 3600 s para
  ajuste e png), senão entra um clipe gigante que **apaga tudo depois na faixa** (12-12 Tevis: 27 efeitos). Conferir que
  a faixa ganhou só 1 clipe. No fim, `python -I Editor\_ferramentas\efeitos_sumiram.py <dump antes> <dump depois>`
  (`teste-107`).
- Antes de entregar: `python -I Editor\_ferramentas\conferir_efeitos.py <dump>` (impacto fecha em 0, shake sem borda,
  flash com uma cor só; `teste-108`) e `sfx_silencio.py` (Soco 1 tem 1,3 s de silêncio no começo).
- Transform pelo QE é `AE.ADBE Geometry`; com Uniform Scale ligado a escala aparece como "Scale" (índice 3).
- Scripts prontos (12-12 Tevis), carregar com `$.evalFile`: `scripts/lib_dump.jsx` (`dump13(seq, arquivo, t0, t1)`
  grava todos os clipes e keyframes; antes do `$.evalFile` defina `var D13_PASTA = "<scratchpad da sessão>\\";`,
  senão usa a Temp do Windows) e `scripts/lib_colocar.jsx` (carregar depois do lib_dump)
  (`placeStill13` seguro, `place13`, `keys13`, `fade13`, `cuts13`/`next13` = cortes da decupagem). Comparar dois dumps:
  `python -I scripts/diff_dump.py <antes> <depois>` (mostra o que o editor mudou).
- Todos os scripts que montaram o 12-12 Tevis (zooms, presets, molde, revisão, volume): `scripts/exemplos-12-12/`
  (ler o `LEIA-ME.txt`; caminhos e tempos são do 12-12, adaptar).
- Camera Shake (`AE.Impact_Camera_Shake_FX`) existe neste PC; Ultra Key: cor com `getColorValue/setColorValue`.

## Armadilhas gerais do Premiere por script (valem para qualquer vídeo)
Aprendidas nos vídeos antigos (contexto em `historico.md`). As do vídeo solo estão em "Armadilhas de script", acima.
- Tudo pelo `execute_extendscript` (o MCP roda com `unsafe-script`); o script tem que terminar com `return` (senão
  volta "undefined"). Um passo por chamada. Erro no meio de um script → `inspect_operation_recovery` +
  `acknowledge_operation_recovery` antes da próxima chamada.
- `seq.clone()`: o clone **não** fica no último índice de `app.project.sequences`. Comparar os `sequenceID` antes e
  depois e pegar o novo (renomear por índice já renomeou a original). Clonar ~1.250 clipes trava o bridge ~1 min:
  esperar ~45 s e chamar `verify_premiere_connection` uma vez.
- Motion = `clip.components[1]`; `properties[0]` = Position **normalizada** `[x/1920, y/1080]`; `properties[1]` = Scale;
  `setValue(v, true)`. Procurar propriedade que não existe dá TypeError: sempre conferir null.
- `track.setLocked(1)` / `setLocked(0)` (booleano dá "Illegal Parameter"). `overwriteClip(item, t)` traz o áudio do
  item para a 1ª faixa de áudio destravada: travar as outras antes e conferir as contagens. Item com áudio colocado com
  todas as faixas travadas cria faixas novas (A9, A10…): apagar os clipes delas e `q.removeAudioTrack`.
- A ferramenta `add_to_timeline` com `linkAudio:false` **sobrescreve e apaga** a 1ª faixa de áudio destravada (já
  apagou a A5). Preferir `overwriteClip` por script.
- `trackItem.move(Time)`: falha com deslocamento acima de ~10.000 s ou que deixe o início < 0 (mover em passos de até
  9.000 s); permite sobrepor clipes; e deixa a lista da faixa **fora de ordem**: esses clipes tocam mas **não aparecem
  desenhados** na timeline. Conferir a ordem depois de mover; fora de ordem = recriar (`remove(false,false)` +
  `setInPoint/setOutPoint` + `overwriteClip`). Melhor: montar com `overwriteClip` desde o início.
- A cor (label) de um clipe da timeline não muda por script: `projectItem.setColorLabel(n)` ou na mão.
- QE `addVideoEffect` põe o efeito **logo depois do Motion**, não no fim: procurar de novo pelo matchName depois de
  adicionar. O Transform do QE é `AE.ADBE Geometry` (o do arquivo de preset é `Geometry2`; as propriedades batem pelo
  índice: Scale ↔ Scale Height).
- Razor pelo QE: `q.getVideoTrackAt(i).razor("HH:MM:SS:FF")` (60 fps). Evitar razor onde já há corte (sobra pedaço de
  1 quadro): procurar pedaços com menos de 0,1 s e desligar. Depois de centenas de cortes, `save_project` **antes** de
  qualquer `export_frame` (já travou o Premiere por minutos).
- Opacity tem **dois** "Blend Mode"; o par que dá Soft Light é **23 / 16**.
- Arquivo `.jsx` carregado com `$.evalFile(new File(<caminho>))`: gravar em UTF-8 sem BOM.

## Histórico (vídeos antigos)
Em `historico.md`: gameplay em dupla (POV SISI + POV TETE: material, nests das duas webcams, troca de POV pela fala,
gritos, Shakezinho), receitas da MARIA MOLE (zoom de foco, certo/errado, pausas do Recut, vergonha/absurdo), efeitos
prontos da VIDEO (wow, dinheiro, interrogações, awkward, edição em lote por plano), revisão do cucuzin e o caminho
alternativo por XML. Os scripts dessas receitas continuam nesta pasta (`speakers.js`, `gritos.js`, `shake_iv.js`,
`preset.js`, `build_seq.ps1`, `scripts/lib_efeitos.jsx`).
