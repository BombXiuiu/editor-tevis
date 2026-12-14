# Histórico da montagem: vídeos antigos

Estas seções saíram do `SKILL.md` em 13/12/2026, a pedido do editor 2 (a skill estava pesada e 3/4 dela eram de vídeos
antigos). Servem de **consulta técnica**: receitas, valores e armadilhas daqueles vídeos. **Regra de edição vale a do
cérebro** (`Desktop\Editor`) e, depois dele, a seção "Vídeo solo" do `SKILL.md`.

- "SISI" e "TETE" eram os dois jogadores do canal original. Antes de usar uma receita de dupla, perguntar ao editor
  quem são os jogadores e o layout das gravações (onde fica a webcam, quais faixas de áudio são os mics).
- As receitas de `scripts/lib_efeitos.jsx` (`wow`, `money`, `quest`, `errado`, `certo`, `verm`, `awk`, `zoomg`) clonam
  efeitos que já estão na timeline, em tempos fixos do projeto antigo "VIDEO". Num projeto novo, monte antes uma
  sequência modelo com esses efeitos e atualize os tempos e as faixas de origem em `L$.R`. As receitas `disco`, `womp` e
  `impacto` só procuram um SFX pelo nome no projeto.
- Gameplay em dupla ensinado pelo criador em vídeo (gravação `2026-12-01 22-24-05.remuxed.mp4`), valores confirmados
  no projeto salvo.
- Não vieram para o PC do editor 2: o `BIP_da_hora.mp4` (fecho do efeito vergonha/absurdo) e os 2 projetos de presets
  do criador (hoje é tudo o molde universal `Desktop\Arquivos\PRESETS DE EFEITOS\PRESETS.prproj`).

## Material de entrada
- O corte é feito antes no **Recut** e exportado pro Premiere como sequência (ex.: `gameplay_SISI`), com o vídeo do SISI e do TETE já sincronizados e cortados juntos.
- **POV SISI** (`gameplay_SISI.mkv`): 2560x2880, **webcam em cima** (metade superior) e **gameplay embaixo**.
- **POV TETE** (`gameplay_TETE.mp4`): 3840x1080, **gameplay à esquerda** e **webcam à direita**.
- Na sequência do Recut: V2 = SISI, V1 = TETE; vários áudios (A1–A4 SISI, A5–A8 TETE).

## Passo a passo (como ele faz)
1. **Sequência nova**: New Item > Sequence, **1920x1080, 60 fps**. Nome: **`TIME LINE`** (timeline separada da do Recut).
2. **Trazer o corte**: abrir a sequência que veio do Recut, **selecionar tudo, copiar e colar** na `TIME LINE`. No aviso *Clip Mismatch Warning*, escolher **manter as configurações da sequência** (Keep existing settings).
3. **Pintar as camadas** (Label): todos os clipes do **SISI (camada de cima) em vermelho/rosa**; os do **TETE ficam na cor padrão** (azul-petróleo). A cor é o jeito de selecionar "todos os cortes do SISI" depois.
4. **Limpar o áudio**: deletar as faixas de áudio **que não têm nada tocando** (faixas vazias/sem sinal).
5. **Webcam do SISI**:
   - Na camada vermelha (SISI): **Scale 75** e **Position Y 1080** (fica só a webcam em tela cheia).
   - **Duplicar a camada de vídeo do SISI para cima** (Alt+arrastar uma faixa acima). Ficam 2 camadas vermelhas: uma será só webcam, a outra só jogo.
   - Selecionar todos os clipes da camada de cima (webcam) e **aninhar: tecla `N`** → nome **`webcam_sisi`**. Vira um clipe verde de nest na V3.
   - No nest `webcam_sisi`: **Scale 37**, **Position X 253, Y 193** → webcam no **canto superior esquerdo** ("posição X agradável").
6. **Gameplay do SISI**: selecionar **todos os clipes vermelhos** da camada de jogo (V2) e, no Effect Controls (edição em vários clipes), **Position Y de 540 → 0** (Scale 75), aplicando a **todos os cortes**. A gameplay ocupa a tela atrás da webcam.

Resultado: V3 = nest `webcam_sisi` (canto sup. esquerdo) · V2 = gameplay SISI (vermelho) · V1 = TETE.

Valores lidos do projeto: gameplay SISI = Scale 75 / Position (960, 0) · webcam dentro do nest = Scale 75 / Position (960, 1080) · nest = Scale 37 / Position (253, 193).

## Webcam e gameplay do TETE (ensinado no 2º vídeo, `2026-12-01 22-45-03.remuxed.mp4`)
O vídeo do TETE tem webcam e gameplay **lado a lado**, então não dá pra fazer igual ao SISI (Position Y); mexe-se no **X**:
1. **Afastar para cima as camadas que estão acima do TETE** (as do SISI), abrindo espaço.
2. **Duplicar a camada de vídeo do TETE para cima.**
3. Na camada de cima (webcam): **Position X = 0** (Position 0, 540; Scale 100) → webcam centralizada preenchendo a tela. **Copiar esse Motion e colar em todos os clipes** dessa camada.
4. Selecionar todos os clipes dessa camada e **aninhar (N)** → nome **`webcam_tete`**.
5. Ocultar o nest por enquanto e ajustar a camada de baixo (gameplay): **Position X = 1920** (Position 1920, 540; Scale 100) → gameplay centralizada. Aplicar o mesmo Motion em **todos os clipes de gameplay do TETE** (não no nest).
6. Reexibir o nest `webcam_tete`: **Scale 37**, **Position 1667 × 193** → **canto superior direito**.

