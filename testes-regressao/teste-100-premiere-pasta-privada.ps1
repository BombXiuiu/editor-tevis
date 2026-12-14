# Teste 100 - ligacao com o Premiere usa uma pasta que so o editor controla (2026-12-11, editor 2)
# Problema: no PC do editor 2 o Codex (outro programa de IA) deu permissao de Modificar na pasta Temp
# (grupo CodexSandboxUsers). O MCP premiere-pro recusa a pasta Temp ("BRIDGE_DIRECTORY_UNSAFE") e nenhum
# comando chega ao Premiere.
# Correcao: PREMIERE_TEMP_DIR no MCP premiere-pro (.claude.json) aponta para C:\Users\PICHAU\premiere-mcp-temp,
# e o mesmo caminho fica salvo no painel do Premiere.
# Confere: a pasta usada pelo MCP (PREMIERE_TEMP_DIR, ou a Temp se nao tiver) e todas as pastas acima dela
# nao dao direito de apagar/trocar/escrever para outras contas. Retorna 0 se passou, 1 se falhou. So le.
param([string]$ConfigPath = (Join-Path $env:USERPROFILE '.claude.json'))
$falhas = @()
$dir = $null
try {
    $cfg = Get-Content $ConfigPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $srv = $cfg.mcpServers.'premiere-pro'
    if (-not $srv) { $falhas += "MCP premiere-pro nao esta em $ConfigPath" }
    elseif ($srv.env -and $srv.env.PREMIERE_TEMP_DIR) { $dir = $srv.env.PREMIERE_TEMP_DIR }
    else { $dir = $env:TEMP; $falhas += 'PREMIERE_TEMP_DIR nao configurado no MCP premiere-pro (usa a Temp)' }
} catch { $falhas += "nao consegui ler $ConfigPath : $_" }

if ($dir) {
    if (-not (Test-Path -LiteralPath $dir)) { $falhas += "a pasta nao existe: $dir" }
    else {
        $me = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
        $confiaveis = @('S-1-5-18', 'S-1-5-32-544', 'S-1-3-0', $me,
            'S-1-5-80-956008885-3418522649-1831038044-1853292631-2271478464')  # SISTEMA, Admins, Criador, eu, TrustedInstaller
        $perigosos = [Security.AccessControl.FileSystemRights]'Delete, DeleteSubdirectoriesAndFiles, ChangePermissions, TakeOwnership, WriteData'
        $p = (Resolve-Path -LiteralPath $dir).ProviderPath
        while ($p) {
            foreach ($a in (Get-Acl -LiteralPath $p).Access) {
                if ($a.AccessControlType -ne 'Allow') { continue }
                if ($a.PropagationFlags -band [Security.AccessControl.PropagationFlags]::InheritOnly) { continue }
                try { $sid = $a.IdentityReference.Translate([Security.Principal.SecurityIdentifier]).Value } catch { $sid = "$($a.IdentityReference)" }
                if ($confiaveis -contains $sid) { continue }
                if ([int]($a.FileSystemRights -band $perigosos) -ne 0) {
                    $falhas += "$p : '$($a.IdentityReference)' pode $($a.FileSystemRights)"
                }
            }
            $pai = Split-Path -Parent $p
            if (-not $pai -or $pai -eq $p) { break }
            $p = $pai
        }
    }
}
if ($falhas.Count) { $falhas | ForEach-Object { Write-Output "FALHA: $_" }; exit 1 }
Write-Output "OK: o MCP do Premiere usa uma pasta privada ($dir)"
exit 0
