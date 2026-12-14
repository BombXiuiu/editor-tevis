---
tipo: guia
etapa: geral
---
Volta: [[Protocolo]]

# Versões do cérebro
**Versão atual: v3.0** (13/12/2026). Pasta: `Desktop\Cérebro - versões`. Cada versão guarda **tudo que define o
resultado da edição**: este cofre do Obsidian, as skills, os testes, a memória do Claude, o `CLAUDE.md`, o projeto de
presets (molde + arquivos) e os presets salvos do Premiere. Da biblioteca `Arquivos` guarda só a lista (é grande).
Não guarda o que é só do momento do PC: `__pycache__` (o Python refaz) e o layout das janelas do Obsidian
(`workspace.json`).

## Quando salvar (a regra mora só aqui)
- Salvar uma versão nova quando o cérebro **mudar muito** (regra que muda o resultado da edição, etapa nova, mudança
  no fluxo) ou quando o editor pedir. Mudança pequena (texto, link, conserto de script) entra na próxima versão.
- **Número:** mudança grande sobe o primeiro número (v3.0 → v4.0); as outras sobem o segundo (v3.0 → v3.1).
  Versão que o editor 1 mandar de volta chega com o número que ele der.
- A versão nova fica **igual em todo lugar**: título do [[Protocolo]], nome do desenho
  (`Cérebro vX.Y - edição longo.canvas`, renomeado pelo Obsidian CLI, com os apelidos dos links) e a última linha da
  tabela abaixo. O teste-120 confere.

## Como usar
- **Salvar versão:** `salvar-versao.ps1 -Nome "v3.1" -Descricao "..."` (na pasta de versões).
- **Voltar para uma versão:** feche Premiere e Obsidian e rode `restaurar-versao.ps1 -Versao "v3.0 - 2026-12-13" -Confirmar`.
  Antes de trocar, ele salva o estado atual como `antes-de-restaurar-HHMM`.
- **Só olhar uma versão antiga:** no Obsidian, "Abrir pasta como cofre" → a pasta `Editor` da versão.

## Histórico
Em ordem de data. **PC** = onde ela foi salva (as do editor 1 só existem no PC dele). Os nomes antigos ficaram como foram
salvos: em 12 e 13/12 a numeração se embaralhou; desde a v3.0 ela segue a regra acima.

| Versão | Data | PC | O que tem |
|---|---|---|---|
| v1 | 09/12/2026 | editor 1 | 1º vídeo oficial (roube um ovo): decupagem, montagem (5 revisões) e trilhagem aprovadas; 5 situações; 12 testes |
| v2 | 09/12/2026 | editor 1 | cérebro reorganizado; catálogo de presets; trilhagem pergunta Epidemic ou YouTube. **Não salva como versão**: ele não gostou (notas linkadas sem conteúdo) |
| v2.1 | 09/12/2026 | editor 1 | Início + Protocolo do Claude viraram uma nota só (`Protocolo`), com grupo no canvas; skills em negrito; canal renomeado para Tevis |
| v2.2 | 10/12/2026 | editor 1 | Revisão do fluxo: sem regras brigando entre notas e skills (zoom sem HUD, faixas A1 jogo/A2 voz/A3–A6 SFX/trilha no fim, entrada da música, voz na faixa 4 da decupagem); "Onde mora cada coisa" no Protocolo (vale o cérebro); catálogo de sons regerado (245 efeitos); Swoosh 02 do ovo corrigidos; 13 testes. O desenho continuou com o nome antigo (v2.1) para não quebrar links |
| v2.2 recebida | 11/12/2026 | editor 2 | Cópia do cérebro v2.2 do editor 1, instalada pelo pacote |
| v2.3 editor 2 | 12/12/2026 | editor 2 | Revisão da decupagem do 12-12 Tevis: corte rente (-42/-38 dB), erro colado, voz de fundo, voz de personagem; alertas no `bordas_pela_voz.py`; testes 102–105 |
| v2.2 editor2 12-12 final | 13/12/2026 | editor 2 | Fim do 12-12 Tevis (vídeo modelo): regras da trilha, régua de densidade, teste-110, scripts guardados nas skills. O nome diz v2.2 por engano: vem depois da v2.3 |
| v2.2 antes do obsidian | 13/12/2026 | editor 2 | Cópia de segurança antes de ligar o Obsidian (CLI, skills do kepano, propriedades, Bases, Canvas e check-up) |
| v2.3 editor2 obsidian | 13/12/2026 | editor 2 | O cérebro virou o cofre `Editor` do Obsidian; CLI + skills do kepano (cada PC instala); [[CLAUDE]] na raiz; `0 Claude`, `_modelos`; propriedades `tipo`/`etapa` em toda nota; 3 Bases; Canvas situação→edição→som e 12-12 Tevis minuto a minuto; check-up do cérebro; 29 testes. Nenhuma regra mudou de texto |
| v2.4 editor2 subetapas | 13/12/2026 | editor 2 | Montagem em **2 subetapas** (2.1 zooms → parar → 2.2 efeitos → parar) no [[Protocolo]], na [[Montagem]], na regra 7 e no desenho; régua `densidade.py --etapa zooms`; tamanho antigo da webcam tirado da Base da timeline e do desenho; 30 testes |
| v3.0 | 13/12/2026 | editor 2 | Varredura completa do editor 2 (detalhes na [[Caixa de aprendizados]], 13/12). Skill da montagem enxuta (50 → 22 KB; receitas da dupla em `historico.md`), sem marcadores e sem caminho fixo do PC; sons de cada preset lidos do molde (`molde_sons.py`) e tabela "SFX por papel" da trilhagem vinda do molde; catálogo de sons gerado por script (412 sons); exemplos do 12-12 que rodam de qualquer pasta; textos da placa (NVIDIA ou processador); resumo dos testes mostra os avisos; check-up sem aviso falso do molde; régua média de 2 vídeos; versões sem `__pycache__`; desenho renomeado para v3.0 |
