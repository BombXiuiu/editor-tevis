---
tipo: regras
etapa: trilhagem
---
Volta: [[Trilhagem]]

## Volume (regra dele, 09/12; corrigida no ovo, 11/12)
| O quê | Onde fica | Quando muda |
|---|---|---|
| Voz | ≈ −20 dB de média (pico ≈ −6) | referência de tudo |
| Efeito sonoro | **na altura da voz** | raramente um pouco acima, só quando o momento precisa |
| Música Epidemic (corpo) | **~22 dB abaixo da voz** (de 19 a 24) | ver entrada e picos abaixo |
| Música do preset / de jogo | **~12 dB abaixo da voz** (mais presente, de propósito) | |

- **11/12:** "no geral as músicas estão muito altas". Ele baixou o corpo das músicas Epidemic em ~10 dB.
  Medido no ovo: a minha trilha ficava ~12 dB abaixo da voz; a dele ficou ~22 dB abaixo.
- Músicas que não são da Epidemic (Mountain King, Death By Glamour, Fallen Down) ficaram ~12 dB abaixo, **de
  propósito** (11/12).
- **Entrada "cheguei" (11/12, ele gosta):** a música nova entra mais alta que o corpo (no ovo, ~10 dB acima) por
  ~0,7 s e desce ao corpo em ~1,5 s. Dá impacto.
- **Pico de emoção:** a música sobe acima da voz por 1–2 s e volta. Picos no ovo: Yeti livre (3:15), portal abriu
  (9:18), "Derrotei" (11:51), "Desmoronou" (12:33).
- Risadas Background: ele subiu para a altura da voz (≈ 0 dB de Level, 11/12).

Como o Claude faz: mede a média do trecho (`ffmpeg volumedetect`). Epidemic: **Level = −37 − média** (antes era −27).
Preset/jogo: Level = −27 − média. Entrada: corpo + 10 dB por 0,7 s, descendo até o corpo em 1,5 s.

## Entradas e saídas
- 1ª música do vídeo: sobe de −40 até o nível em 0,5 s.
- Troca entre duas músicas: ~0,5 s de sobreposição, a que sai desce para −40.
- **Saídas e cortes de música: ele usa transição de áudio** (crossfade), não só keyframe. No ovo: ~1 s quando um SFX
  cobre a saída, ~0,3 s no corte para o SFX triste, ~1,6 s no fim de uma música longa.
- Onde a montagem já tem Dj 2, Bamboo Hit ou transição: **sem riser** extra.
- Última música: desce nos 2 s finais.
- Técnicas de música + SFX (camuflagem, SFX que cresce, cortar para SFX de outro mood): [[Regras principais da trilhagem]].

## Estouro
- Conferir com export WAV **com e sem** a trilha e medir os picos por faixa (jogo A1, voz A2, efeitos, música).
- No ovo, quase todo pico perto de 0 dB veio da **voz já estourada na gravação** (não da trilha). Avisar, não
  mexer sem ordem. Para as próximas gravações: baixar o ganho do microfone.

## Minhas regras novas
- **Controlar a voz trecho por trecho** (editor 2, 12/12, 12-12 Tevis): "tem hora que a voz vai estar mais baixa, você
  vai ter que aumentar; tem hora que vai estar muito alta, e você vai ter que diminuir". Cada trecho da voz ganha o
  próprio Level, para todos ficarem na mesma altura. Referência medida no ovo final: voz **−20,5 dB de média**
  (média por trecho ≈ −21,9). Nenhum pico da voz passa de −1 dB.
- **Efeitos sonoros um por um** (editor 2, 12/12): cada som na altura em que o mesmo som ficou no ovo
  (`_ferramentas\sfx_alvos_ovo.txt`). Som que não estava no ovo vai para a mediana dos sons do ovo (janela de 0,4 s
  mais alta ≈ −17,9 dB). Transição chroma key e Risadas Background ficam como estão (preset / regra acima).
- **Som que passa do corte para a cena seguinte** (editor 2, 13/12, 12-12 Tevis 1:17:10 e 1:37:07): desce num
  **fade a partir do corte** e fica mais baixo; a cena nova não pode começar com o som da anterior alto. O som de
  impacto ganha um fade longo (~2,3 s) e fica um pouco mais baixo (1:26:40).
- **Pico da mistura** (editor 2, 13/12): som novo que, somado à voz, passa de 0 dB desce até caber (ex.: Soco 1
  ficou em −8 dB, Impacto em −2 dB). Conferir com a mistura simulada antes de entregar.
- **Músicas e áudio do jogo:** seguem a tabela de cima (corpo Epidemic ~22 dB abaixo da voz). Na gravação de 12/12 o
  jogo veio mudo (só a faixa da voz tem som).

Como o Claude faz: `python -I _ferramentas\nivelar_voz.py <csv dos clipes> <voz.wav> -21.9 <saída>` (ganho por
trecho, de −12 a +9 dB, limitado pelo pico) e `nivelar_sfx.py <csv> sfx_alvos_ovo.txt <saída>`; aplica numa
sequência nova e confere com a mistura simulada (voz + sons) antes de entregar.
