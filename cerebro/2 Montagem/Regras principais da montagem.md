---
tipo: regras
etapa: montagem
---
Volta: [[Montagem]]

1. Cortar pausas e falas sobrando antes de pôr efeitos.
2. Nada tapa a tela quando ela está explicando algo.
3. Efeito forte só em momento que merece.

## Minhas regras novas
4. A montagem é em cima da decupagem aprovada; não corta fala de novo (narração do óbvio e fala de NPC ficam).
5. Parar no fim da montagem: ele confere no Premiere antes da trilhagem.
6. **Vídeo modelo: "12-12 Tevis"** (editor 2, 13/12; as 3 etapas aprovadas). Todo momento tem alguma coisa: um zoom,
   um preset, um efeito sonoro, uma troca de música. **Adaptar, não copiar.** O que não pode: o meio do vídeo com
   poucos efeitos sonoros ou poucas variações de preset. Régua do 12-12 (a partir de 1:11), **por minuto**: ~7,8
   peças de zoom/webcam, ~4,1 presets, ~5,9 efeitos sonoros, ~3,5 trocas de música. Um minuto calmo sozinho pode
   (drama do namorado, 7:00); dois seguidos fracos, não. Conferir antes de entregar:
   `_ferramentas\densidade.py <projeto> "<sequência>" --ini <fim do gancho> --comparar _ferramentas\regua_12-12_Tevis.json`
   (`--etapa zooms` no fim da 2.1, `--etapa montagem` no fim da 2.2). Testes 110 e 114.
   **Quando o 2º vídeo for aprovado** (editor 2, 13/12/2026): salvar a régua dele (`densidade.py ... --salvar
   _ferramentas\regua_<vídeo>.json`) e daí em diante a régua é a **média dos vídeos aprovados**:
   `--comparar _ferramentas\regua_12-12_Tevis.json,_ferramentas\regua_<vídeo>.json` (teste-121). Um vídeo só não
   decide sozinho o ritmo do canal.
7. **Montagem em 2 subetapas** (editor 2, 13/12/2026, depois do 12-12 Tevis): **2.1 zooms** (base + zooms + webcam,
   sem preset e sem som) → **parar**, ele confere no Premiere → **2.2 efeitos** (presets + efeitos sonoros, numa
   sequência nova feita a partir da 2.1 aprovada) → **parar**, ele confere antes da trilhagem. Por quê, nas palavras
   dele: "fica blocos para você resolver". Foi assim que o 12-12 Tevis deu certo (`TIME LINE (zooms 5)` primeiro, os
   presets depois). Como fazer: [[Montagem#Ordem da montagem em 2 subetapas]].
