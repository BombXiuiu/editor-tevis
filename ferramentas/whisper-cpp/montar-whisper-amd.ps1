# Monta (compila) o whisper.cpp para placa AMD (Vulkan) no Windows (editor 2, 13/12/2026).
# Por que: a versao oficial do whisper.cpp para Windows so vem pronta para processador ou placa NVIDIA. Para placa AMD
# (aqui: RX 5700 XT) ele tem que ser montado no PC, com o Vulkan (que o driver da AMD ja traz).
# Precisa, nesta pasta (baixados com o ok do editor 2 em 13/12/2026):
#   - Vulkan SDK instalado em C:\VulkanSDK\<versao>     (LunarG, sdk.lunarg.com; o Windows pede permissao)
#   - ferramentas\w64devkit                              (compilador; github.com/skeeto/w64devkit)
#   - ferramentas\venv-build com cmake e ninja           (python -m venv + pip install cmake ninja)
#   - codigo\whisper.cpp-<versao>                         (codigo oficial: github.com/ggml-org/whisper.cpp)
#   - modelos\ggml-large-v3-turbo-q8_0.bin                (huggingface.co/ggerganov/whisper.cpp) - so para usar
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File montar-whisper-amd.ps1 [-Pasta <pasta>] [-Nucleos N]
# Resultado: bin\whisper-cli.exe e as DLLs que ele precisa. Sai 0 se montou, 1 se faltou algo ou falhou.
param([string]$Pasta = $PSScriptRoot, [int]$Nucleos = [Environment]::ProcessorCount)
$ErrorActionPreference = 'Stop'
$sdk = Get-ChildItem 'C:\VulkanSDK' -Directory -ErrorAction SilentlyContinue | Where-Object { Test-Path (Join-Path $_.FullName 'Bin\glslc.exe') } |
  Sort-Object Name -Descending | Select-Object -First 1
if (-not $sdk) { Write-Output 'FALTA: Vulkan SDK em C:\VulkanSDK'; exit 1 }
$dev = Join-Path $Pasta 'ferramentas\w64devkit\bin'
$venv = Join-Path $Pasta 'ferramentas\venv-build\Scripts'
foreach ($x in @((Join-Path $dev 'g++.exe'), (Join-Path $dev 'objdump.exe'), (Join-Path $venv 'cmake.exe'), (Join-Path $venv 'ninja.exe'))) {
  if (-not (Test-Path -LiteralPath $x)) { Write-Output "FALTA: $x"; exit 1 } }
$src = Get-ChildItem (Join-Path $Pasta 'codigo') -Directory -Filter 'whisper.cpp-*' -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
if (-not $src) { Write-Output 'FALTA: codigo do whisper.cpp em codigo\whisper.cpp-<versao>'; exit 1 }
$build = Join-Path $Pasta 'build'
$env:PATH = "$dev;$venv;$($sdk.FullName)\Bin;$env:PATH"
$env:VULKAN_SDK = $sdk.FullName
$s = $sdk.FullName.Replace('\', '/')
Write-Output "Vulkan SDK $($sdk.Name) | codigo $($src.Name) | $Nucleos nucleos"
$t0 = Get-Date
& cmake -S $src.FullName -B $build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_C_COMPILER=gcc -DCMAKE_CXX_COMPILER=g++ `
  -DGGML_VULKAN=ON -DBUILD_SHARED_LIBS=OFF -DWHISPER_BUILD_TESTS=OFF -DWHISPER_BUILD_SERVER=OFF `
  "-DVulkan_INCLUDE_DIR=$s/Include" "-DVulkan_LIBRARY=$s/Lib/vulkan-1.lib" "-DVulkan_GLSLC_EXECUTABLE=$s/Bin/glslc.exe" `
  "-DCMAKE_EXE_LINKER_FLAGS=-static-libgcc -static-libstdc++"
if ($LASTEXITCODE -ne 0) { Write-Output 'FALHOU: configuracao (cmake)'; exit 1 }
& cmake --build $build --config Release -j $Nucleos
if ($LASTEXITCODE -ne 0) { Write-Output 'FALHOU: compilacao'; exit 1 }
$bin = Join-Path $Pasta 'bin'
New-Item -ItemType Directory -Path $bin -Force | Out-Null
Get-ChildItem (Join-Path $build 'bin') -File | Where-Object { @('.exe', '.dll') -contains $_.Extension } | Copy-Item -Destination $bin -Force
# DLLs do compilador que os programas usam (ex.: OpenMP), procuradas ate nao faltar nenhuma
do {
  $novas = 0
  foreach ($f in @(Get-ChildItem $bin -File | Where-Object { @('.exe', '.dll') -contains $_.Extension })) {
    $deps = & (Join-Path $dev 'objdump.exe') -p $f.FullName | Select-String 'DLL Name: (.+)' | ForEach-Object { $_.Matches[0].Groups[1].Value.Trim() }
    foreach ($d in $deps) { $o = Join-Path $dev $d; if ((Test-Path -LiteralPath $o) -and -not (Test-Path -LiteralPath (Join-Path $bin $d))) { Copy-Item $o $bin; $novas++; Write-Output "copiada: $d" } }
  }
} while ($novas -gt 0)
if (-not (Test-Path -LiteralPath (Join-Path $bin 'whisper-cli.exe'))) { Write-Output 'FALHOU: whisper-cli.exe nao saiu'; exit 1 }
Write-Output ("OK: {0} (montado em {1:N0} s)" -f (Join-Path $bin 'whisper-cli.exe'), ((Get-Date) - $t0).TotalSeconds)
exit 0
