---
name: longo-1-decupar
description: Decupagem de gravações brutas direto no Premiere, sem Recut — corta silêncio com o auto-editor num padrão já testado, transcreve a voz com o faster-whisper (na placa NVIDIA se houver; sem ela, no processador) e remove recomeços de frase, regravações, erros na fala e falas alongadas, mantendo a melhor versão de cada fala; exporta XML e importa como sequência nova no Premiere pelo MCP premiere-pro. Use quando o usuário pedir para decupar, cortar silêncio, tirar pausas/repetições, "limpar" ou fazer o primeiro corte de uma intro, parte (pt1, pt2…) ou gravação bruta.
---

# Decupagem (silêncio + repetições)

Criada pelo canal Tevis (@sirviniplays) e compartilhada. As regras abaixo são o gosto de corte dele;
se o usuário quiser outro ritmo, ajuste os números da regra 1 e grave a mudança aqui.

## Ferramentas (instaladas pelo `instalar.ps1` do pacote)
- auto-editor: `%USERPROFILE%\Tools\auto-editor\auto-editor.exe`. O whisper embutido dele roda só na CPU e é lento demais — **não usar**.
- Transcrição: `%USERPROFILE%\Tools\whisper-gpu\Scripts\python.exe` + `transcrever.py` (nesta pasta). Modelo `large-v3-turbo` (baixa sozinho na 1ª vez, ~1,6 GB). Com `--device auto` (padrão) usa a **placa NVIDIA** se houver: numa RTX 5070, 42 min de áudio transcrevem em ~97 s. **Sem NVIDIA** (placa AMD, por exemplo) roda no **processador** em int8, com o mesmo resultado, só que mais lento: num Core i5-12400F (PC do editor 2, 13/12/2026), 2 min de áudio em ~36 s, ou seja, **~18 min por hora de gravação** (mais ~15 s para carregar o modelo). **Avise o tempo antes** de transcrever um vídeo longo.
- ffmpeg no PATH.
- Scripts nesta pasta: `frases.py`, `janelas.py`, `rms.py` (análise) e `bordas_pela_voz.py` (2º passe do corte). Rodar com o python do venv acima, `-I`, e `$env:PYTHONIOENCODING="utf-8"`.
- Premiere pelo MCP `premiere-pro` (`import_fcp_xml` com `into_open_project`, `rename_project_item`, `set_active_sequence`, `save_project`). Sem o MCP: entregar o XML e o usuário importa em File > Import.
- Arquivos de trabalho (áudio extraído, .srt, listas) vão no scratchpad da sessão, não na pasta do vídeo. Na pasta do vídeo só o XML final.
- Se um caminho acima não existir neste PC, perguntar ao usuário onde instalou e corrigir esta seção.
- **Neste PC:** a voz do usuário fica na **A4** da gravação do OBS (`-map 0:a:3`, `stream=3` no auto-editor); A1–A3 vieram
  mudas no 1º teste. Confirmar com `volumedetect` se a gravação for de outro tipo.

## Regras de corte (não inventar outras)
1. **Corte de silêncio padrão:** limiar **-27,2 dB**, folga **0 s antes e 0 s depois** (`--margin 0s,0s`), `--smooth 0.2s,0.2s`.
   Esse corte seco é só o **1º passe**. Depois vem sempre o **2º passe, "bordas pela voz"** (`bordas_pela_voz.py`, nesta
   pasta), que acerta cada trecho pela voz real (regra do usuário deste PC, revisão do 1º vídeo oficial, 2026-12-08):
   - **fim:** estende até a voz cair abaixo de **-42 dB**, no máximo 0,3 s, em passos de 10 ms. O corte seco comia o fim
     das palavras ("secretas" virava "secret-", teste-007). Com -45 sobravam 1–3 quadros de cauda: o editor 2 pediu
     corte **rente** ("a fala terminou e está clara, corta"; 12-12 Tevis, 2026-12-12, teste-102). -42 é o meio-termo
     aprovado entre os dois;
   - **começo:** volta até a voz sumir (**-38 dB**), no máximo 0,3 s ("Entrei" perdia o "En"). Respiro e ruído de fundo
     antes da fala (chão de -40 a -45 dB) ficam fora (editor 2, 4:54 e 7:01, teste-103);
   - **alertas** no stderr: `VOZ DE FUNDO?` (trecho com pico 15 dB abaixo da voz normal, teste-104) e
     `SOBRA DA 1a TENTATIVA?` (depois de um corte manual ainda tem voz, pausa e recomeço, teste-105). O script não corta
     sozinho: **ler cada alerta**, conferir com `janelas.py`/`rms.py` e decidir (ver "Gosto do canal — editor 2");
   - se a palavra já acabou, **não sobra silêncio**. Folga fixa (`--margin 0.05s,0.2s`) foi testada e **reprovada**: deixou
     35 s de silêncio num vídeo de 13 min;
   - pausa menor que 0,15 s entre trechos não é cortada (sem micro-corte no meio da frase);
   - as bordas nunca entram nos `--cut-out` manuais (recomeços, bastidor).
   Ele gosta de **ritmo acelerado**: na dúvida entre deixar ou tirar silêncio, respiro ou som solto antes da frase, **tire**.
   Mas **nunca coma palavra**.
   - No auto-editor a margem é aplicada **antes** do mínimo de corte: duração mínima real = smooth + folga esq. + folga dir.
   - O limiar depende do microfone: se o ruído de fundo for alto e quase nada for cortado, medir o volume da voz/silêncio e propor outro limiar ao usuário.
   - **Palavra baixa na borda** (fala mais fraca que o limiar, sobretudo no começo de frase: "Temos", "Já", "aqui")
     ainda pode ser comida. Ao montar a lista de cortes, olhar nas frases do Whisper as palavras que caem em pausa
     cortada e devolver as que têm voz de verdade (`janelas.py`, acima de ~-35 dB). Tentativa de fazer isso automático
     pela legenda devolveu ruído demais (+30 s): não usar.
