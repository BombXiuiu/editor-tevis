---
tipo: guia
etapa: geral
---
Volta: [[Protocolo]]

> Texto dele: "para fazer a edição do vídeo longo vamos passar por 3 etapas: 1. decupagem, 2. montagem, 3. trilhagem.
> temos uma skill para cada uma dessas etapas, porém você tem apenas a ferramenta e não sabe como pensar"

**Skill = as mãos** (como fazer: scripts, valores, caminhos). **Cérebro = o pensamento** (quando e por quê: regras,
situações, presets, casos aprovados). Uma não substitui a outra: a skill executa, o cérebro decide.

## O sistema em uma tabela
| | 1. [[Decupagem]] | 2. [[Montagem]] | 3. [[Trilhagem]] |
|---|---|---|---|
| Skill | **`longo-1-decupar`** | **`longo-2-montar`** | **`longo-3-trilhar`** |
| Entra | gravação bruta (`Desktop\GRAVAÇÕES`) | sequência decupada aprovada | montagem aprovada |
| Subetapas | — | **2.1 zooms** (base, zooms, webcam) → parar → **2.2 efeitos** (presets, SFX) → parar | — |
| Sai | sequência nova limpa no Premiere | 2.1: `TIME LINE` com base e zooms · 2.2: outra com presets e SFX | `TIME LINE (trilha)` com músicas |
| Pergunta antes | — | — | **Epidemic ou YouTube?** + ler o [[Preset de músicas]] |
| Confere com | teste-007, teste-013 | teste-009 a 012, 024, 110, 114 + ferramentas `_ferramentas` | teste-023, `fala_trilha.py` (teste-025) + picos por faixa |
| Para em | tabela do que saiu | 2.1: tabela de zooms · 2.2: tabela de efeitos (por timecode) | tabela tempo → música |

## Regras que valem para as 3 etapas
- **Antes:** rodar todos os testes; backup do projeto; **sequência nova** (a anterior nunca é mexida).
- **Supervisão por etapa:** no fim de cada etapa o Claude para; ele confere no Premiere antes da próxima. A montagem
  para duas vezes: no fim da 2.1 (zooms) e no fim da 2.2 (efeitos).
- **Biblioteca:** só `Desktop\Arquivos` ([[Biblioteca de Arquivos]]). Faltou algo: avisar, não inventar.
- **Volume:** voz ≈ −20 dB de média. Efeito na altura da voz (raramente um pouco acima). Música abaixo da voz
  (níveis de 11/12 em [[Volumes e transições]]), acima só em pico de emoção.
- **Bug corrigido = teste de regressão.** Situação criada/mudada = teste-009 antes e depois.
- **Versões do cérebro** (quando salvar, número, histórico): [[Versões]].
- **Passo a passo de toda etapa:** [[Protocolo]].

## Ferramentas de conferência (`Desktop\Editor\_ferramentas`)
| Ferramenta | Confere | Teste |
|---|---|---|
| `situacoes.py conferir` / `sugerir <words.tsv>` | biblioteca de situações consistente; sugere situação por fala | teste-009 |
| `audio_nest.py <prproj>` | nenhum áudio de nest na timeline | teste-010 |
| `sfx_silencio.py <prproj>` | nenhum som toca só o silêncio do começo do arquivo | teste-011 |
| `transicao_meio.py <prproj>` | meio da transição da propaganda limpo | teste-012 |
| `nest_sincronia.py <prproj>` | cópia do nest (zoom/preset) mostra o mesmo momento que está embaixo; ≥ 10 s de diferença só avisa ("outro momento") | teste-024 |
| `fala_trilha.py <prproj> [montagem] [trilha]` | a fala (A1/A2) da trilha é a mesma da montagem; vídeo inserido não conta | teste-025 |

Na skill `longo-3-trilhar`: `scripts/preset_musicas.py` lê o [[Preset de músicas]] (seções, check marks, in/out) | teste-023.
Ovo publicado (11/12): os testes 011 e 024 ignoram só os pontos dele listados em
`.claude\testes-regressao\conhecidos\ovo-publicado.txt` (filtro conferido pelo teste-026).
Fora do cérebro: `Tools\cache-premiere\consertar_mp3_vbr.py` (onda listrada) nunca entra em pastas " - versões" | teste-022.

## Projetos de referência
- **Vídeo modelo (editor 2, 13/12):** `Desktop\EDITAR\12-12 Tevis\12-12 Tevis.prproj` — `TIME LINE (zooms 5)` (fim da
  subetapa 2.1) e `TIME LINE (final 13-12)` (as 3 etapas aprovadas). Cópia em `Desktop\PROJETOS FINALIZADOS`.
- 1º vídeo oficial: `Desktop\EDITAR\roube um ovo bosses sumiram\roube um ovo bosses sumiram.prproj` —
  sequências `TIME LINE (teste presets)` (montagem aprovada) e `TIME LINE (trilha)` (trilhagem aprovada, 09/12).
- Molde de presets: `Desktop\Arquivos\PRESETS DE EFEITOS\PRESETS.prproj`, sequência `_MOLDE (duplique este)`.