Ordem final das faixas que ele montou: **V4 = nest `webcam_sisi`** · **V3 = gameplay SISI (vermelho)** · **V2 = nest `webcam_tete`** · **V1 = gameplay TETE (azul)**.
**Decidido pelo usuário (2026-12-01): as duas webcams ficam SEMPRE visíveis.** Ordem a usar: **V4 = `webcam_sisi`** · **V3 = `webcam_tete`** · **V2 = gameplay SISI** · **V1 = gameplay TETE** (os dois nests acima das duas gameplays). Na ordem do vídeo de ensino a gameplay do SISI cobria a webcam do TETE — não repetir.

## Montagem da dupla pelo MCP (vid5, 01–02/12/2026)
> Escrito em 01–02/12/2026 com o MCP antigo (`adobe-premiere-pro-mcp`, chamado por `invoke_tool`). Hoje o MCP é o `premiere-pro` e as ferramentas são chamadas direto; os passos valem como lógica. As armadilhas que valem para qualquer vídeo estão no `SKILL.md` ("Armadilhas gerais").
Validado em 2026-12-01 no vid5 (`recut_export_base_1.prproj`). Tudo via `invoke_tool` → `execute_extendscript` com `{"script": "..."}`; **o script precisa terminar com `return`** (senão volta "undefined"). Executar um passo por chamada.

0. `verify_premiere_connection`. Se falhar com `userActionRequired`, passar o `nextStep` ao usuário e parar.
1. **Inspecionar**: `list_sequences` + script listando, por faixa, nº de clipes e `projectItem.name` do 1º clipe. Esperado da sequência do Recut: V1 = TETE (624), V2 = SISI (625), A1–A4 SISI, A5–A8 TETE.
2. **Conferir áudio mudo** com ffmpeg (`ffmpeg -ss 120 -t 180 -i <arquivo> -map 0:a:<k> -af volumedetect -f null NUL`). No layout conhecido: SISI faixa 4 e TETE faixa 1 = -91 dB.
3. **Clonar 3x** a sequência do Recut (`seq.clone()`) → `TIME LINE`, `webcam_sisi`, `webcam_tete`; em cada uma `getSettings()` → `videoFrameWidth=1920`, `videoFrameHeight=1080` → `setSettings()`.
   - ⚠️ O clone **não** fica no último índice de `app.project.sequences`. Comparar a lista de `sequenceID` antes/depois e pegar o ID novo; nunca renomear por índice (já renomeou a original por engano).
   - ⚠️ Clonar ~1.250 clipes trava o bridge ~1 min ("Bridge response timeout"). Esperar ~45 s e chamar `verify_premiere_connection` uma vez. Fazer um clone por chamada.
4. **Nest `webcam_sisi`**: `app.project.openSequence(id)`; `app.enableQE(); q=qe.project.getActiveSequence()`; remover faixas de áudio 7…1 (`q.removeAudioTrack(i)`), a última não sai → remover os clipes dela (`clip.remove(false,false)`); `q.removeVideoTrack(0)` (TETE). Nos 625 clipes: Motion Scale 75, Position (960,1080).
5. **Nest `webcam_tete`**: igual, mas `q.removeVideoTrack(1)` (SISI). Nos clipes: Scale 100, Position (0,540).
6. **TIME LINE**: V2 (SISI) Scale 75 / Position (960,0); V1 (TETE) Scale 100 / Position (1920,540).
   - Motion = `clip.components[1]`; `properties[0]` = Position **normalizada** `[x/1920, y/1080]`; `properties[1]` = Scale. `setValue(v, true)`.
   - Armadilhas do MCP `premiere-pro` (2026-12-02): `track.setLocked(1/0)` (booleano dá "Illegal Parameter"); `videoTracks[i].overwriteClip(item, 0)` coloca o nest/clip, e o áudio dele vai para a 1ª faixa de áudio destravada — travar as outras antes. `trackItem.move(Time)` move só aquele item, mas **falha com deslocamento > ~10.000 s ou que deixe o início < 0** ("Invalid parameter"): mover em passos de ≤9.000 s e, para ir ao 0, usar `tm.ticks = '-' + clip.start.ticks`. `move` permite sobrepor clipes (não sobrescreve). Erro no meio de um script → `inspect_operation_recovery` + `acknowledge_operation_recovery` antes da próxima chamada.
   - **Vídeo só com POV SISI** (sem TETE): TIME LINE = V1 gameplay SISI (Scale 75, Pos 960×0) + V2 nest `webcam_sisi` (Scale 37, Pos 253×193); tirar só as faixas de áudio mudas.
   - **Reordenar blocos pelo roteiro** (feito no "17 segredos"): clonar a TIME LINE (`TIME LINE MONTAGEM`), razor QE em todas as faixas nos limites, remover os pedaços de bastidor, mover tudo +offset grande e depois cada pedaço para o destino (pelo ponto médio do clipe), conferir buracos/sobreposições por faixa.
     ⚠️ `trackItem.move()` deixa a lista de clipes da faixa **fora de ordem** (`clips[k].start < clips[k-1].start`): esses clipes tocam no Program mas **não aparecem desenhados na timeline**, nem fechando e reabrindo a sequência. Conferir a ordem depois de mover; os clipes fora de ordem têm que ser **recriados**: guardar projectItem/start/in/out, `remove(false,false)`, `projectItem.setInPoint/setOutPoint(ticks,4)` + `track.overwriteClip(pi, startTicks)` (áudio linkado cai nas A1–A4), reaplicar o Motion, `clearInPoint/clearOutPoint`. Nest com áudio inserido com tudo travado cria uma faixa de áudio nova: apagar os clipes dela e `q.removeAudioTrack`. Os recriados perdem a cor do label (pintar na mão). Melhor ainda: montar com `overwriteClip` desde o início em vez de `move()`.
