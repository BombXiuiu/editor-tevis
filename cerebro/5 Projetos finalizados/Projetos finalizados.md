---
tipo: índice
etapa: geral
---
# Projetos finalizados
Volta: [[Protocolo]]

Vídeos que o editor 2 (ou o editor 1) **verificou até o fim**. Ideia do editor 2, 13/12/2026.
Cada vídeo tem uma **ficha** (nota aqui) e uma **cópia do projeto** em `Desktop\PROJETOS FINALIZADOS\<vídeo>\`
(só o `.prproj` e a fala `fala.tsv`; os vídeos e sons continuam onde estão).

## Como o Claude usa
1. **Dúvida num vídeo novo: perguntar ao editor primeiro.** Os projetos antigos não substituem a pergunta.
2. Rever projetos antigos só quando o editor pedir (para aprimorar o Claude) ou quando ele mandar conferir "como foi
   feito no vídeo X".
3. Para rever: **procurar uma palavra na ficha** (ex.: "Banido", "Dinheiro", "berro") e ler só aqueles trechos: fala +
   o que a edição pôs, com o tempo. Nunca abrir projeto por projeto no Premiere.
4. Valor exato (keyframe, posição, volume): ler o `.prproj` da pasta por script (`lib_dump`/`diff_dump` da skill de
   montagem), só no trecho da dúvida.

## Ao terminar um vídeo (depois do ok do editor)
1. Copiar o `.prproj` para `Desktop\PROJETOS FINALIZADOS\<vídeo>\<vídeo> (final).prproj` e a fala no tempo da timeline
   final como `fala.tsv`.
2. Gerar a ficha: `python -I _ferramentas\ficha_projeto.py "<cópia do projeto>" "<sequência final>" --fala fala.tsv
   --cabecalho <topo> --saida "5 Projetos finalizados\<vídeo>.md"` (teste-111).
3. Pôr o topo da ficha (molde `_modelos\Topo da ficha de projeto`: aprovado, aprovado_por, modelo) e gerar o Canvas
   minuto a minuto: `python -I _ferramentas\canvas_cerebro.py projeto "5 Projetos finalizados\<vídeo>.md" --regua
   _ferramentas\regua_12-12_Tevis.json` (verde = cheio como o modelo; amarelo = minuto fraco).
4. Pôr uma linha na tabela abaixo. A tabela viva [[Projetos finalizados.base]] se monta sozinha pelo topo das fichas.

## Ideia para depois (editor 2, 13/12/2026)
Quando houver uns **10 vídeos** aqui: montar um **índice de exemplos** (cada momento → os melhores exemplos de cada
vídeo, com o minuto), para achar rápido "como foi feito" sem ler ficha por ficha. Até lá, a busca por palavra nas
fichas (item 3 acima) basta.

## Vídeos
| Vídeo | Aprovado | Tipo | Ficha |
|---|---|---|---|
| 12-12 Tevis | 13/12/2026 (editor 2) | drama/comédia — **vídeo modelo** | [[12-12 Tevis]] · [[12-12 Tevis.canvas\|minuto a minuto]] |
| roube um ovo bosses sumiram | 11/12/2026 (editor 1) | tensão/ação | projeto não está neste PC; pedir ao editor 1 |