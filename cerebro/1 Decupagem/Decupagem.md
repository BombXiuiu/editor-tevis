---
tipo: etapa
etapa: decupagem
---
Etapa 1. Volta: [[Protocolo]] · [[Estrutura do sistema de edição de vídeos longo no premiere]] · Próxima: [[Montagem]]
Ferramenta: **`longo-1-decupar`**

**Objetivo:** tirar tudo que atrasa o vídeo e deixar o ritmo acelerado.

Ramos:
- [[O que cortar]]
- [[O que manter]]
- [[Regras principais da decupagem]]

## Skill
**`longo-1-decupar`** · pasta `Desktop\ClaudeSkills\longo-1-decupar` (`SKILL.md`, `transcrever.py`, `bordas_pela_voz.py`,
`frases.py`, `janelas.py`, `rms.py`).
- **Entra:** gravação bruta do OBS (`Desktop\GRAVAÇÕES`). A voz é a **faixa de áudio 4**.
- **Faz:**
  1. corta silêncio com o auto-editor (−27,2 dB, sem folga);
  2. transcreve a voz na GPU (faster-whisper, palavra por palavra);
  3. 2º passe "bordas pela voz" (não come o fim da palavra);
  4. tira recomeços, regravações, erros de fala e bastidor;
  5. gera XML e importa como **sequência nova**.
- **Sai:** sequência decupada + tabela do que saiu e do que conferir.
- **Testes:** `teste-007-decupar-fim-da-palavra` e `teste-013-decupar-faixa-da-voz` (comandos usam a faixa da voz).
- **Não faz:** efeitos, zoom, música (são as etapas 2 e 3).

## Antes de começar
- Rodar todos os testes. Ler [[Regras principais da decupagem]], [[O que cortar]] e [[O que manter]].

## Ao terminar
- Parar e entregar a tabela. Ele confere no Premiere. O que ele mudou vira regra em [[Regras principais da decupagem]]; o que o
  cérebro não previu, na [[Caixa de aprendizados]]. Ver o protocolo em [[Protocolo]].
