# PROJECT OMEGA V16B — 24/7/365 Crash-Resilient Watchdog Supervisor (Windows PowerShell)
param(
    [int]$IntervalSeconds = 60,
    [int]$MaxRestarts = 0
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$RestartCount = 0
$BackoffSeconds = 5

while ($true) {
    $RestartCount++
    Write-Host "[V16B-WATCHDOG] Launching perpetual-ops generation #$RestartCount at $(Get-Date -Format o)"
    Push-Location $RepoRoot
    try {
        & python -u -m omniverse.cli perpetual-ops --run-cycles 0 --interval-seconds $IntervalSeconds
        $ExitCode = $LASTEXITCODE
    } finally {
        Pop-Location
    }
    if ($ExitCode -eq 0) {
        Write-Host "[V16B-WATCHDOG] Clean shutdown (exit 0)."
        break
    }
    if ($MaxRestarts -gt 0 -and $RestartCount -ge $MaxRestarts) {
        Write-Error "[V16B-WATCHDOG] Reached MaxRestarts=$MaxRestarts; halting supervisor."
        exit 1
    }
    $SleepSec = [Math]::Min(300, $BackoffSeconds * [Math]::Pow(2, [Math]::Min(5, $RestartCount - 1)))
    Write-Warning "[V16B-WATCHDOG] Exited $ExitCode; sleeping $SleepSec s before self-healing restart..."
    Start-Sleep -Seconds $SleepSec
}
