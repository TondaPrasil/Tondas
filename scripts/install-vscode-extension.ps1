# Nainstaluje rozšíření Tondas do VS Code a Cursor (lokálně, bez marketplace).
$ErrorActionPreference = "Stop"

$source = Join-Path $PSScriptRoot "..\vscode-tondas"
$source = (Resolve-Path $source).Path
$targetName = "tondas.tondas-language-0.1.0"

$targets = @(
    (Join-Path $env:USERPROFILE ".vscode\extensions\$targetName"),
    (Join-Path $env:USERPROFILE ".cursor\extensions\$targetName")
)

foreach ($target in $targets) {
    $parent = Split-Path $target -Parent
    if (-not (Test-Path $parent)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }

    if (Test-Path $target) {
        Remove-Item $target -Recurse -Force
    }

    Copy-Item -Path $source -Destination $target -Recurse -Force
    Write-Host "Nainstalovano: $target"
}

Write-Host ""
Write-Host "Hotovo. Restartujte VS Code / Cursor a otevřete soubor .mj"
Write-Host "Tip: Ctrl+Shift+B spusti aktualni program pres interpret."
