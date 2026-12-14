---
tipo: catálogo
etapa: montagem
---
Volta: [[Montagem]] · Regras gerais dos presets: [[Presets]]
Molde: `Desktop\Arquivos\PRESETS DE EFEITOS\PRESETS.prproj`, sequência `_MOLDE (duplique este)`. Cada preset tem um
marcador com a ficha. Lido do molde em 09/12/2026.

## Como ler
- ✅ **ensinado:** ele explicou quando usar; o Claude pode usar sozinho.
- ⏳ **falta:** existe no molde, mas falta explicação ou ele ainda vai arrumar. Não usar sem perguntar.

## Como um preset novo entra (combinado em 09/12)
1. Ele cria o preset no molde e **explica** (o que é, quando usar, quando não usar, som).
2. O Claude escreve a ficha aqui com ✅ e as palavras dele, no molde abaixo.
3. Primeiro uso num vídeo: o Claude anota o timecode em **Usado em**. O que ele manteve na revisão = caso aprovado;
   o que ele mudou = regra nova na ficha (com data). Assim o Claude aprende **o momento**, não só o efeito.

Molde da ficha:
```
- ✅ **NOME** — categoria
  - Quando: ...           (frases/gatilhos dele entre aspas)
  - Quando não: ...
  - Como: ...             (visual)
  - Som: ...
  - Regras das revisões: ...
  - Usado em: vídeo timecode (✔ aprovado / ✎ ele mudou)
```

## Fala
- ✅ **CLICAR AQUI (mouse + zoom)** — FALA
  - Quando: "vamos clicar aqui", "vamos clicar aqui agora" (quase sempre ícone de loja).
  - Como: zoom centralizado e forte no que ele fala; mouse sai da esquerda até o centro e termina com o clique.
  - Som: Stone Sliding na entrada (este arquivo, não outro) + Mouse Click no fim.
  - Usado em: ovo 6:52 (✎ ele tirou).
- ⏳ **IDEIA (lâmpada + seta)** — FALA · veio do Vegas sem explicação. Ícone de ideia + seta vermelha; som Minecraft XP.
  - Usado em: ovo ~11:34 (✎ ele tirou: trecho pedia vídeo mais limpo).
- ✅ **FLASH DE CÂMERA (transição)** — FALA · explicado por ele em 11/12 (molde 1:51:41 e 1:52:24).
  - Quando: "muito usada para início de vídeo" e "em momentos de transição de vídeo" (ex.: entrar e sair de um
    vídeo inserido no meio).
  - Como: flash branco (Color Matte com transição), um ou dois; som CâmeraFlash em cada flash.
  - Usado em: ovo 0:00 (início) e 2:48 / 3:21 (entrada e saída do vídeo inserido) (✔ ele mesmo pôs, 11/12).

## Jogo
- ✅ **DANO / SURPRESA / MORTE (flash vermelho)** — JOGO
  - Quando: tomou dano, algo caiu nele, levou golpe do nada.
  - Como: **uma piscada** vermelha (0 → 80 → 0 em 0,95 s), junto do som. Duas piscadas só em erro/resposta errada.
  - Som (pelo momento): Minecraft Morrendo = dano/golpe · Warning = pego de surpresa · Lego Break = morreu.
  - Usado em: ovo 8:20 (✎ ele trocou 2 piscadas por 1 e corrigiu o molde).
- ✅ **CORRIDA / FUGA (speed line + tremor)** — JOGO
  - Quando: ele está correndo. Como: speed line + tela tremendo rápido.
  - Tremor: efeito **Impact Camera Shake** na base (molde 1:00:11, exemplo numa imagem; pode ser vídeo). Explicado em 11/12.
  - Som: Dente Tremendo = fugindo de perigo · Cartoon Correndo / 2 = fuga cômica.
  - Usado em: ovo ~11:40 (✎ ele tirou: luta final pedia vídeo mais limpo).
  - Usado em: ovo 0:02 (✔ ele mesmo pôs, 11/12): imagem + speed line + Dente Tremendo no gancho.