7. **Cor**: clipe de timeline não aceita label por script. Usar `projectItem.setColorLabel(6)` (Rose) no `gameplay_SISI.mkv`. Avisar o usuário que, se a cor não aparecer nos clipes já na timeline, é Label > Rose na mão.
8. **Áudio**: na TIME LINE, `q.removeAudioTrack(4)` e depois `q.removeAudioTrack(3)` (TETE faixa 1 e SISI faixa 4). Conferir que sobram 6 faixas com clipes.
9. **Colocar os nests** (V3 = `webcam_tete`, V4 = `webcam_sisi`):
   - `q.addTracks(2,2,0)` → V3/V4.
   - ⚠️ `add_to_timeline` com `linkAudio:false` **sobrescreve e apaga** a primeira faixa de áudio destravada (apagou a A5 uma vez; desfeito com 2× `undo`). Antes: `q.addTracks(0,0,1,1,5)` (faixa de áudio vazia), `lock_track` em **todas** as outras faixas de áudio, conferir com contagem de clipes.
   - `add_to_timeline` `{sequenceId, projectItemId:<nodeId do nest>, trackIndex:2|3, time:0, insertMode:"overwrite", linkAudio:false}`. Conferir contagens de áudio após **cada** inserção.
   - Remover a faixa de áudio vazia, destravar todas.
   - Nests: Scale 37; `webcam_tete` Position (1667,193), `webcam_sisi` Position (253,193).
10. **Conferir**: `export_frame` (png no scratchpad, ex. 300 s) e ler a imagem; depois `save_project`.

## Troca de POV pela fala (pedido do usuário em 2026-12-02, feito no vid5)
Regra: **quando o SISI fala, aparecem gameplay + webcam do SISI e nada do TETE; quando o TETE fala, aparecem gameplay + webcam do TETE e nada do SISI; os dois falando juntos → prioridade SISI.** Silêncio mantém quem falou por último.
Fazer depois da montagem, na `TIME LINE` (que pode já ter sido editada pelo usuário — reler os clipes, não assumir o corte do Recut).

1. **Cópia de segurança**: clonar a TIME LINE → `TIME LINE (backup antes POV)` (achar o clone pelo sequenceID novo).
2. **Mapa dos clipes**: ExtendScript grava `clipmap.csv` no scratchpad com `track,projectItem.name,start,end,inPoint` (segundos) de V1 e V2 (usar `new File(...)`, `f.write`).
3. **Fala nos mics** (rodar os dois em paralelo, ~1 min): `ffmpeg -i gameplay_SISI.mkv -map 0:a:0` e `-i gameplay_TETE.mp4 -map 0:a:3`, filtro `highpass=f=120,silencedetect=noise=-30dB:d=0.25`, saída em `sil_sisi.txt` / `sil_tete.txt` na mesma pasta do clipmap.
4. **Trechos**: `node speakers.js <pasta> 1.5 0.15` (script nesta pasta). Mínimo 1,5 s por trecho (trechos curtos juntam ao anterior) e a troca entra 0,15 s antes da fala. Gera `segments.json` (alternando S/T, começa por S) e imprime estatísticas. No vid5: 149 trechos, ~7 trocas/min, média 8,7 s, SISI 80% da tela. -38 dB e -30 dB deram quase o mesmo (fala real; sem vazamento entre mics: falam juntos 22%, abaixo do acaso).
5. **Cortar** (QE razor, timecode `HH:MM:SS:FF` a 60 fps) V2, V3 e V4 em todos os limites dos trechos. ⚠️ Fazer **uma faixa por chamada**: V3/V4 (1 clipe cada) é rápido; V2 (~600 clipes) leva ~5 min e estoura o timeout do bridge — esperar (checar CPU do processo) e chamar `verify_premiere_connection` só quando a CPU acalmar.
6. **Desativar** (`clip.disabled = true`) pelo ponto médio de cada clipe: trecho S → desliga **V3 `webcam_tete`**; trecho T → desliga **V2 gameplay SISI** e **V4 `webcam_sisi`**. V1 (gameplay TETE) fica sempre ligada (a V2 cobre quando ligada). Áudio não mexe.
7. **Conferir as contagens** (V3 e V4 = nº de trechos; áudio inalterado) e `save_project` **antes** de qualquer `export_frame`: depois de centenas de cortes o `export_frame` travou o Premiere por vários minutos sem gerar arquivo. O usuário aceitou pular a conferência por imagem.

