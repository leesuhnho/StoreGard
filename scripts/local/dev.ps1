[CmdletBinding()]
param(
    [ValidateSet("up", "down", "restart", "logs", "ps", "health", "worker")]
    [string]$Action = "up",

    [switch]$Build
)

$ErrorActionPreference = "Stop"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $Root

switch ($Action) {
    "up" {
        if ($Build) {
            docker compose up --build
        }
        else {
            docker compose up
        }
    }
    "down" {
        docker compose down
    }
    "restart" {
        docker compose down
        docker compose up --build
    }
    "logs" {
        docker compose logs -f
    }
    "ps" {
        docker compose ps
    }
    "health" {
        Invoke-RestMethod "http://localhost:8000/health" | ConvertTo-Json -Depth 5
    }
    "worker" {
        docker compose exec api python -m src.workers.verify
    }
}
