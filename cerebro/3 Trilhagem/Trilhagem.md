---
tipo: etapa
etapa: trilhagem
---
Etapa 3. Volta: [[Protocolo]] · [[Estrutura do sistema de edição de vídeos longo no premiere]] · Antes: [[Montagem]]
Ferramenta: **`longo-3-trilhar`**

**Objetivo:** a música acompanha a emoção e a fala continua clara.

Ramos:
- [[Regras principais da trilhagem]]
- [[Músicas por momento]] · [[Preset de músicas]]
- [[Efeitos sonoros]]
- [[Volumes e transições]]

## Skill
**`longo-3-trilhar`** · pasta `Desktop\ClaudeSkills\longo-3-trilhar` (`SKILL.md`, `scripts/apice.py`, `scripts/transcrever.py`).
- **Pergunta primeiro:** a trilha vai ser com músicas da **Epidemic** ou do **YouTube**? (Hoje só a Epidemic tem
  músicas suficientes, mas a pergunta é feita **sempre**.)
- **Entra:** montagem aprovada. Cria uma **cópia** da sequência (`TIME LINE (trilha)`) e põe a música em faixas novas
  (A7/A8, alternando).
- **Faz:**
  1. lê a transcrição no tempo da timeline;
  2. mapa de mood por mini-momento (10–20 s);
  3. escolhe a música **primeiro no [[Preset de músicas]]** (usa o tamanho de lá); se nada combinar, na pasta do
     momento (`Arquivos`), medindo o **ápice** (`apice.py`);
  4. aplica com volume em keyframes.
- **Sai:** tabela tempo → momento → música.
- **Confere com:** `fala_trilha.py` (teste-025/109), `nest_sincronia.py`, picos da mistura (jogo, voz, SFX, música)
  e `densidade.py` (teste-110, trocas de música por minuto como no 12-12 Tevis).
- **Exemplos aprovados:** ovo (tensão/ação) e 12-12 Tevis (drama/comédia, 1 correção só) em [[Músicas por momento]].

## Antes de começar
- Perguntar **Epidemic ou YouTube**. Rodar todos os testes.
- Ler [[Regras principais da trilhagem]], [[Volumes e transições]] e [[Músicas por momento]].
- Abrir o [[Preset de músicas]] (ele atualiza sempre).
- Mostrar o plano (tabela) e **esperar o ok** antes de pôr na timeline.

## Ao terminar
- Parar e entregar a tabela. Trilha aprovada → anotar em [[Músicas por momento]]; o que o cérebro não previu, na
  [[Caixa de aprendizados]]. Ver o protocolo em [[Protocolo]].
