param(
    [long]$Settled = 75000,
    [long]$NewSettled = 25000,
    [long]$Pipeline = 280000,
    [long]$PayoutUsd = 12000,
    [long]$ThresholdUsd = 2500,
    [int]$Approved = 0
)

$ErrorActionPreference = "Stop"
if ($Settled -lt 0 -or $NewSettled -lt 0 -or $Pipeline -lt 0 -or $PayoutUsd -lt 0 -or $ThresholdUsd -le 0) {
    throw "Invalid negative financial argument or threshold"
}

$totalSettled = $Settled + $NewSettled
$hitlRequired = $PayoutUsd -gt $ThresholdUsd
$transferAllowed = (-not $hitlRequired) -or ($Approved -eq 1)
$isolated = $totalSettled -ne ($totalSettled + $Pipeline)
$status = if ($transferAllowed) { "APPROVED_EXECUTION" } else { "GATED_PENDING_APPROVAL" }

$payload = [ordered]@{
    language = "PowerShell"
    settled_cash_inr = $totalSettled
    pipeline_value_inr = $Pipeline
    hitl_required = $hitlRequired
    transfer_allowed = $transferAllowed
    settled_vs_pipeline_isolated = $isolated
    status = $status
}
$payload | ConvertTo-Json -Compress
