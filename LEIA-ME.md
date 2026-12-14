# Pacote do editor (canal Tevis)

Este pacote é o **Claude editor** do canal: tudo o que faz o Claude editar os vídeos longos de Roblox do jeito do
canal. Com ele, num PC novo, o Claude trabalha igual. A versão está em `VERSAO.md`.

Os **programas não vêm** no pacote (cada PC instala os seus). Vem tudo o que é **o Claude em si**: as instruções, a
memória, as skills, o cérebro, os testes e os scripts.

Cada galho (branch) do GitHub é o Claude de um editor: `editor2` é o do editor 2 e `editor1`, o do editor 1. Num PC
novo, instale o galho do editor que vai usar esse PC. O cérebro passa de um editor para o outro pela Caixa de
aprendizados, não por este instalador.

## O que tem aqui

| Pasta | O que é | Vai para (no PC) |
|---|---|---|
| `claude` | instruções do Claude (`CLAUDE.md`), a memória dele e como ligar o MCP do Premiere | `.claude` na pasta do usuário |
| `skills` | as skills do editor: decupar, montar e trilhar | `Desktop\ClaudeSkills` (+ atalho `.claude\skills`) |
| `testes-regressao` | os testes que conferem se nada quebrou | `.claude\testes-regressao` |
| `cerebro` | o cérebro (cofre "Editor" do Obsidian): as regras de edição | `Desktop\Editor` |
| `versoes` | scripts para salvar e voltar versões do cérebro | `Desktop\Cérebro - versões` |
| `ferramentas` | scripts próprios: abrir o Premiere, consertar o áudio, montar o Whisper da placa AMD | `Tools` |
| `premiere` | molde de presets, preset de músicas (sem as músicas) e presets salvos do Premiere | `Desktop\Arquivos` |
| `projetos-finalizados` | projeto final e fala de cada vídeo aprovado | `Desktop\PROJETOS FINALIZADOS` |
| `biblioteca` | lista do que existe na pasta `Arquivos` (os sons e músicas não vêm) | fica só aqui |

**Nunca vem:** música ou som com licença (Epidemic e afins), as pastas `_NÃO USAR`, `_RISCO` e `MÍDIAS`, as
conversas com o Claude, senhas e e-mails. O `exportar.ps1` confere isso toda vez.

## O que instalar no PC novo (não vem no pacote)

| Programa | Neste PC (13/12/2026) | Onde pegar |
|---|---|---|
| Claude (app para computador, aba Code) | — | claude.ai/download |
| Adobe Premiere Pro, **em inglês** | 2027 | Creative Cloud |
| Obsidian + linha de comando ligada (Configurações > Geral > Avançado) | 1.15.1 | obsidian.md |
| Python | 3.13 | python.org |
| ffmpeg | 9.1 | `winget install Gyan.FFmpeg` |
| auto-editor | 31.11.0, em `Tools\auto-editor` | github.com/WyattBlue/auto-editor |
| faster-whisper (transcrição) | 1.2.1, em `Tools\whisper-gpu` | `python -m venv Tools\whisper-gpu` + `pip install faster-whisper soundfile numpy` |
| Node.js + MCP do Premiere | 1.33.0 | `npm install -g premiere-pro-mcp` e `premiere-pro-mcp --install-cep` |
| Skills do Obsidian (de fora) | — | github.com/kepano/obsidian-skills, em `Desktop\ClaudeSkills` |
| Git (para mandar ao GitHub) | PortableGit 2.56.1, em `Tools\git` | github.com/git-for-windows |
| Whisper na placa AMD (opcional) | ver `ferramentas\whisper-cpp\montar-whisper-amd.ps1` | Vulkan SDK, w64devkit, CMake e whisper.cpp |

A pasta `Desktop\Arquivos` (sons, músicas e efeitos) **não vai para o GitHub**: copie do PC antigo (pen drive,
LocalSend). A lista do que deve ter nela está em `biblioteca\Arquivos - lista.txt`.

## Como instalar num PC novo

1. Instale os programas da tabela acima.
2. Baixe este pacote do GitHub (botão **Code** > **Download ZIP**) e extraia em `Desktop\Pacote GitHub`.
3. Rode primeiro só para ver o que ele faria (não muda nada):
   `powershell -NoProfile -ExecutionPolicy Bypass -File instalar.ps1 -Simular`
4. Se estiver tudo certo, instale: `powershell -NoProfile -ExecutionPolicy Bypass -File instalar.ps1`
   O que já existir no PC é guardado com o nome "(antes da instalação <data>)". Nada é apagado.
5. Abra o Claude na pasta do usuário e mande o texto de `PRIMEIRA VEZ.md`.

> O `instalar.ps1` **ainda não foi testado num PC novo** (combinado em 13/12/2026: testar depois).

## Como atualizar o pacote (no PC que edita)

1. `powershell -NoProfile -ExecutionPolicy Bypass -File enviar.ps1`, num terminal que aparece na tela. Ele monta o
   pacote de novo (`exportar.ps1`, que confere que nada proibido entrou), roda todos os testes e manda para o GitHub
   no galho deste editor (`editor2`, `editor1`). Se algo der errado, ele para e não envia nada.
2. Versão nova do cérebro ganha a marca `editor-X.Y`. O lançamento no site se chama **"Editor X.Y"** (o primeiro foi o
   "Editor 3.0", em 13/12/2026).