## Gritos do TETE nos trechos do SISI (pedido em 2026-12-02)
Regra: se o **TETE grita** durante um trecho do SISI, **reexibir a webcam do TETE (V3)** junto; a gameplay continua a do SISI. Sem backup ("não precisa", "não demore").
1. Volume do mic do TETE a cada 50 ms: `ffmpeg -i gameplay_TETE.mp4 -map 0:a:3 -af "aresample=8000,asetnsamples=400,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=rms_tete.txt" -f null NUL` (rodar com cwd no scratchpad; `file=` não aceita caminho com `:`).
2. `node gritos.js <pasta> -3 0.4 0.3 1.0 1.5` (limite -3 dB RMS por ≥0,4 s; 0,3 s antes, 1 s depois, mínimo 1,5 s na tela). Lê `clipmap.csv` e `<pasta>/t32/segments.json` (saída do speakers.js — ajustar o caminho se mudar) e grava `gritos.json` (frames) só com os gritos que caem em trechos S. O mic do TETE é muito comprimido (p90 já é -6,5 dB), por isso o limite alto.
3. Razor só na V3 nos limites e `clip.disabled=false` nos pedaços dentro dos gritos. Rápido (V3 tem poucos clipes). vid5: 36 gritos, 17 em trechos do SISI, 51 s.

## Shakezinho nos gritos (pedido em 2026-12-02)
Regra: **em todo grito de cada um, aplicar o preset "Shakezinho" na webcam de quem gritou** (SISI → V4 `webcam_sisi`, TETE → V3 `webcam_tete`).
- O ExtendScript **não aplica presets**. O Shakezinho ficava no arquivo de presets do Premiere do criador (`Effect Presets and Custom Items.prfpset`; achar `<Name>Shakezinho</Name>`, o `preset.js` extrai os parâmetros): é **um Transform** ("eA - Angry Shake") com keyframes de **Position** e **Rotation** a cada 1/30 s num ciclo de 7, mais **Shutter Angle 360** com "Use Composition's Shutter Angle" desligado. Recriar:
  - P = `[0.5,0.5],[0.5052,0.5056],[0.4935,0.5028],[0.5063,0.5028],[0.4964,0.5074],[0.5036,0.4963],[0.4948,0.4917]` (normalizado) · R = `0,1,-1,1.5,-1,1,-1.5` (graus); último keyframe volta a (0.5,0.5)/0.
  - Tempo dos keyframes = `clip.inPoint.seconds + f/30` (tempo da fonte do clipe, não da timeline).
1. Volume dos dois mics (passo 1 acima; SISI = `gameplay_SISI.mkv -map 0:a:0` → `rms_sisi.txt`).
2. `node shake_iv.js <pasta>` → `shake_iv.json` em frames: limite = **percentil 97 do próprio mic** (SISI ≈ -17 dB, TETE ≈ -2,5 dB), ≥0,4 s, 0,1 s antes, 0,4 s depois, mínimo 0,8 s. vid5: SISI 13 gritos (16 s), TETE 20 (29 s).
3. Por faixa (uma chamada cada): razor nos limites; para cada clipe **ligado** dentro de um grito, achar o item QE com o mesmo `start.ticks`, `qc.addVideoEffect(qe.project.getVideoEffectByName('Transform'))`, pegar o componente com ⚠️ **matchName `AE.ADBE Geometry`** (não `Geometry2`, que é o nome no arquivo de preset — esse erro deixou o efeito sem keyframes na 1ª tentativa), `setTimeVarying(true)` em Position/Rotation, `addKey` + `setValueAtKey`. Depois `save_project`.

## Zoom de foco na webcam (ensinado em 2026-12-04, seq. "TRILHAR IA")
Regra: quando ele fala **algo relevante** (explicação, referência, frase-chave do segredo) **e está parado no jogo**,
a webcam de quem fala preenche a tela para dar foco na fala. É **sempre rápido**: só a frase importante
(no exemplo, 2,2 s e 4,7 s), nunca um trecho longo, e só nos momentos importantes (poucos por vídeo).
- Achar os momentos: transcrição local (frases-chave) cruzada com gameplay parada (pouco movimento: ex.
  `ffmpeg ... -vf "select='gt(scene,0.02)'"` ou freezedetect nos trechos candidatos). Mostre a lista ao usuário antes de aplicar.
- Aplicar na faixa da webcam: razor nos limites da frase; no pedaço do zoom, **Motion Position (0.5, 0.5) e Scale 102**
  (tela cheia; a webcam normal fica no canto, ex. 0.13/0.18 com escala 37 na dupla; no solo, o valor da nota `Webcam` do cérebro) e um **Transform com Scale 100 → 130 linear do
  início ao fim do clipe** (push-in suave). O Drop Shadow continua.
