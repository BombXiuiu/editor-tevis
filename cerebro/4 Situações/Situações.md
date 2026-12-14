---
tipo: índice
etapa: geral
---
Volta: [[Estrutura do sistema de edição de vídeos longo no premiere]] · [[Montagem]]

**O que é:** biblioteca de situações que se repetem nos vídeos. Cada situação = contexto → decisão de edição.
Antes de editar um momento, o cérebro reconhece a situação, olha as opções da família (zoom, preset, SFX) e escolhe.

## Como uma situação nasce, muda ou sai
1. Nasce das **revisões dele**: o que ele manteve vira caso aprovado; o que ele mudou vira caso novo (ele não precisa aprovar nada à parte).
2. **Criar, mudar ou descartar uma situação = teste de regressão** (igual bug): rodar `teste-009-situacoes` antes e depois.
3. Os casos se acumulam. Nunca apague um caso aprovado: se ele mudou de ideia, o caso antigo vai para "Casos superados" com o motivo.
4. Situação descartada vai para `_descartadas` com o **motivo** (não some).

## Partes de cada ficha (o teste lê estas partes)
- `estado:` **ativa** (tem caso aprovado) ou **proposta** (ainda sem caso).
- **Contexto** · **Como reconhecer** · **Edição** · **Alternativas**
- **Gatilhos:** frases que disparam a situação (entre aspas, separadas por vírgula).
- **Sons:** nomes dos SFX/presets usados (o teste confere se existem em `Arquivos`).
- **Casos:** tabela `| fala | onde | origem |`. A fala de um caso tem que cair **só** na própria situação.

## Sequência de efeitos (regra dele, 09/12)
- Uma situação pode ter **uma sequência** de edições que juntas formam o momento.
  Ex.: o cara me bate (SFX de soco) e eu bato nele logo em seguida (outro soco): **duas variações diferentes** do soco,
  nunca o mesmo arquivo duas vezes seguidas.

## Situações
- [[Ele percebe algo estranho]]
- [[Ele cita um elemento do jogo]]
- [[Ele cai ou erra e olha pra câmera]]
- [[Secundário morre, principal ri]]
- [[NPC fala com ele (legenda na tela)]]