- ✅ **PARAÍSO / ÁREA SECRETA (estrelas)** — JOGO
  - Quando: descobriu área secreta, achou tesouro, achou algo lindo. Como: estrelas por cima (green screen).
  - Som: Céu + Brilho Mágico (os dois).
  - Regra: troca de situação no meio = o preset inteiro termina no corte (+ Dj 2 se o corte for brusco).
  - Usado em: ovo 6:31 (✎ ele cortou na troca de situação e pôs Dj 2).
- ✅ **ITEM MUITO RARO** — JOGO
  - Quando: conseguiu algo muito raro (item, pet, sala de tesouro valiosa). Como: speed line de anime.
  - Som: Anime Wow + MagicMoFlare (sempre os dois).
- ✅ **VERDE: CORRETO / DINHEIRO** — JOGO
  - Quando: "correto", "acertei"; ganhou, falou ou mostrou dinheiro.
  - Como: **uma piscada** verde (0 → 34 → 0 em 1,03 s), junto do som.
  - Som: Correto (principal), Correto 1 (variação); Dinheiro Caixa para dinheiro.
  - Usado em: ovo 11:47 com Victory (✎ ele trocou várias piscadas por 1 e corrigiu o molde).
- ✅ **CERTO (verde) | ERRADO (vermelho)** — JOGO
  - Quando: acertou/errou **a resposta** (pergunta, quiz). Único preset com várias piscadas.
  - Som: Correto 2 · Resposta Errada.

## Emoção
- ✅ **TENSÃO / MEDO (vignette)** — EMOÇÃO
  - Quando: tensão, medo; encontrou boss, monstro, algo sombrio. Uso bem específico.
  - Como: vignette 0 → 90 no pico do som → 0 no próximo corte, com ease.
  - Som: Suspense 2 + Minecraft Som Caverna.
- ✅ **TRISTE (vignette cada vez mais forte)** — EMOÇÃO
  - Quando: momento triste. Som: Sad Piano, Música Triste ou Melodia Triste (um ou combinados).
  - ⚠️ "Música Triste" tem origem não confirmada (`MÚSICA GERAL\_RISCO`). Em vídeo publicado, usar Sad Piano ou
    Melodia Triste até ele confirmar a origem.
- ✅ **IMPACTO (zoom com fade)** — EMOÇÃO
  - Quando: momento de impacto. Como: a mesma cena com zoom aparecendo em fade por cima.
  - Som: uma variação (surpresapessoas, Impacto, The Rock) + Church Bell Ring 3.

## Comédia
- ✅ **ESTICADA (percebe algo idiota)** — COMÉDIA
  - Quando: percebe algo idiota, não entende a piada, derruba algo. Como: tela estica na horizontal. Som: Boo Womp.
- ✅ **ESTICADA P&B (bobagem muito burra)** — COMÉDIA
  - Quando: faz uma bobagem muito burra. Como: estica + preto e branco. Som: Boo Womp + Risadas Background.

## Estrutura do vídeo
- ✅ **TRANSIÇÃO DA PROPAGANDA (a cada ~3 min)** — ESTRUTURA
  - Quando: perto de cada 3 min (anúncio do YouTube). Não em cima de clímax: espera o momento passar.
  - Como: cena até o 1º corte; no meio **nada** de jogo, webcam ou voz; continuação no 2º corte (empurra o resto).
  - Usado em: ovo 3:26 (✔ a dele), 5:59 e 8:31 (✎ corrigidas). Conferência: teste-012.
- ⏳ **INSCREVA-SE / LIKE / SININHO** — ESTRUTURA · **não usar**: ele vai arrumar o preset (09/12).
  - Usado em: ovo 12:56 (✎ ele tirou para arrumar).
- ✅ **WEBCAM ENTRANDO (fora do molde)** — regra em [[Webcam]]: só quando o zoom esconde a webcam; swoosh 01/02/03.