- **Desligar a cartela/título** (`titulo_XX.png`) que cair por cima durante o zoom (razor + `disabled`), e ela volta depois.
- Técnica (validada na seq. "MARIA MOLE", 2026-12-04):
  - Palavras com tempo: `longo-3-trilhar\scripts\transcrever.py` grava `<wav>.words.tsv`.
  - Movimento da gameplay: ffmpeg em 10 fps, 96x54 cinza, média de |diferença| por segundo, a partir das fontes do V1. Abaixo de ~3 = parado.
  - Razor via QE: `q.getVideoTrackAt(i).razor("00:00:SS:FF")`, 60 fps.
  - No Transform (`AE.ADBE Geometry`), a escala chama **"Scale Height"**. Ligue "Uniform Scale" = true e faça os keyframes em Scale Height, nos tempos `inPoint + offset`.
  - O ExtendScript dá TypeError se procurar uma propriedade "Scale" que não existe. Sempre cheque null.

### Receita do flash certo/errado (ExtendScript)
- Coloque o item "verde" (Color Matte do projeto) com `overwrite_clip` numa faixa de vídeo livre acima de tudo.
  Still começa em inPoint 3600: os keyframes ficam em `inPoint + offset`. Ajuste `clip.end = start + 1,25`.
- Opacity tem **dois** "Blend Mode": o par que dá Soft Light é **23 / 16** (copiado do "verde" que ele fez).
- Para o vermelho: o mesmo "verde" + efeito **Tint** (QE `addVideoEffect`), com "Map Black To" e "Map White To" =
  `setColorValue(255,255,0,0,true)`.

## Efeito "certo" / "errado" (ensinado em 2026-12-04)
Disparo: quando ele fala algo como **"certo", "acertei", "acertou", "está certo", "correto"** → efeito verde.
**"Errado", "deu errado", "errou", resposta errada** → o mesmo efeito em vermelho.
- **Cor sólida** (Color Matte) chamada "verde" (ou "vermelho"), numa faixa de vídeo acima de tudo, com
  **modo de mesclagem Soft Light** (Luz suave), com duração de ~1,25 s começando na palavra.
- Keyframes de opacidade: **pisca 3 vezes nos primeiros ~0,28 s** (0 → 100 → 0 → 100 → 0 → 100, a cada ~0,05 s)
  e depois **some de 100 até 0 em ~1,23 s**.
- Som no mesmo frame, numa faixa de SFX, na altura da voz: o som de acerto; errado: o som de erro (aprovado em
  2026-12-04). Hoje: `Correto` e `Resposta Errada`, dos sons dos presets (regras no `Catálogo de presets` do cérebro).

## Pausas que sobram do Recut (pedido em 2026-12-04, ajustado na "MARIA MOLE")
Depois do corte no Recut, corte os **respiros mortos de ~0,4 s ou mais** entre frases, com ripple em todas as faixas.
Deixe só os respiros de reação. Na "MARIA MOLE" ele cortou 8 pausas de 0,4 a 1,5 s (6,25 s no total).
- Meça o **silêncio no áudio da voz** (ffmpeg `silencedetect` ou RMS). Não use os intervalos entre palavras do Whisper:
  ele estica as palavras e esconde as pausas (deu "nenhuma pausa" quando havia 8).
- As trilhas que começam depois do corte precisam ter o in-point ajustado para manter o alinhamento.
- Além das pausas, quando uma fala fica mais longa que o necessário, ele corta. Não é regra fixa, é caso a caso:
  muleta no começo da frase ("e…" antes de "aqui o inimigo"), frase repetida ("o serviço, né?" dito de novo) e
  sobra depois do "se inscreve no canal". Sugira esses cortes na lista para o usuário aprovar, sem aplicar direto.
- Cartela: além de curta, ela some enquanto a webcam está escondida na demonstração (nada tapa a tela).

