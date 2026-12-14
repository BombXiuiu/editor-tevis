---
name: github-o-que-enviar
description: "Envio do sistema para o GitHub (nuvem): o que vai sempre (projetos finalizados e presets-molde mais novos) e o que nunca vai"
metadata:
  node_type: memory
  type: project
  originSessionId: 1757471b-69cf-4058-bbcf-4a3d3a556ecb
  modified: 2026-12-14T00:34:31.688Z
---

O editor 2 quer o sistema todo guardado num repositório **privado** do GitHub (pedido em 13/12/2026; ele fez login no
GitHub nesse dia). Ele quer que o pacote leve **o Claude inteiro** ("sua essência"), para baixar num PC novo e o Claude
rodar igual; os programas não vão (cada PC instala).
**Montado em 13/12:** pasta `Desktop\Pacote GitHub`. O `exportar.ps1` de lá copia tudo e confere o proibido (teste-123).
O `instalar.ps1` ainda **não foi testado num PC novo**: ele pediu para testar depois. Git portátil em `Tools\git`
(`Tools\git\cmd\git.exe`, não instala nada no Windows).
**1º envio em 13/12/2026, com o ok dele:** repositório privado `editor-tevis` na conta GitHub dele, galho `editor2`,
autor "Editor 2 (Tevis)" com e-mail falso de propósito (nunca o dele). Ele pediu que o lançamento se chame
**"Editor 3.0"** (marca `editor-3.0`); próximas versões: "Editor X.Y" / `editor-X.Y`.
**Próximos envios:** `enviar.ps1` do pacote (monta, roda os testes, grava e envia), sempre pelo Terminal do app
(`run_in_terminal`): rodando escondido, a janela de login do GitHub não aparece e o envio trava. O login ficou guardado
no Windows. O lançamento no site eu crio pelo navegador do app (ele está conectado lá).

Vai em **todo** envio:
- cérebro (`Desktop\Editor`), skills `longo-*`, testes, memória e `.claude\CLAUDE.md` (na pasta `claude\` do pacote,
  com `%USERPROFILE%` no lugar do caminho deste PC);
- **projetos finalizados:** `Desktop\PROJETOS FINALIZADOS\<vídeo>\` (`.prproj` final + `fala.tsv`), um por vídeo.
  A fala vai junto (ele perguntou se pesava: `fala.tsv` do 12-12 tem 56 KB; a pasta toda, 8 MB em 13/12);
- **presets-molde, sempre a versão mais nova:** `Arquivos\PRESETS DE EFEITOS\PRESETS.prproj` com `ARQUIVOS DOS PRESETS`
  (57 MB em 13/12, nenhum arquivo acima de 50 MB; confirmar com ele a licença desses sons e vídeos antes do 1º envio),
  os `.prfpset` do Premiere (os mesmos que o `salvar-versao.ps1` acha) e `PRESET DE MÚSICA\Preset Músicas.prproj`.

Nunca vai: música ou som licenciado (Epidemic; `PRESET DE MÚSICA\MÍDIAS` tem 667 MB com músicas de jogo e anime),
`_NÃO USAR`, `_RISCO`, gravações brutas, skills do kepano, `__pycache__`, `Cérebro - versões`, Auto-Save e Audio Previews.

**Why:** ele pediu "salvar o projeto dos vídeos feitos, tanto dos resultados finais quanto dos presets-molde, o que
você vai usar, e salvar sempre os novos presets".
**How to apply:** o script de envio copia essa lista inteira a cada envio (assim o preset mais novo sempre vai), roda os
testes antes de enviar e não usa o e-mail dele no commit sem perguntar. **Uma branch por editor** (`editor2` neste PC,
`editor1` no outro; decidido por ele em 13/12/2026): cada PC envia só na sua; juntar é decisão dos dois.
