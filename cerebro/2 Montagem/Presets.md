---
tipo: regras
etapa: montagem
---
# Presets (projeto universal)
**Um arquivo só** do Premiere: `Desktop\Arquivos\PRESETS DE EFEITOS\PRESETS.prproj`, usado em **todo** vídeo.
Dentro dele: os presets de vídeo e os overlays. Ao lado dele, **uma pasta** com **tudo** que os presets usam
(efeitos sonoros, imagens, overlays, green screens): `PRESETS DE EFEITOS\ARQUIVOS DOS PRESETS`.
- O projeto é **autossuficiente**: abre em qualquer PC e nada fica offline.
- Som usado num preset é **copiado** para essa pasta (o original continua em `Arquivos`, que segue sendo a
  biblioteca da montagem e da trilhagem). Trocou o som do preset? Troca a cópia da pasta do preset.
## Como ele é organizado
- Uma **pasta (bin) por categoria**, com os mesmos nomes de `Arquivos`: COMÉDIA, EMOÇÃO, ESTRUTURA DO VÍDEO, FALA, JOGO, COMPETIÇÃO.
- Dentro, **uma sequência por preset**, com nome curto: `COMÉDIA - Tombo zoom bobo`.
- A mesma emoção pode ter **vários presets** (dois tombos seguidos = dois presets diferentes).

## Ficha (marcador no início de cada sequência de preset)
Nome do marcador = nome do preset. Comentário do marcador:
`
MOMENTO: COMÉDIA / 01 Momento engraçado
QUANDO USAR: caiu/errou e olha pra câmera com cara de bobo
QUANDO NÃO USAR: morte séria, momento de tensão
FORÇA: 1 (leve) a 3 (forte)
SOM: Cartoon Bonk (COMÉDIA/01)
NÃO REPETIR SEGUIDO: sim
`

## Como o Claude usa
1. Lê as fichas do projeto e mantém a lista em [[Catálogo de presets]].
2. Na montagem, acha o momento pela fala/cena e escolhe o preset pela ficha.
3. Copia a sequência do preset para o projeto do vídeo e encaixa no ponto certo.
4. Momento sem preset: usa só o som e avisa.

← Volta para [[Biblioteca de Arquivos]]
## Visual em cima, som embaixo (regra dele, 09/12)
- Cada preset = o efeito visual nas faixas de vídeo e, **logo abaixo**, o efeito sonoro que combina com ele.
- Muitos presets já trazem o som: ao usar o preset, o som vem junto (não buscar outro SFX por cima).
- SFX isolado (da pasta `Arquivos`) também **complementa** um preset: entra numa faixa abaixo do som do preset, em
  sequência, quando combina com o preset **e** com o momento do vídeo.
  Ex.: preset de dor (vermelho aparece e some + hit do Minecraft) num soco engraçado no amigo → depois do hit, uma
  **risadinha** (COMÉDIA). O preset dá o impacto; o SFX extra dá o tom do momento.
- Momento sem preset: só o SFX isolado.
- Ordem de adaptar a skill de montagem: **1. zooms → 2. presets → 3. efeitos sonoros**.
## Revisão 2 do ovo (09/12)
- **Um efeito sonoro por momento.** Escolhe o que mais combina. Só usa mais de um quando a ficha do preset pede
  (área secreta: Céu + Brilho Mágico; item raro: Anime Wow + MagicMoFlare; clicar aqui: Stone Sliding + Mouse Click;
  esticada P&B: Boo Womp + risadas; impacto: variação + sino). SFX antigo no mesmo momento sai.
- **Vignette** (preset "Vignette.png" do Premiere, salvo por ele): Opacity 0 → **90 no ponto mais alto do som** →
  0 **no próximo corte**. Ease nas chaves. Assim a cena não corta seco, passa fluida para a próxima.
  O Claude não aplica o preset salvo por script: lê os valores do arquivo `.prfpset` e refaz igual, ajustando o pico
  e o fim a cada momento.

## Revisão 4 do ovo (09/12)
- **Flash vermelho de dano/susto/morte (Warning, Minecraft Morrendo, Lego Break) = UMA piscada**: vermelho.png com
  Opacity 0 → 80 (+0,23 s) → 0 (+0,93 s), 0,95 s, começando junto do som. Ele já corrigiu no molde.
  **Duas piscadas vermelhas só para erro / resposta errada.** Ex.: ovo 00:08:20:00.
- **Transição da propaganda (chroma key)**: a cena de antes vai até o **1º corte** da transição; no meio (tela coberta)
  não tem vídeo nem áudio do jogo/voz; a continuação começa no **2º corte** (o resto da timeline é empurrado).
  Nunca deixar áudio do vídeo tocando no meio da transição. Certa: ovo 00:03:26:16.

## Revisão 5 do ovo (09/12) — fim da montagem
- **Flash verde de correto / vitória / dinheiro = UMA piscada**: verde.png, Opacity 0 → 34 (+0,2 s) → 0 (+1,03 s),
  1,03 s, junto do som. Ele corrigiu no molde (card "VERDE: CORRETO / DINHEIRO"). Ex.: ovo 00:11:47:22 (Victory).
  Várias piscadas (verde ou vermelho) ficam só no card **CERTO | ERRADO** (resposta de pergunta/quiz).
- **Card de inscreva-se / like / sininho (final): NÃO USAR por enquanto.** Ele vai arrumar o preset no molde; até lá,
  o vídeo termina sem o card (só o zoom no rosto). Revisão 5 do ovo, 09/12.