## Mais regras de vídeo (ensinadas na "MARIA MOLE", 2026-12-04)
- **Zoom também em reações curtas e relevantes** ("acho que a gente tá perto hein", "tá quase, tô sentindo
  progresso"), não só em explicação. Na última fala do vídeo a webcam pode ficar em tela cheia sem zoom.
- **Zoom longo de apresentação** (ensinado em 2026-12-04): quando ele olha para a câmera apresentando/explicando algo
  e a gameplay está parada (nada acontecendo), o zoom pode cobrir a fala inteira (ex.: 7 s apresentando o segredo
  antes de mostrar). Serve para manter o dinamismo. Os zooms de reação continuam curtos.
- **Zoom no punchline:** a frase-piada de uma fala (ex.: "só longe de confiança") também ganha zoom curto.
- **Efeito "duplo sentido"** (piadas de duplo sentido, raras): aninhe o quadro inteiro do momento (gameplay + webcam)
  num nest. Ponha o nest parado em tela cheia numa faixa e uma cópia dele na faixa de cima com **Motion Scale de 100 a
  150 e Opacity de 100 a 0 em ~1,3 s** (eco/pop que cresce e some), por ~2,3 s. Som: um som curto de `Desktop\Arquivos\COMÉDIA\05 Momento de duplo sentido\EFEITOS SONOROS`, na altura da voz,
  no começo. **NÃO corte a trilha**:
  o SFX só dá uma leve reforçada no "quem entendeu, entendeu".
- **Webcam escondida quando a tela explica.** Se ele está mostrando ou explicando algo no jogo ("bota o negocinho
  aqui ó"), a webcam do canto sai (`disabled`) para o foco ficar na tela. O Choque (amigo) não tem webcam: quando ele
  mostra algo, o foco é o personagem dele no jogo.
- **Cartela (`titulo_XX.png`) aparece pouco:** só no começo do segredo (~20 s), depois fica desligada.
- **Shakezinho nos gritos** vale também no vídeo de segredos: webcam em tela cheia (Scale ~121) + Shakezinho.
- **Efeito "vergonha/absurdo"**, para quando ele fala algo nada a ver com o raciocínio, um absurdo, ou algo cringe
  (o palavrão não importa):
  - Webcam em tela cheia com **zoom-out lento de 100% a 91%** (Motion Scale).
  - **Lumetri Color, Vibrance de 0 a -100** no clipe, que vai ficando cinza.
  - Trilha **cortada seco** durante o trecho e cartela desligada.
  - Fecho: **`BIP_da_hora.mp4`** (vídeo + som, ~0,18 s, faixa V2/A2) logo depois, no lugar da pausa. Em seguida a
    trilha volta. Ficava numa pasta do criador (não veio para o PC do editor 2: sem ele, pular o BIP e avisar).
  - Se a webcam em tela cheia já usa escala 102 (webcam_sisi), o zoom-out fica **102 → 93** (mesma proporção de
    100 → 91). O BIP pode ir numa faixa livre acima (V3/A6) a **-6 dB**, cobrindo os ~0,18 s antes do próximo corte.
    *(decidido por mim na MARIA MOLE em 2026-12-04, ainda não validado pelo usuário)*
- **Corte de pausa depois de trilhar:** o ripple corta TODAS as faixas, inclusive trilha e riser. Prefira cortar as
  pausas antes de colocar a trilha. Se cortar depois, remova o riser da troca de bloco e coloque-o de novo 4 s antes
  do novo corte (pico no corte), refazendo os keyframes; avise que a trilha pode dar um "pulinho" no ponto cortado.
- **Certo/errado x fail:** o flash vermelho é para quando ELE erra ou fala "errado"/"fiz errado". Quando uma
  **tentativa no jogo falha** ("não deu certo"), não use o vermelho: use trombone de fail + trilha cortada (ver a skill
  `longo-3-trilhar`).

## Efeitos prontos e regras ensinadas na "VIDEO" (projeto TUDO É GIGANTE, 2026-12-06)
Ele ajeitou os primeiros 2:50 depois da minha passada e explicou. Muitos efeitos ele **copia e cola de projetos de
presets**; prefira reaproveitar esses (ex.: `app.project.importSequences` ou copiar os clipes) em vez de recriar:
- projeto de presets 1 do criador: interrogações animadas + SFX de interrogação,
  "wooow", "Kill e shake", Zoom IN/OUT, notas de dinheiro caindo (`Dollars Money Falling p  .mp4`), `(Cash) 1.mp3`,
  `Anime_wow_sound_effect.mp3`, `Certo.mp3`, `correct.mp3`, greenscreens de anime/speed lines, confete etc.
- projeto de presets 2 do criador:
  "Errado" (gráfico com Lumetri piscando + `Errado.wav`), `Awkward Moment.mp3`, `Awkward Pause 02.mp3`, Bamboo Hit,
  BooWomp, Dinheiro, Disco_arranhado etc.
  (Hoje os dois viraram o molde universal `Desktop\Arquivos\PRESETS DE EFEITOS\PRESETS.prproj`.)

Regras:
- **Cortes de fala:** muleta no começo do vídeo ("Então"), frase repetida/encheção ("Pelo amor de Deus, véi. Vamos
  abrir esse ovo.") e **bastidores**. Bastidor costuma soar diferente: ele muda o timbre, fala mais baixo (ex.: a
  contagem "3, 2, 1"). Não é regra fixa, mas é uma boa pista.
- **Zoom curto na webcam logo no começo** (~2 s, na 1ª frase) para dar energia de cara.
- **WOW quando aparece algo gigante/impressionante** (spawn raro, "olha o tamanho desse ovo"): camada de ajuste
  "wooow" (ProcAmp com brilho 0→69→0 em 0,6 s, Edge Glow, Camera Shake) + Riser2 começando ~0,8 s antes + Anime_wow
  + fx-earthquake; webcam escondida durante o efeito (~2,5 s). Variação mais forte: "Kill e shake" (tremor de
  Position, Directional Blur, flash de Brightness) + soco de zoom (Transform 100→155→135) + impacto.
- **Zoom na gameplay** (não só esconder a webcam): camada de ajuste "Zoom IN" (Transform 100→125 em 1 s) quando ele
  mostra algo na tela ou explica uma mecânica longa; "Zoom OUT" (125→100 em 1 s) logo depois. Webcam escondida durante.
- **Zoom apontado** para um detalhe da tela: Transform com escala 130–200 e Position deslocada para o canto do
  detalhe (ex.: "não tenho dinheiro pra nada" → zoom no contador de dinheiro).
- **Errado (variação):** o gráfico "Errado" do EditaPack (Lumetri: Temperature/Tint/Exposure piscando em 0,5 s +
  `Errado.wav`) serve também para situação ruim ("não tenho dinheiro pra nada"). É só variação do flash vermelho:
  alternar entre os dois.
- **Awkward** (fala que cria um silêncio constrangedor, ex.: "vai demorar 44 minutos"): pop do quadro (nest com
  Scale 100→150 e Opacity 100→0 em ~1,2 s) + `Awkward Moment.mp3`, `Awkward Pause 02.mp3` logo depois, zoom apontado
  e a trilha muda para uma calma.
- **Dinheiro** ("ele tá pagando 263 mil"): swoosh + flash com tremor (VR Glow) + notas caindo em chroma key (Ultra Key,
  escala ~277) + `(Cash) 1.mp3` a -7 dB; webcam escondida.
- **Pergunta/dúvida** ("será que eu vou conseguir…?"): interrogações animadas (várias, em posições diferentes,
  entrando em sequência) com SFX de interrogação, do PRESETS.prproj.
- **Legenda palavra por palavra** durante o zoom de webcam nas frases-chave (ex.: "o Ben vai se arrepender",
  "a última vez que eu gasto Robux"): texto com pop na largura (60→110→98→101→99,5).
- **Webcam volta deslizando** da esquerda (Position X -0,25/-0,42 → 0,132 em ~1,1 s) quando reaparece depois de
  um trecho escondida.

### Correções dele no 2º trecho da "VIDEO" (2026-12-06, 2:50–5:05), que ele achou "muito bom, pegou bem o feeling"
- **Clonar efeitos dele por script funciona:** `overwriteClip` do mesmo projectItem (in/out iguais) + copiar valores e
  keyframes componente a componente (offset relativo ao inPoint). Armadilhas:
  - O QE `addVideoEffect` insere o efeito **logo depois do Motion**, não no fim: rebusque por matchName depois de adicionar.
  - O "Transform" dele é `AE.ADBE Geometry2`, e o QE adiciona `AE.ADBE Geometry`: as propriedades batem **por índice**
    (Scale ↔ Scale Height).
  - **Cor (Ultra Key > Key Color) NÃO copia com getValue/setValue** (número de 64 bits perde precisão): o dinheiro
    ficou com fundo verde. Ler com `getColorValue()` e gravar com `setColorValue(a,r,g,b,true)`, e conferir com
    export_frame. A cor certa é o verde do clipe dele das notas (V4 ~1:37).
  - Nest/vídeo com áudio ("2", Dollars Money) colocado com as faixas de áudio travadas cria faixas A9/A10: apagar os
    clipes e `removeAudioTrack`.
- **Gameplay de fundo (V1) na altura -3:** Position (960, **-3**) = normalizado (0,5, -0,00278). Com Y = 0 vaza um
  filete no topo da tela.
- **Volume de SFX:** ele baixou SFX que ficaram altos e deixou o Level em 0 (ajusta pelo Audio Gain, como na trilha).
  Os clones de SFX dele a 0 dB somados à trilha estouram: comece mais baixo e confira.
- **Zoom apontado no número que ele cita** ("eu preciso ter uns 73 milhão"): camada de ajuste com Transform Scale
  100→130 em ~1,2 s, por ~4 s, webcam escondida.
- Nos zooms de gameplay longos ele deixou só o Zoom IN até o fim (sem o clipe Zoom OUT separado).

### Ajustes dele no resto da "VIDEO" (05:10 → fim), aprovado ("ficou muito bom")
- **Cortes de fala que ele fez** (sugira esses na próxima):
  - muletas soltas no começo de frase ("E,", "Então", "Olha", "Cara,"), de 0,1 a 1,2 s;
  - indecisão e enrolação: "E pior que não. Pô, pior que sim. Pior que não… não, não, não. Volta." (9,5 s);
  - comentário que não leva a nada: "importante é, será que paga mais que o meu?…" (4,6 s) e "Já tô com a Trail roxa";
  - frase repetida logo depois: "vamos descobrir nossa última recompensa" (2,9 s);
  - "E eu mandei".
  Lembre: efeito ou interrogação em cima de fala cortada some junto. Corte antes de aplicar os efeitos.
- **Zoom apontado na mensagem/número na tela** (gameplay V1: Motion Scale ~180–295, Position deslocada para o
  detalhe). Ele usa isso quando:
  - o chat do Ben aparece ("ele falou…", "você desbloqueou…", "Pronto, Cici…", "Você achou que ia ser de graça?");
  - ele lê valores ("paga 63 mil… 12 milhões", "490 trilhão por dia", "1QA").
  Às vezes junta um SFX curto (PingPong_Hit). Na reviravolta do Ben ele **trocou meu WOW forte por esse zoom no chat**.
- **Fail com reação** ("ele me pegou"): webcam em tela cheia (Motion Scale 137, Position ~0,47/0,47) +
  Transform 100→130 em ~1,9 s + trombone (nest com `Fail_Trombone.mp3`).
- Na reviravolta (ex.: 12,9 bilhão → "cadê meus pets?") ele tirou meu corte seco e deixou a mesma trilha correndo.
- Final ("chegamos a 1QA"): texto + Color Matte + `Certo.mp3` + `Shine.mp3` com zoom no número.
- Ele aplicou a gameplay em **Y = -3** na V1 do vídeo todo.

### Edição em lote por plano (feito no resto da "VIDEO", 05:10 → fim, 2026-12-06)
- `scripts/lib_efeitos.jsx`: carregar com `$.evalFile(new File(<caminho>))` (o arquivo é gravado em UTF-8 sem BOM).
  - Tem receitas que clonam os efeitos dele já na timeline: `wow`, `wowf`, `money`, `quest`/`questA`, `errado`,
    `awk`, `certo`, `verm`, `zoomg`, `disco`, `womp`, `impacto`, `wowN` (WOW sem esconder a webcam).
  - Também tem `music`, que alterna A3/A4 com fades e "punch", e as funções da webcam: esconder, `zoomW` e `slide`.
  - Os tempos das fontes apontam para a VIDEO: em outro projeto, ajuste as fontes para os clipes dele.
- Fluxo:
  1. `achar_frases.py <words.tsv> <frases.txt>` (linhas `id|frase`, em ordem) dá os tempos de cada gatilho.
  2. Monte o plano (`exemplo_plano_VIDEO.txt`: `music` [ini, fim, código, in, punch, 0/1 corte seco/2 fade final] e
     `fx` [receita, t, dur]).
  3. Rode as passadas separadas:
     - modo 'A' para a trilha;
     - modo 'V' para os efeitos de vídeo, com o áudio travado, e depois `cleanAudio`;
     - modo 'A' para os SFX;
     - modo 'H' para as faixas da webcam.
  4. Na webcam, junte as faixas escondidas com menos de 1,5 s entre elas e evite razor onde já há corte
     (senão sobra sliver). Depois procure slivers com menos de 0,1 s e desligue.

## Vídeo solo com webcam e jogo no mesmo bruto (revisão do "cucuzin", 2026-12-07)
O cucuzin é **vídeo de teste**: estas regras são direção, ainda vão ser lapidadas. Projeto de referência:
`Desktop\Copied_decupagem_001\decupagem.prproj`, sequência TIME LINE.
- **Zoom na gameplay sempre dentro de nest.** O bruto tem webcam e jogo no mesmo arquivo. Aninhe o trecho com o jogo
  em tela cheia e só então aplique o Transform no nest. Sem o nest, o zoom faz a webcam vazar.
- **Webcam sai quando a fala é sobre algo do jogo:** desligue o pedaço do nest da webcam. Exemplos do cucuzin: "olhar a
  última área", "essa pá", "esse boss aqui", "nos ovos, podemos abrir", "na hotbar aqui embaixo", "Tundra? Desse boss".
- **Zoom básico 100 → 105** (Transform Scale Height, linear do início ao fim do trecho) em todo trecho sem webcam,
  só para a imagem não ficar parada.
- **Transform sem keyframe não conta:** é erro de edição. Copie só Transform com movimento e trate um parado como 100 → 105.
- **Momento estranho/assustador** ("Cada segredo envolve uma coisa mais estranha que a outra"): nest com Black & White,
  Motion Scale 153 e Position Y ~0,71 (puxa para baixo), Transform 100 → 105, webcam escondida, e música de terror
  (`horrormememusic.mp3`) por baixo.
- **Zoom no dinheiro** ("1.4 quadrilhões"): nest com Motion e Transform ancorados no contador (canto inferior esquerdo,
  ~0,005/0,99), Transform **100 → 282 em 0,37 s** e depois **282 → 300 devagar** até o fim, **Shutter Angle 360**
  (motion blur). Webcam escondida.
- **Seta apontando** ("esse boss aqui"): `SETAVERMELHA.png` sobre a gameplay, Rotation 23° → -22° e Position descendo
  (y 0,25 → 0,58) em ~1,15 s, com anime wow + sino. Webcam escondida, e Transform 100 → 105 no nest de baixo.
- **Dúvidas (interrogações verde/roxa do PRESETS):** a webcam continua visível.

## Caminho alternativo (sem MCP): XML
- **Não dirigir o Premiere por cliques**: no PC do criador uma janela invisível rouba o foco a cada clique na timeline e menus aparecem como tela cinza. Sem o MCP, usar **XML** (FCP7 xmeml):
  1. Recut → `export_timeline` formato `adobe` (corte igual ao do Premiere: silêncios já removidos).
  2. Rodar `build_seq.ps1` (nesta pasta) para gerar a sequência 1920x1080 com as camadas/valores acima.
  3. Usuário importa em File > Import (ou Claude via Ctrl+I e clicando no arquivo no diálogo).
- No XML não dá para criar o nest com a tecla N; os equivalentes diretos são: webcam SISI **Scale 27,75, Position (253, 392,8), Crop Bottom 50%**; webcam TETE **Scale 37, Position (1311,8, 193), Crop Left 50%**; gameplay TETE **Scale 100, Position (1920, 540)** (Crop Right 50% opcional, a webcam já fica fora da tela). Se ele quiser os nests de verdade, fazer no Premiere.
- O `build_seq.ps1` gera V1 gameplay TETE, V2 gameplay SISI, V3 webcam TETE, V4 webcam SISI — a ordem escolhida (webcams sempre visíveis).
- Conferir o resultado com print do Program Monitor antes de dizer que está pronto.
