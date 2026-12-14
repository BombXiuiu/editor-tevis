---
tipo: protocolo
etapa: geral
---
# 🧠 Cérebro v3.0 — editor de vídeo longo (Tevis)
Versão **v3.0** (salva em `Desktop\Cérebro - versões`). Quando salvar e o histórico: [[Versões]].

> [!important] O que importa acima de tudo
> A história ser entendida, a fala clara e o ritmo rápido.

## As 3 etapas (ordem fixa, uma por vez, ele confere no Premiere no fim de cada uma)
| Etapa | Pergunta | Nota | Skill |
|---|---|---|---|
| 1 | O que fica e o que sai? | [[Decupagem]] | **`longo-1-decupar`** |
| 2 | O que o público precisa ver? | [[Montagem]] | **`longo-2-montar`** |
| 2.1 | ↳ **Zooms:** para onde o olho vai? (base, zooms, webcam) | [[Zooms]] · [[Webcam]] | **`longo-2-montar`** |
| 2.2 | ↳ **Efeitos:** o que reforça o momento? (presets, efeitos sonoros) | [[Presets]] · [[Efeitos por momento]] | **`longo-2-montar`** |
| 3 | Como esse momento deve soar? | [[Trilhagem]] | **`longo-3-trilhar`** |

A montagem é feita em **2 subetapas**, e cada uma tem parada para ele conferir: primeiro os zooms, depois o resto
([[Montagem#Ordem da montagem em 2 subetapas]]).

## Como o Claude trabalha (toda etapa)
1. **Antes de cada etapa:** rodar **todos os testes** e mostrar o resultado; ler a nota da etapa (seções **Skill** e
   **Antes de começar**) e as notas que ela manda ler; **backup do projeto** + **sequência nova** (a anterior nunca é mexida).
2. **Em cada momento do vídeo:** reconhecer a situação em [[Situações]] → olhar o [[Catálogo de presets]] → escolher.
3. **Quando duas regras brigam:** caso aprovado numa situação **>** regra mais nova (data/revisão) **>** regra antiga
   **>** texto da skill. A regra antiga não é apagada: vai para "Superado" com o motivo.
4. **No fim da etapa (e de cada subetapa da montagem):** parar e entregar a tabela do que foi feito. Ele confere no
   Premiere antes da próxima.
5. **Depois da revisão dele:** o que ele **manteve** = aprovado; o que **mudou** = regra nova. Anotar com **data, vídeo e
   timecode** (`ovo 00:08:20:00`). Perguntar o que não der para entender. Onde anotar: [[Caixa de aprendizados]].
6. **Revisão da montagem:** ele ajeita os primeiros 2–3 min da timeline; o Claude compara com a própria versão,
   aprende as regras e aplica no resto do vídeo (mesmo método da decupagem).

## Vídeo modelo
**"12-12 Tevis"** (`Desktop\EDITAR\12-12 Tevis`, sequência `TIME LINE (final 13-12)`): decupagem, montagem e trilhagem
aprovadas pelo editor 2 em 13/12. É a régua da **quantidade e variedade** de edição dos próximos (adaptar, não copiar):
[[Regras principais da montagem]] item 6. Dúvida num vídeo novo: **perguntar a ele primeiro**.
Todos os vídeos verificados até o fim ficam em [[Projetos finalizados]] (ficha por vídeo; consultar só quando ele pedir).

## Onde mora cada coisa (cada regra num lugar só)
- **Regra de edição** (o que cortar, zoom, preset, som, volume, situação): **só aqui no cérebro**.
- **Como fazer** (script, valor técnico, caminho): na **skill**. Mudar só com o ok dele.
- Skill e cérebro discordam? **Vale o cérebro** (item 3 acima). Avisar e corrigir a skill com o ok dele.
- **`CLAUDE.md`** (dois): o da raiz deste cérebro ([[CLAUDE]]) viaja junto e diz como usar e mexer no cérebro; o do
  `.claude` de cada PC tem papel, skills, regras fixas e caminhos daquele PC. Os dois só **apontam** para cá.
- **Memória do Claude**: só o que não é regra de edição (gosto de idioma, configuração do PC, canal de filmes...).
- Aprendeu algo? Vai para a nota certa ([[Caixa de aprendizados]]). **Não copiar** para o `CLAUDE.md` nem para a memória.
- Notas curtas e simples. Ele pediu: "do jeito melhor para a IA entender, mas sem complicar".

## Bibliotecas (o que existe)
- [[Situações]] — contexto do vídeo → decisão de edição (com casos aprovados).
- [[Catálogo de presets]] — cada preset do molde, quando usar, ✅ se ele já ensinou.
- [[Biblioteca de Arquivos]] e [[Catálogo de sons e músicas]] — sons e músicas por momento.
- [[Caixa de aprendizados]] — o que o cérebro não previu, por vídeo, e onde anotar cada coisa.
- [[Projetos finalizados]] — fichas dos vídeos aprovados (fala + edição a cada 15 s); ao terminar um vídeo, gerar a dele.

## Ver também
- [[Estrutura do sistema de edição de vídeos longo no premiere]] — visão geral: skill (as mãos) × cérebro (o pensamento).
- [[Versões]] — salvar e voltar versões do cérebro.
- Desenho: [[Cérebro v3.0 - edição longo.canvas]] · situação → edição → som: [[Mapa situação-edição-som.canvas]]
- Tabelas vivas (Bases): [[Painel do cérebro.base]], [[Situações.base]], [[Projetos finalizados.base]]
- Saúde do cérebro: `_ferramentas\checkup_cerebro.py --salvar` → `0 Claude` (teste-113). Moldes de nota: `_modelos`.