## Minhas regras novas (editor 2, revisão dos presets do "12-12 Tevis", 12/12)
- **VERDE: DINHEIRO** — sempre que ele **ganha, fala ou mostra quantia de dinheiro**, ou diz que alguém é rico
  ("podres de ricas", "recompensar elas", "nada de dinheiro"). Verde piscando uma vez na faixa acima do vídeo +
  **um só** som de dinheiro. Ex.: 12-12 Tevis 1:14:11 (ele pôs: verde + Dinheiro Caixa), 2:01:59, 2:44:16, 2:57:27.
  - **Rodízio do som:** cada uso pega a próxima variante de som de dinheiro/correto; acabou a lista, recomeça da
    mais antiga.
- **ESTICADA** (sem P&B) — "percebe algo idiota" também vale para ele mesmo constatar algo ruim/bobo de si
  ("dez de velocidade", 1:15:01). Faz-se com **camada de ajuste** (Transform: Scale Width 100 → 129 → 134 em
  1,13 s, Uniform Scale desligado), porque a timeline é feita de nests e não de uma imagem 1920x1080.
- **IMPACTO** — som **só um** (a variação que ele pedir ou a próxima do rodízio: Impacto, The Rock,
  surpresapessoas). Sino só se ele pedir. Ex.: 1:26:40 (Impacto), 2:09:22 "o tamanho desse pet" (The Rock),
  3:33:45 (ele pôs o som, falta o visual), 4:40:44 zoom no painel.
- **ERRADO (vermelho piscando + Resposta Errada)** — só quando **ele erra algo** (quiz, perdeu, fez errado).
  ~~Também para "serem banidas"~~: corrigido pelo editor 2 em 13/12 → usar o BANIDO abaixo.

### Revisão do editor 2 nos primeiros 3:35 do "12-12 Tevis" (13/12)
- **BANIDO** (molde 3:06:00) — quando ele diz "banido", "foi banido", "vou ser banido", "serem banidas". Som
  **Banido** (`JOGO\08 Momento de erro`, voz dizendo "banido") **na palavra**, −5 dB + **piscada vermelha única**
  (0 → 80 → 0 em 0,95 s, como o DANO) + **Soco 1** (`COMÉDIA\01 Momento engraçado`) para dar impacto. O som do soco
  começa em **1,3 s do arquivo** (antes é silêncio). Ex.: 2:30:51.
- **ENTREI** (molde 2:29:25) — "entrei no servidor", "entrei na chamada", alguém entra na chamada dele; julgar pelo
  contexto. Som **Discord Entrando** na palavra + **shake rápido e forte que se dissolve** (~0,7 s; camada de ajuste
  com Transform tremendo e voltando ao normal, escala 108 → 100 para não mostrar borda). Ex.: 1:11:01.
  Sonoplastia: **quanto mais ambientação, melhor**.
- **EMOÇÃO MUITO FORTE** (molde 3:10:00) — ex.: "elas vão receber **os melhores** pets do jogo" (1:37:07).
  2 camadas: o vídeo (webcam em tela cheia) com zoom lento 100 → 112 + **Camera Shake** (Master 30, Speed 140), e por
  cima a **speed line de anime** (Ultra Key). Sons: **Anime Wow** + **MagicMoFlare**.
- **IMPACTO** — o zoom cresce **para cima e para os lados ao mesmo tempo** (Uniform Scale ligado, 100 → 162,5 em
  1,13 s), nunca só na altura. O molde agora usa camada de ajuste. O som de impacto desce num fade longo (~2,3 s).
  Ex.: 1:26:40, 2:09:24 e o fim da cena da webcam cortada (2:27:05 → 2:28:07, com surpresapessoas).
- **ESTICADA** — dura até o **fim da cena** (próximo corte) e **continua esticando até lá**; não para no meio.
  Ex.: 1:16:09.
