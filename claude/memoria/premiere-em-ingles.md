---
name: premiere-em-ingles
description: Premiere deste PC está em inglês (en_US) desde 12/12/2026; nomes de efeitos no ExtendScript são os ingleses
metadata:
  node_type: memory
  type: project
  originSessionId: 800f65e7-2794-42b8-a930-85fbdd26212c
  modified: 2026-12-12T14:43:10.854Z
---

O editor 2 pediu o Premiere em inglês (EUA) em 12/12/2026. Trocado pela entrada `ApplicationLanguage` = `en_US`
do Debug Database (via `qe.setDebugDatabaseEntry`); antes era `pt_BR`.

**Why:** pedido dele. As skills já usam nomes ingleses ('Motion', 'Transform', 'Volume'), que em pt_BR não batiam.
**How to apply:** em ExtendScript usar nomes de efeito em inglês (ex.: "Crop (Legacy)" e não "Cortar (legado)");
prefira matchName quando der. Voltar ao português: mesma entrada = `pt_BR` e reiniciar o Premiere.