2. **Repetição:** quando a mesma fala é dita mais de uma vez seguida como **tentativa / regravação / recomeço**, manter só a **melhor versão** (completa, sem tropeço; se só a última continua a frase, fica a última).
3. **Ênfase fica:** repetição de empolgação ou ênfase ("vou conseguir, vou conseguir", "meu Deus do céu" 2x) **não sai**.
4. **Erro na fala:** começo de frase em que a voz falha e a pessoa para na hora → cortar o pedaço falhado.
5. **Fala alongada:** palavra esticada além do necessário ("eeee o meu desafio") → cortar **colado na voz** (sem folga) e tirar o alongamento.
6. "E" normal de começo de frase **fica** (ex.: "e rapaz sinceramente…").
7. Palavra de marcação no início do bruto ("introdução") sai.
7b. **Bastidor sai** (regra do usuário deste PC, 2026-12-06): fala de backstage, que não é para o vídeo, sai inteira.
   Ex.: "Cibini, dois minutos... um minuto" no fim do bruto (falando com outra pessoa sobre o tempo). Pistas: fala
   dirigida a alguém fora do vídeo, combinação de tempo/gravação, contagem, timbre mais baixo ou diferente. Corte com
   `--cut-out` e cite no relatório o que saiu como bastidor.
7c. **Vícios e muletas saem conforme o contexto** (resposta do usuário na revisão do "cucuzin", vídeo de teste,
   2026-12-07; é direção, ainda vai ser lapidada): "mas vamos lá", "bom", "então", "pessoal", "galera" e palavras
   repetitivas saem quando são só muleta ou transição que não traz nada. **Ficam quando fazem parte da cena.** Exemplo:
   depois de um drama de medo do lobo, "mas vamos lá... matar o lobo!!!" fica, porque é a virada da cena.
   No cucuzin ele tirou "Mas vamos lá," antes do 1º segredo, um tropeço no "Porque" e a pausa antes de "Na verdade".
8. Não gerar várias versões de teste no projeto; uma sequência decupada por bruto. Passos rápidos e poucas mensagens.

## Gosto do canal (revisão do usuário no 1º vídeo oficial, "roube um ovo bosses sumiram", 2026-12-08)
Ele decupou metade do vídeo e lapidou a outra metade. É conteúdo **infantil**: a fala constrói a história. O que ele decidiu:
- **Narração do óbvio fica.** "Vamos abrir o baú", "vamos entrar": ele narra assim de propósito, para a criança acompanhar.
  Não cortar como muleta.
