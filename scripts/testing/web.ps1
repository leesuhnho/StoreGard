[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$WebDir = Join-Path $Root "apps\web"

Push-Location $WebDir
try {
    npm run lint
    npm run typecheck
}
finally {
    Pop-Location
}
