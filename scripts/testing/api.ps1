[CmdletBinding()]
param(
    [switch]$Format
)

$ErrorActionPreference = "Stop"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$ApiDir = Join-Path $Root "apps\api"
$LocalPython = Join-Path $ApiDir ".venv\Scripts\python.exe"
$Python = if (Test-Path $LocalPython) { $LocalPython } else { "python" }

Push-Location $ApiDir
try {
    if ($Format) {
        & $Python -B -m ruff format --no-cache .
    }
    else {
        & $Python -B -m ruff format --check --no-cache .
    }

    & $Python -B -m ruff check --no-cache .
    & $Python -B -m pytest -q -p no:cacheprovider
}
finally {
    Pop-Location
}