- **Fala de personagem lida em voz alta fica**, inteira, mesmo repetida ou dramatizada ("Aproxime-se do gorila no altar
  central", "Você quebrou, você quebrou o ritual"). A decupagem só escuta o microfone. Texto de NPC que ele **não** leu é
  silêncio, e o corte seco tira. Conferir se a fala que ele leu ficou com começo e fim.
- **Eco do NPC:** sai a repetição pura em pergunta ("Que? Aconteceu uma tragédia? Que tragédia?"). **Fica** quando
  explica para a criança ("Que? Ele absorveu a força de cada boss do Robin Wolf e ficou mais forte").
- **Repetição com emoção fica**, porque é reação e não recomeço ("O arcanjo demônio, ai meu Deus… o arcanjo demônio").
- **Recomeço/reformulação:** fica a versão final ("Ah não, a minha favorita" sai, "Uma das minhas favoritas" fica).
  Inclui recomeço que o Whisper junta numa frase só: pedaço curto, pausa longa e a frase inteira ("ela está… Mas ela
  está em uma poça de sangue": "ela está" sai).
- **Trecho regravado inteiro** (ele refez uma parte do jogo): além da tomada abandonada, saem as frases de ponte dela
  ("Será que aqui tem mais um fragmento? Teleportar para a área secreta" e "Andando mais um pouco… encontrei esse
  portal" saíram com a 1ª tomada da área secreta). Entre duas descrições iguais do lugar, fica uma.
- **Ideia repetida sai:** "Eu não acredito que isso vai ser possível" sai, porque logo vem "Eu não acredito que isso é
  verdade". Objetivo já dito sai ("Temos que completar aquele pedestal"), e especulação longa antes do evento também
  ("E ver o que vai acontecer, será que o portal realmente vai…").
- **Saem:** reação curta solta antes da reação completa ("Que?" antes de "Que isso? Uma galinha!"), "Tá." solto,
  interjeição em série na luta ("Vem a cara, toma, ai, toma"), barulho sem palavra e palavra solta no fim.
- **Tombo/queda fica inteiro, sem fala**, mais a reação dele olhando para a câmera ("cara de bobo"); corta logo depois
  da reação. Dois tombos seguidos = humor para criança, os dois ficam (a montagem dá um efeito diferente para cada).
  **Morte em luta** (repetitiva) ele tirou; ainda está em aberto se vira regra.
- Ele confere cada etapa: decupagem entregue = **parar** e esperar ele conferir antes da montagem.

## Gosto do canal — editor 2 (revisão do "12-12 Tevis", 2026-12-12)
O editor 2 corrigiu a decupagem inteira em duas revisões. O 12-12 Tevis virou o **vídeo modelo** das 3 etapas
(13/12): a decupagem final é a sequência `12-12 TEVIS DECUPADO (6ª versão - FINAL)`. Scripts usados nela:
`scripts/exemplos-12-12/` (ler o `LEIA-ME.txt`). O que ele decidiu:
- **Corte rente** no fim e no começo de cada trecho (regra 1: -42 dB no fim, -38 dB no começo).
- **Erro colado sai, mesmo sem respiro.** O Whisper "corrige" a fala e esconde o erro, então conferir pelo volume:
  "umas" → "uma aqui", "as duas mandarão" → "as duas mandaram", "em" → "e em 1 segundo", "eu não acre…" → "eu não
  acredito", "Bem." → "Bem que sabia", o 1º "dá nada não miga". Fica a versão certa; a errada sai.
- **No recomeço, o corte vai até onde a voz da tentativa certa começa** (pelo volume), não até o tempo do Whisper, que
  erra 0,2–0,5 s e deixava sobra da 1ª tentativa ("…ali", "…maior"). O alerta `SOBRA DA 1a TENTATIVA?` aponta o ponto.
- **Voz de fundo sai** (alguém falando baixo no ambiente: "Tá aqui. Tá aqui." 7:34; 12:51). Pista: alerta
  `VOZ DE FUNDO?`, pico bem abaixo da voz dele. O alerta também pega "coçar a garganta" e erro curto: conferir e tirar.
- **Voz baixa de personagem fica:** ele faz o nerd tímido com voz baixa e acuada ("Uma conta? Como assim uma conta?").
  Pico só ~10 dB abaixo, não dispara o alerta. Na dúvida entre voz de fundo e personagem, ouvir o contexto e perguntar.
- **Barulho sem palavra sai** (coçar a garganta, 2:04).
- **Não perder a última sílaba curta:** "maca-co" perdeu o "co" (o corte de silêncio some com sílaba curta depois de
  consoante muda). Conferir voz forte logo depois do fim de cada trecho.
- Ele marca as correções com o minuto da sequência e explica. Dúvida: perguntar com o minuto.

## Passo a passo
1. **Achar o bruto e a faixa de voz.** Se o usuário fala de uma sequência ("PT1"), ler com `get_premiere_state` / `get_sequence_structure` qual arquivo ela usa. Perguntar (ou medir com `volumedetect` em poucos minutos) qual faixa de áudio tem a voz; transcrever **só essa faixa**. Nos exemplos abaixo é a **faixa 4** (`0:a:3`, `stream=3`), a voz das gravações deste PC; troque se a medida der outra.
2. **Extrair o áudio da voz uma vez** (o mp4 pode ter dezenas de GB; `-c copy` leva segundos):
   `ffmpeg -v error -y -i "<bruto>" -map 0:a:3 -c copy "<scratch>\a1.m4a"`
3. **Transcrever, uma legenda por palavra** (placa NVIDIA ou processador; rodar em segundo plano em vídeos longos):
   `& "$env:USERPROFILE\Tools\whisper-gpu\Scripts\python.exe" "<pasta desta skill>\transcrever.py" "<scratch>\a1.m4a" --por-palavra` → gera `a1.srt`.
4. **Ler em frases:** `frases.py a1.srt 0.6 > frases.txt` (agrupa por pausa > 0,6 s e marca `<<REPETE` quando frases seguidas começam igual). Ler o arquivo inteiro e listar candidatos: recomeços ("Ou ele vai / Ou ele vai simplesmente…"), regravações da mesma frase, erros e alongamentos. Repetições sem pausa no meio de uma frase também contam (procurar no texto, o marcador não pega todas).
5. **Separar invenção do Whisper:** no silêncio o Whisper inventa frases repetidas ("tchau tchau", "obrigado", a mesma frase 3x). `janelas.py a1.srt a1.m4a ini-fim …` mostra cada palavra com tempo e dB: **abaixo de ~-50 dB é invenção** — o corte de silêncio já remove, não precisa `--cut-out`.
6. **Achar a emenda limpa:** os tempos do Whisper podem estar ~0,2 s adiantados. `rms.py a1.m4a ini-fim …` dá o volume a cada 30 ms; cortar onde cai para **-45 dB ou menos** (respiro). Se entre as duas versões não houver respiro nenhum, preferir manter a versão que tem silêncio dos lados e cortar a outra; se ainda assim não houver ponto limpo, **não cortar** e avisar o usuário (melhor deixar do que comer palavra). **Exceção (editor 2):** recomeço ou erro claro sai mesmo colado; o corte vai até o 1º quadro em que a voz da versão certa sobe (acima de ~-40 dB).
7. **Exportar em 3 passos** (silêncio seco + bordas pela voz + trechos descartados):
   a) **Corte seco** com os `--cut-out` manuais (recomeços etc.), em XML de trabalho no scratchpad:
   ```
   & "$env:USERPROFILE\Tools\auto-editor\auto-editor.exe" "<bruto>" --edit audio:threshold=-27.2dB,stream=3 --margin 0s,0s --smooth 0.2s,0.2s --cut-out 0,9.93sec 16.80sec,23.80sec --export premiere --output "<scratch>\seco.xml" --progress none
   ```
   Guardar os mesmos `--cut-out` manuais num arquivo (`<scratch>\cuts.txt`, separados por espaço).
   b) **Bordas pela voz** (python do venv, `-I`; duração do bruto em segundos):
   ```
   & "$env:USERPROFILE\Tools\whisper-gpu\Scripts\python.exe" -I "<pasta desta skill>\bordas_pela_voz.py" "<scratch>\seco.xml" "<scratch>\a1.m4a" <duração> --cortes "<scratch>\cuts.txt" > "<scratch>\cutout.txt"
   ```
   c) **XML final** sem detecção de silêncio, só com a lista do passo b:
   ```
   & "$env:USERPROFILE\Tools\auto-editor\auto-editor.exe" "<bruto>" --edit none --cut-out (Get-Content "<scratch>\cutout.txt").Split(' ') --export premiere --output "<pasta do vídeo>\<nome>_decupado.xml" --progress none
   ```
   `stream=3` = faixa de voz (contando do 0: 3 = 4ª faixa). Rodar antes com `--preview` para ver duração final e número de cortes. Para fala alongada (corte colado), dar `--cut-out` exatamente do começo do alongamento até o começo da palavra seguinte.
   Referência: no 1º vídeo oficial o seco deu 12:38 e as bordas pela voz, ~13:10, com o fim das palavras inteiro.
8. **Importar no Premiere:** `import_fcp_xml` (mode `into_open_project`) → a sequência chega como "Auto-Editor Media Group" → `rename_project_item` para `<NOME> DECUPADO` → `set_active_sequence` → `save_project`. Não mexer na sequência original do bruto. Se não houver projeto aberto, `import_fcp_xml` em `new_project` pode falhar e abrir um "Untitled.prproj" vazio; nesse caso `inspect_operation_recovery` / `acknowledge_operation_recovery` e importar `into_open_project`.
9. **Relatar** em tabela: posição de cada corte **na sequência nova** (mapear tempo do bruto → timeline pelos `clipitem` do XML), o que saiu, o que ficou de propósito (ênfase, emendas sem respiro) e os pontos para o usuário conferir. Dizer que não ouviu as emendas.

## Referência de resultado
- Intro de 36,3 s → 12,7 s (com ajustes finos manuais).
- Parte de 42:25 → 24:17, 263 trechos, 6 recomeços removidos.
