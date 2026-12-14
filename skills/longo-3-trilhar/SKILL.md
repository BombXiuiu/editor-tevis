---
name: longo-3-trilhar
description: Trilhar (colocar trilha sonora e SFX) nos vídeos de gameplay no estilo do canal Tevis direto na timeline do Premiere, de acordo com o mood de cada momento — entende o trecho (transcrição local + escuta do earshot), escolhe as músicas primeiro no Preset de músicas dele (no tamanho que ele cortou) e depois na biblioteca (trecho-ápice), coloca riser nas trocas de bloco que ainda não têm som de transição, SFX de impacto/fail/wow/disco arranhado nos momentos certos, música abaixo da voz com entrada de impacto (níveis no cérebro), SFX que camufla trocas e cobre saídas de música, e confere picos antes de entregar. As regras de edição ficam no cérebro (Desktop\Editor\3 Trilhagem), que vale sobre esta skill. Use quando o usuário pedir para "trilhar", colocar trilha/música/SFX/efeitos sonoros, sonorizar ou "dar gás" numa sequência do Premiere, ou para configurar a biblioteca de trilhas/SFX desta skill.
---

# Trilhar vídeos no estilo Tevis

Objetivo: trilha que acompanha o mood e dá gás, nunca "jogada sem contexto". Música muda quando o assunto/bloco muda,
SFX pontuam os momentos, a fala sempre fica clara.

Economia de crédito: avise antes de passos pesados, mantenha saídas de comando curtas (`Select-Object -First N`) e não
leia nada inteiro sem precisar.

## ⚙️ Instalação: biblioteca do usuário (fazer no 1º uso)

Esta skill veio de outro PC. **As músicas e SFX são os do usuário deste PC.** Se a seção "Minha biblioteca" abaixo ainda
tiver marcadores `<ASSIM>`, faça a configuração ANTES de trilhar:

1. Pergunte ao usuário, em poucas perguntas:
   - **Pastas de música**, em ordem de prioridade (a 1ª é a favorita), e se as subpastas são separadas por mood
     (animada, suspense, engraçada, épica, calma, rock…).
   - **Pastas de SFX.**
   - Se ele tem arquivos preferidos para cada papel da tabela "SFX por papel" (pode responder "não sei").
   - Algum som que ele **odeia** (vai para a lista de proibidos).
2. Liste as pastas com nomes curtos (`Get-ChildItem -Recurse -File | Select-Object -First 60`), sem ler tudo.
   Para cada papel de SFX sem arquivo indicado, **sugira 1–3 candidatos pelo NOME** (ex.: "riser", "whoosh", "impact",
   "boom", "fail", "trombone", "wow", "scratch", "record", "correct", "ding", "error", "buzzer") e confirme com ele.
   Se tiver o earshot, use `rank` só onde o nome não resolve. Meça a duração e o pico dos risers com `scripts/apice.py`.
3. **Grave as respostas nesta skill** (substitua os marcadores das tabelas abaixo pelo caminho completo). A skill
   `longo-2-montar` já foi preenchida (13/12/2026): o `L$.music` dela aceita o caminho completo da música, e os sons
   de acerto e erro são os do molde de presets.
4. Mostre a tabela final para ele aprovar.

## Minha biblioteca

**1º lugar: Preset de músicas** (desde 2026-12-11): `Desktop\Arquivos\PRESET DE MÚSICA\Preset Músicas.prproj`. São as
músicas que ele gosta, já cortadas por ele e separadas por marcadores de momento (seções) e check marks. Ler com
`scripts/preset_musicas.py` (sem abrir o Premiere) **toda vez**: ele atualiza o preset sempre. Usar o **in/out de lá**,
sem procurar ápice fora do trecho dele. Quando nada do preset combina, ou uma música da biblioteca combina muito
melhor, usar a biblioteca abaixo. Regras e exceções: cérebro, nota `3 Trilhagem\Músicas\Preset de músicas.md`.

