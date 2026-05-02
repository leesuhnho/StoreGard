[CmdletBinding()]
param(
    [switch]$Format
)

$ErrorActionPreference = "Stop"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..\..")

if ($Format) {
    & (Join-Path $PSScriptRoot "api.ps1") -Format
}
else {
    & (Join-Path $PSScriptRoot "api.ps1")
}

& (Join-Path $PSScriptRoot "web.ps1")

Push-Location $Root
try {
    docker compose config --quiet
}
finally {
    Pop-Location
}