- **IMPACTO — opacidade** (editor 2, 13/12, 4:41, 6:11, 12:39): a camada de ajuste começa **em 80** (decidido por ele em
  13/12; antes usou 53, 83 e 100 sem se atentar) e o **último keyframe de opacidade é 0**, no fim da camada. Esse é o modelo certo; sem isso o efeito acaba
  seco. Impactos novos que ele pediu: 12:49 ("o tamanho dele") e 13:45 ("gigante").
- **SHAKE com Camera Shake** (corrida, item raro, emoção forte) numa camada de ajuste (editor 2, 13/12, 4:48, 5:17,
  14:03): **não esticar** (nada de Transform só na altura) e **sem borda preta** (a camada inteira em escala ~112%).
  Tremor como o dele: Master 30, Speed 140. Termina no fim da cena.
- **TRANSIÇÃO DE RISER** (molde 3:15:00; ele chama assim) — quando as cenas são muito diferentes: ele **fecha um
  assunto** numa cena e **começa outro** na próxima. Riser terminando no corte + **uma** cor sólida branca (~0,32 s,
  começa ~7 frames, 0,12 s, antes do corte, como em 8:08) com **fade out** (nunca flash seco) + som CâmeraFlash. **Pouca**: é enjoativa.
  Ex.: 5:43 (ele gostou), 8:08 (ele deixou uma cor só, com fade), 4:06 (pedido dele depois: "de uma cena pra outra
  combina"; já tinha o riser, faltavam o flash e o som). Procurar esses pontos: mudou de lugar/cena **e** de assunto.
- **Dinheiro / "ricas"** — som preferido: **Dinheiro Caixa** (caixa registradora), no lugar do Magic Coin. Ex.: 2:01:59.
- **TRISTE com preto e branco** — quando ele se vitimiza para o público com música triste (2:21:58): camada de
  ajuste com Black & White, opacidade **0 → 75%** ao longo da cena (vai ficando cada vez mais triste).
- **Plateia se espantando** (surpresapessoas) — quando ele revela "eu sou um admin" (2:27:40).
- **Efeito de ganhar** (verde + Correto) — quando algo dele melhora muito na tela ("velocidade de 10 para infinito", 4:38:12).
- **Suspense** — missão grandiosa/impossível (3:26:00), plano revelado até o fim (4:03:16: vignette + um som de
  suspense, o riser ele já põe), discussão de como elas vão reagir (5:37:08). Som: um só entre Suspense 2,
  suspenseshorts, Zelda Suspense, Efeitos de Suspense.
- **Transição riser + flash** — quando ele promete que a próxima parte vai ser legal (5:43:55): riser antes e
  FLASH DE CÂMERA no corte.
- **CORRIDA e ITEM MUITO RARO** — terminam **quando a cena muda** (não em todo corte; corte que continua a mesma
  cena não para). Ex.: 4:48:09 e 5:16:33 (ele encurtou os dois). O ITEM também leva **tremor (shake)**.
  O tremor não pode mostrar **borda preta**: aumentar um pouco a imagem (escala ~110%) junto do tremor.
- **Clique do Minecraft** (`minecraft_click`, molde 2:21:30) — quando ele clica num botão, no HUD ou no jogo
  (ex.: 4:47:29, tirou o slow mode).
- **Desgosto** (`Bob Esponja Disgusting`, molde 2:56:12) — comida ruim, item ruim, ganhar/interagir com algo
  ruim, situação de desgosto ("a pior esteira" 1:17:10; "10 de velocidade e 0 de dinheiro" 3:40:44).
- **Dramático** (`Bob Esponja Dramatic`) — susto com algo das outras (2:02:36, ele assustado com os pets delas).
- **Cartoon Slip** — som da webcam entrando de fora para dentro da cena (escorregar), variação dos swooshes (1:48:03).

## Cards de som do Vegas (só sons, sem explicação)
- ⏳ efeito sonoro pra transicionar · ⏳ partida · ⏳ Zelda Suspense + Bob Esponja Dramatic · ⏳ fail ·
  ⏳ amor fofo · ⏳ entrar e sair literalmente · ⏳ momento vergonha alheia · ⏳ efeito sonoro suspense