**Biblioteca oficial: `%USERPROFILE%\Desktop\Arquivos`** (atualizada em 2026-12-09; o que existe hoje: nota
`Catálogo de sons e músicas` do cérebro, regerada pelo `_ferramentas\catalogo_sons.py`). Vale sobre qualquer outro
caminho. Organizada **por momento**: `EMOÇÃO`, `JOGO`, `COMÉDIA`, `FALA`, `ESTRUTURA DO VÍDEO`, `COMPETIÇÃO`, cada uma
com subpastas `NN Momento ...` e, dentro de cada momento:
- `MÚSICAS COM COPYRIGHT (Epidemic)`: licenciadas pela Epidemic, **podem ir em vídeo real**.
- `MÚSICAS SEM COPYRIGHT (YouTube)`: biblioteca do YouTube, podem ir em vídeo real.
- `EFEITOS SONOROS`: os SFX daquele momento.

Como escolher: identifique o momento da cena → abra **só** a pasta desse momento → música e SFX saem dela.
Pasta vazia ou sem o que precisa: **avise o usuário**; não pegue de outro lugar sem perguntar.

**Músicas que existem hoje** (2026-12-09):

| Pasta | Epidemic | YouTube |
|---|---|---|
| `EMOÇÃO\06 Momento de tensão` | 52 | 2 |
| `JOGO\09 Momento de desafio` | 33 | 0 |
| `EMOÇÃO\08 Momento de empolgação` | 18 | 0 |
| `EMOÇÃO\04 Momento de medo` | 0 | 1 |
| `COMPETIÇÃO\03 Situações de competição` | 1 | 0 |
| `MÚSICA GERAL\YOUTUBE` (fundo geral) | — | 5 |

Os outros momentos ainda **não têm música**: se a cena pedir um deles (feliz, triste, calmo, engraçado…), avise e
sugira a pasta mais próxima, sem decidir sozinho.

**Nunca usar:** `MÚSICA GERAL\_NÃO USAR (música de jogo, anime ou desenho)` e `MÚSICA GERAL\_RISCO (origem não
confirmada)`. Só música de fonte 100% certa. **Exceção (regra dele, 2026-12-11):** música que ele colocou (no preset ou
numa edição dele) pode, mesmo de jogo/anime. É exceção, não lista segura: **nunca** copiar essas músicas para as
pastas Epidemic/YouTube de `Arquivos`.
**Só em vídeo de TESTE:** `Desktop\TEVIS EDIÇÃO\MÚSICAS` e `Desktop\TEVIS EDIÇÃO\EFEITOS SONOROS` (muitas com copyright).
Essa pasta só existe no PC do editor 1; no PC do editor 2 não há biblioteca de teste.

**SFX gerais:** `Arquivos\EFEITOS SONOROS` (swooshes, impacto e, desde 13/12, cópias dos sons dos presets). Os outros
SFX ficam na pasta do momento.
**SFX dos presets:** `Arquivos\PRESETS DE EFEITOS\ARQUIVOS DOS PRESETS\EFEITOS SONOROS` (vêm junto com cada preset).

**Volume e posição dos SFX** (regras da montagem, valem aqui): o SFX fica na **altura da voz ou um pouquinho acima**
(voz ≈ −20 dB de média, pico ≈ −6 dB); o som de troca de momento **bate em cima do corte** (adiantar o clipe pelo
tempo em que o som acontece no arquivo). Detalhes em `Desktop\Editor\2 Montagem\Efeitos por momento.md`.

**SFX por papel** (conferido no molde `PRESETS.prproj` e no vídeo modelo 12-12 Tevis em 13/12/2026; o que o molde ou o
cérebro disserem vale sobre esta tabela). `P\` = `Arquivos\PRESETS DE EFEITOS\ARQUIVOS DOS PRESETS\EFEITOS SONOROS\`,
os sons do molde. **Sons de preset** (acerto, erro, dinheiro, wow, impacto, banido, clique…) entram na montagem
(subetapa 2.2) junto com o preset: no molde, cada som fica embaixo do marcador do preset
(`longo-2-montar\scripts\molde_sons.py` lista preset → sons) e a regra de uso está no `Catálogo de presets` do cérebro.
Na trilhagem, os sons que mexem com a música:

| Papel | Arquivo (em `Arquivos`) | Uso / volume inicial |
|---|---|---|
| Riser (troca de bloco, assunto bem diferente) | `P\suspenseshorts.mp3` (molde: TRANSIÇÃO DE RISER, com `P\CâmeraFlash.mp3` no corte) ↔ `ESTRUTURA DO VÍDEO\01 Momento de troca de assunto\EFEITOS SONOROS\Batman Transição.wav` | pico no frame do corte, -17 dB, fade de entrada ~1 s; pouco (enjoa). Se a montagem já pôs a transição, não repetir |
| Riser curto / whoosh | `EFEITOS SONOROS\Swoosh 01.wav` ↔ `EFEITOS SONOROS\Swoosh 02.mp3` ↔ `EFEITOS SONOROS\Swoosh 03.mp3` | termina no corte |
| Impacto | `P\Impacto.mp3` ↔ `P\The Rock.mp3` ↔ `P\surpresapessoas.mp3` (molde: IMPACTO, um só por vez) ↔ `EMOÇÃO\07 Momento de surpresa\EFEITOS SONOROS\BUUOOOM.mp3` | começa no frame do corte; desce num fade longo (~2,3 s) |
| WOW / impressionar | `P\Anime Wow.mp3` + `P\MagicMoFlare.mp3` (molde: ITEM MUITO RARO, sempre os dois) | só em algo realmente impressionante, nunca em cima da fala |
| Disco arranhado (piada) / camuflar troca de contexto | `COMÉDIA\04 Momento de silêncio constrangedor\EFEITOS SONOROS\DJ Stop.mp3` | no corte seco da trilha; marque in/out só no arranhão |
| Troca de momento brusca | `EMOÇÃO\08 Momento de empolgação\EFEITOS SONOROS\Dj 2.mp3` | começa ~0,18 s antes do corte, −10,5 dB |
| Troca de assunto (leve) / batida cômica | `COMÉDIA\01 Momento engraçado\EFEITOS SONOROS\Bamboo Hit.mp3` (cópia em `ESTRUTURA DO VÍDEO\01`) ↔ `COMÉDIA\01 Momento engraçado\EFEITOS SONOROS\Ba Dum Tss.mp3` | a batida do Bamboo Hit (0,35 s do arquivo) cai no corte |
| Fail sutil (womp) | `P\Boo Womp.mp3` (molde: ESTICADA) | |
| Fail de tentativa (trombone) | `JOGO\06 Momento de derrota (fail)\EFEITOS SONOROS\Triste Trompete.mp3` ↔ `JOGO\06 Momento de derrota (fail)\EFEITOS SONOROS\Fail.wav` ↔ `P\Bob esponja triste.mp3` (card "fail" do molde) | com Studio Reverb |
| Suspense curto (pergunta de perigo, plano) | `P\Suspense 2.mp3` ↔ `P\suspenseshorts.mp3` ↔ `P\Zelda Suspense.mp3` ↔ `P\Efeitos Sonoros de Suspense - MAIS USADOS - 320.MP3` | um só, na pergunta |
| Triste (corta a música de outro mood) | `P\Sad Piano.mp3` ↔ `P\Melodia Triste.mp3` (molde: TRISTE) | `Música Triste` só depois que ele confirmar a origem |
| Duplo sentido | pasta `COMÉDIA\05 Momento de duplo sentido\EFEITOS SONOROS` | sem cortar a trilha |
| Fecho de cringe (bip) | **falta**: não há bip em `Arquivos` (o `BIP_da_hora.mp4` era do PC do criador) | avisar e perguntar |

**Proibidos:** nenhum até agora (2026-12-09).

**Variação:** se houver mais de um arquivo para o mesmo papel, alterne entre eles ao longo do vídeo para não ficar
batido. Anote aqui pares de variação (ex.: certo A ↔ certo B).

## Ferramentas

- **earshot** (opcional, escuta local sem custo de crédito): MCP `mcp__earshot__*` ou CLI `python -m earshot`.
  `rank` (qual arquivo combina com um mood), `find` (melhor trecho dentro de um arquivo), `timeline` (o que acontece
  em cada momento de uma mixagem + loudness/clipping). A 1ª busca numa pasta é lenta (indexa), as seguintes são rápidas.
  **Sem earshot:** escolha pelo nome/subpasta de mood, ápice por `scripts/apice.py`, e confira clipping com ffmpeg
  `volumedetect`/`ebur128` no WAV exportado.
- **Preset de músicas:** `python scripts/preset_musicas.py` (lê o preset padrão) ou `... <arquivo.prproj> --json saída.json`.
  Lista em ordem: seção, check marks, faixa, in/out no arquivo, duração, volume e caminho de cada música; avisa se o
  arquivo sumiu. Só lê. Teste: `teste-023-preset-musicas-leitura`.
- **Ápice das trilhas:** `python scripts/apice.py arq1 arq2 …` (todas as candidatas numa chamada) imprime a duração e o
  segundo em que a faixa chega perto do volume máximo (o começo da parte "cheia").
- **Transcrição local:** `python scripts/transcrever.py <wav> [modelo]` (faster-whisper, pt, CPU). Gera `<wav>.txt`
  (frases com tempo) e `<wav>.words.tsv` (palavra a palavra). Precisa de `pip install faster-whisper soundfile soxr numpy`.
  NUNCA use o `transcribe_audio` do MCP do Premiere: ele sobe o áudio para um serviço externo pago.

**Junto com a skill `longo-2-montar`:** siga o "Fluxo econômico" dela: a trilha vira o bloco `music` do plano
e é aplicada por `L$.music` (`lib_efeitos.jsx`) numa chamada só; o mood de cada mini-momento sai do resumo de 15 s do
`gatilhos.py`; conferência com um export WAV + `checar_audio.py`.

## Regras de gosto (estilo do canal)

**Antes de tudo: o mood vem do TOM da fala, não do assunto.** Ouça como ele fala cada trecho: enérgico/empolgado,
mistério, triste ou brincadeira. Ex.: segredo falado com empolgação pede trilha animada, mesmo que o tema pareça
"mistério". Na dúvida, escute com o earshot ou pergunte.

1. **Trecho-ápice, não o início:** pegue a parte da trilha onde ela cresce/a batida vira e alinhe com a mudança de
   assunto (`apice.py` ou `earshot find`). Marque o in-point no item (`set_item_in_out`) antes de colocar. Para uma
   revelação, alinhe o FIM do ápice com o momento revelado.
2. **Toda troca de bloco = transição que costura uma música na outra.** O riser/whoosh tem que INCORPORAR a
   passagem, nunca "riser entra e a trilha nova vai surgindo depois", e sempre com **suavidade** (SFX empilhados ficam
   forçados):
   - **Riser longo inteiro, com o PICO no frame da troca** e o rabo continuando no bloco novo, a **-17 dB**, com
     **fade de entrada de ~1 s**.
   - Riser curto terminando no corte, a ~0 dB (baixo demais não se ouve).
   - **Onde a montagem já tem Dj 2, Bamboo Hit ou transição: sem riser extra** (regra dele, 09/12; cérebro
     `Volumes e transições`).
   - Um SFX de subida por troca, variando entre risers e whooshes. Impacto **começando exatamente no frame do corte**,
     em outra faixa, quando couber.
   - **Trilha nova entra "na pancada" ("cheguei"), SEM fade de -40:** ~10 dB acima do corpo por 0,7 s, descendo ao
     corpo em ~1,5 s (regra dele, 2026-12-11; corpo na regra 6).
3. **Começo de vídeo pede energia/curiosidade/épico**, nunca trilha "paradinha". Gancho: algo épico com o ápice na
   revelação.
4. **Comédia:** em piada rápida NÃO coloque golpe de trilha engraçada. Corte a trilha **seco** e ponha o disco
   arranhado bem no corte. Depois volte com uma BG neutra que não destoe do estilo anterior.
5. **Fail de tentativa no jogo** ("não deu certo"): trombone com Studio Reverb + **trilha cortada seco por ~2 s**,
   depois ela volta. Som de erro é só para quando ele erra ou fala "errado".
   **Piada de contradição** (alguém promete uma coisa e faz o oposto): corte a trilha, duplique a fala com **Studio
   Reverb e fade de ~2 s** (eco) e ponha a batida cômica logo depois.
   **Duplo sentido** (raro): SFX na altura da voz, SEM cortar a trilha.
   **Fala absurda/cringe:** trilha cortada seco + bip no fecho (-6 dB); a trilha volta com fade rápido -30 → -22 dB em
   0,25 s.
   **Fail genérico:** womp/trombone sutil. **Impressionar:** WOW só quando é REALMENTE impressionante e nunca por cima
   da fala.
6. **Volume da trilha** (os números moram no cérebro: `Desktop\Editor\3 Trilhagem\Volumes e transições.md`; em
   2026-12-11 ele achou a trilha alta e baixou ~10 dB). Como fazer: medir a média do trecho usado
   (`ffmpeg -ss <in> -t <dur> -i <arq> -af volumedetect -f null -`) e aplicar a fórmula da nota (Epidemic e
   preset/jogo têm fórmulas diferentes). Corpo por keyframe de Level; entrada "cheguei" (regra 2); **acima da voz só
   em pico de emoção**, por 1–2 s. Fade de −40 só na 1ª trilha.
7. **SFX na altura da voz** (≈ −20 dB de média; raramente um pouco acima). Os de meme/pack chegam a 0 dB e estouram:
   comece em -8 a -12 dB de Level e confira o clipping.
7b. **Onde ele pôs SFX no "cucuzin"** (vídeo de teste, 2026-12-07; direção, ainda vai ser lapidada):
   - Pergunta de perigo ("tem chance de você morrer?"): suspense curto (`suspense-3-talkshow.mp3`) na pergunta.
   - Decepção ("aqui só tem essa pá"): peido seco (`dry-fart.mp3`) logo depois da palavra.
   - Vergonha ("Eu sou burro"): o Boo Womp começa **junto** com a frase, não depois.
   - Dinheiro ("tô com 1.4 quadrilhões"): o som de dinheiro entra ~1 s **antes** da frase, como antecipação.
   - Algo apontado na tela (seta no boss): anime wow + sino juntos com a seta.
   - Momento estranho/assustador: música de terror meme (`horrormememusic.mp3`) por baixo da fala.
8. **OST de jogo meme fora do preset** só em momentos estranhos/cômicos curtos. OST que está no Preset de músicas
   pode ir como trilha de fundo normal (é escolha dele).
9. **Trilha troca a cada mini-momento (~10–20 s)**, não uma por bloco de minutos: cada mini-momento ganha a trilha que
   pega a média do que acontece e do mood, no ritmo da cena. Alterne entre as duas faixas da trilha (no ovo, A7/A8; ver passo 1) com sobreposição curta
   (~0,5–1 s). Pode reusar trilhas. Risers/impactos ficam para as trocas de bloco grandes.
10. **Volume pelo ganho do clipe:** baixe o ganho de cada música até uma altura confortável e use keyframes de Level só
    para entrada/saída (o MCP não expõe o Audio Gain: o equivalente é o Level). Confira de ouvido/earshot.
10b. **Música + SFX** (regras no cérebro, `Regras principais da trilhagem` 11–15). Como fazer:
    - **Camuflagem na troca de contexto:** SFX do momento (ex.: DJ Stop) em faixa livre, batendo no corte; a música nova
      começa junto (entrada "cheguei").
    - **SFX que cresce cobre a saída:** o SFX começa ~1 s antes do fim da música; na música, transição de áudio de ~1 s no
      fim (`add_audio_transition_to_clip`, Constant Power) para ela descer enquanto o SFX sobe.
    - **Não repetir:** antes de pôr um SFX, olhe A3–A6 e as faixas de SFX nos ~20 s anteriores; se o mesmo arquivo (ou o
      mesmo trecho dele) acabou de tocar, escolha outro do mesmo papel.
    - **SFX emocional de outro mood** (ex.: Sad Piano numa música de adrenalina): corte a música no SFX com transição
      curta (~0,3 s) e volte com ela (ou outra) depois do SFX.
    - **Vídeo inserido no meio:** a música para antes do clipe e volta depois dele (mesma música, do ponto seguinte).
11. **Pausas antes da trilha:** corte as pausas ANTES de trilhar. O ripple corta todas as faixas: se cortar depois,
    recoloque o riser da troca de bloco (pico no novo corte) e avise do possível "pulinho" na trilha.

## Passo a passo

0. **Leia o Preset de músicas** (`python scripts\preset_musicas.py`). Ele é o 1º lugar para escolher.
   **E pergunte, sempre (regra dele, 2026-12-09): "A trilha vai ser com músicas da Epidemic ou do YouTube?"** (vale
   para a parte que vier da biblioteca).
   Use só a pasta escolhida (`MÚSICAS COM COPYRIGHT (Epidemic)` ou `MÚSICAS SEM COPYRIGHT (YouTube)` de cada momento).
   Hoje o YouTube não tem música suficiente para um vídeo inteiro: diga isso ao perguntar, mas pergunte mesmo assim.
   Se faltar música no momento com a fonte escolhida, avise e pergunte; não misture as fontes sozinho.
1. **Sequência:** confirme com o usuário qual sequência trilhar (`list_sequences`). Ative-a e crie checkpoint
   (`create_sequence_checkpoint`, `include_snapshot: false`). Veja as faixas livres com `get_timeline_summary`.
   Padrão: a montagem já usa A1 jogo, A2 voz e **A3–A6 para os SFX** (não mexer nelas). A trilha vai em **duas faixas
   novas no fim** (no ovo: A7/A8, alternando). SFX novo da trilhagem: faixa livre depois das da trilha.
   Crie as faixas no fim (`q.addTracks(0,0,N,1,<índice no fim>)`), nunca no topo, e confira as contagens de clipes.
2. **Ouvir o trecho:** exporte a sequência só em áudio (`export_sequence` com o preset "Waveform Audio 48kHz 16-bit" do
   Media Encoder; procure o `.epr` em `C:\Program Files\Adobe\Adobe Media Encoder <versão>\MediaIO\systempresets\`)
   para uma pasta de trabalho (ex.: o scratchpad). Rode `earshot timeline` (só as ~45 primeiras linhas), se houver, e
   `python scripts\transcrever.py <wav>`.
3. **Mapa de mood:** divida em blocos (gancho, conversa, cada segredo/desafio, piadas, fails, revelações). Use cartelas
   de título e a transcrição para achar as trocas. Mostre a tabela tempo → momento → mood → trilha/SFX.
   Timecodes `HH:MM:SS:FF` numa sequência 60 fps: segundos = SS + FF/60.
4. **Escolher:** por bloco, primeiro o **Preset de músicas** (seção/check mark do momento; usar o in/out de lá, sem
   ápice). Sem música que combine: candidatas pelas subpastas de mood da "Minha biblioteca" (ou
   `earshot rank "<mood em inglês>" "<pasta>" --top 3`). Ápice com `apice.py` (todas numa chamada). Para SFX: use a
   tabela "SFX por papel"; nome do arquivo primeiro, earshot depois. SFX longos: marque in/out antes de colocar.
5. **Colocar** (sempre em ordem cronológica, uma operação por vez):
   - `import_media` (sem `target_bin` se o bin não existir).
   - `set_item_in_out` no item (in-point do ápice) → `overwrite_clip` na faixa da trilha (ou do SFX novo). **NUNCA `add_to_timeline`**: ele faz
     insert e empurra a timeline toda.
   - Cada overwrite corta o rabo do clipe anterior na mesma faixa. Depois ajuste os finais com `set_clip_duration`
     (`keyframe_policy: "preserve"` se já houver keyframes); a última trilha costuma passar do fim da sequência.
   - Um SFX colocado depois pode cobrir outro na mesma faixa se for mais longo; confira a faixa no fim.
   - Remover: `remove_from_timeline` (sem ripple). **Nunca** ripple/extract/lift na trilha: a fala e o vídeo não podem
     mudar nesta etapa.
   - Música do preset: importe o arquivo do caminho que o `preset_musicas.py` mostrou e use o in/out de lá.
6. **Volume:** `add_audio_keyframes` por trilha (regra 6) e `set_clip_volume` nos SFX (regra 7).
7. **Conferir:** a fala da trilha tem que ser **igual à da montagem**:
   `python -I Desktop\Editor\_ferramentas\fala_trilha.py <prproj> "<TIME LINE da montagem>" "<TIME LINE da trilha>"`
   (teste-025). Se algo da fala sumiu ou sobrou, pare e avise (no ovo, 2026-12-10, sumiu 1,5 s da fala em 0:08).
   Rode também `nest_sincronia.py <prproj> "<TIME LINE da trilha>"` (cópia do gameplay fora do lugar, ovo 2:47). Reexporte o WAV e confira loudness e clipping (`earshot timeline`, 1ª linha, ou ffmpeg). Clipping que
   cai num trecho seu → abaixe o clipe responsável. Clipping que já existia no áudio do jogo: avise e não mexa sem
   pedir. Diga claramente o que não foi reconferido.
8. **Entregar:** tabela final tempo → trilha/SFX, o que mudou e o que o usuário deve ouvir. Quando ele aprovar ou
   reprovar uma escolha, **anote o gosto no cérebro** (`Desktop\Editor\3 Trilhagem`: Músicas por momento, Volumes e
   transições; o que não couber, na Caixa de aprendizados). A seção abaixo é só um resumo de referência.

## Jeito que funcionou no 12-12 Tevis (13/12, aprovado com 1 correção só)
1. Plano por blocos de história (tempo → momento → músicas em ordem), quase tudo do Preset de músicas (tamanho de
   lá) e Epidemic só nos picos (corrida, ovo valioso, voo, revelação, vitória). Inspiração nas trilhas aprovadas
   (ovo e 12-12, cérebro `Músicas por momento`), adaptando ao tipo do vídeo.
2. `scripts/exemplo_plano_trilha_12-12.py` (copiar e trocar blocos/buracos do vídeo novo): pega os cortes da
   decupagem (troca de música sempre em corte), mede a média de cada trecho com ffmpeg e calcula o Level pela
   fórmula do cérebro; buracos = transições da propaganda e SFX emocional (Música Triste, Sad Piano). Grava
   `plano_trilha.csv`; mostrar a tabela e esperar o ok.
3. CSV → `trilha.txt` (`ini|fim|in|level|arquivo`) e `scripts/colocar_trilha.jsx` (com `lib_dump.jsx` e
   `lib_colocar.jsx` da `longo-2-montar`): sequência nova, 2 faixas no fim, alternando, entrada "cheguei", troca de
   0,5 s, fade final; confere que as outras faixas não mudaram.
4. Conferir: `fala_trilha.py` (aceita A1 vazia nas duas: teste-109), `nest_sincronia.py`, `sfx_silencio.py`, picos da
   mistura (baixar a música que estoura junto com SFX; ex.: Gossip Talk −4 dB) e `densidade.py` (teste-110).
- **Correção dele:** música de raiva (DOOM) só durante o berro, cortada logo depois (regra 16 do cérebro).
- Outros scripts deste vídeo: `scripts/exemplos-12-12/` (ler o `LEIA-ME.txt`; caminhos são do 12-12).

## Trilhas aprovadas pelo usuário
(preencher com o uso: arquivo, a partir de que segundo, em que tipo de momento)

**12-12 Tevis (13/12, drama/comédia):** tabela no cérebro (`Músicas por momento.md`). Base de comédia/drama: Sneaky
Snooper, Hidden Agenda, Scheming Weasel, Marty Gots a Plan, Gossip Talk, Sans, Mirage Saloon, Monkeys Spinning
Monkeys, Música de Elevador, Boulangerie; tensão: Mountain King, Ghostpocalypse, Naruto Tensão, Gohma; revelação/fim:
The Great War, Megalovania, Death By Glamour, Nothing Can Conquer Us Now, Fallen Down.

**Revisão dele no ovo (2026-12-11):** baixou ~10 dB as Epidemic, refez o começo com músicas dele (Gohma, Death By
Glamour, Mountain King; fim com Fallen Down) e ensinou camuflagem/SFX que cresce. Tabela da versão final no cérebro
(`Músicas por momento.md`).

**Aprovadas no 1º vídeo oficial "roube um ovo bosses sumiram" (2026-12-09, Epidemic, podem ir em vídeo real).** Ele
assistiu e gostou bastante; ajustes finos ficam para depois. Projeto `Desktop\EDITAR\roube um ovo bosses sumiram`,
sequência `TIME LINE (trilha)`, faixas A7/A8. Tabela completa (tempo → momento → música → a partir de) em
`Desktop\Editor\3 Trilhagem\Músicas\Músicas por momento.md`. Resumo do gosto:
- Mistério/gancho: Thriller Mind Games (47 s). Tensão de história: Covert Affairs (2:00), Dark Mind (51 s), Enemy Lines.
- Aventura/explorar: Cinematic Quest (14 s), Trails of Legends (1:30), Camp Crossing (39 s), Light-Footed (53 s).
- Desafio/parkour: Thrill of the Chase (7 s). Medo: Apprehensive at Best (12 s). Triste: Everything We Ever Had (26 s).
- Boss/luta: Dense Burden (2 s), The Great War (1 s), Highest Gear (1 s), Downtown Sewer Chase (0 s).
- Vitória: Nothing Can Conquer Us Now (1:04). A pasta `JOGO\05 Momento de vitória` ainda não tem música.

Aprovadas no "cucuzin" (2026-12-07). **Têm copyright: só para teste**, não usar em vídeo real. Servem de referência de gosto (estilo/energia) para escolher músicas parecidas na `Arquivos`.

| Arquivo | A partir de | Momento | Volume |
|---|---|---|---|
| Undertale OST - Spider Dance.mp3 | 0 s | gancho do vídeo ("os 10 segredos mais raros") | fade -40 → -22 em 0,5 s |
| Lost Woods (Zelda OoT OST) | 2 s | 1º segredo, explorando com perigo/curiosidade | -17,5 → -22 |
| Sneaky Snooper (Jason Shaw) | 0 s | brainrot/boss, tom de "aprontando", cortada seco no fail | -17,5 → -22 |
| Monkeys Spinning Monkeys | 30 s | ovos/hotbar/dinheiro, tom leve e bobo | -17,5 → -22 |
| In the Hall of the Mountain King | 88 s (parte que cresce) | fecho com dúvida/decisão ("qual ovo roubar?") | -17,5 → -22 |

Valeu também (cucuzin): sem riser/whoosh nas trocas quando o vídeo é curto e a troca já tem SFX de efeito; trilhas
alternando com ~0,5 s de sobreposição (no cucuzin eram A5/A6; hoje as faixas seguem o passo 1).

## Economia de tokens no MCP do Premiere

- `get_full_sequence_info` SEM `track_index` devolve ~10 mil tokens. Use sempre `track_type: "audio"` + `track_index`
  + janela `start_seconds`/`end_seconds` + `clip_limit` pequeno.
- Para descobrir só o ID de um clipe, consulte uma janela de 1 s na faixa dele.
- `get_timeline_summary` é barato para visão geral.
