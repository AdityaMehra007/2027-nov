@echo off
setlocal enabledelayedexpansion
set settled=%~1
if "%settled%"=="" set settled=75000
set new_settled=%~2
if "%new_settled%"=="" set new_settled=25000
set pipeline=%~3
if "%pipeline%"=="" set pipeline=280000
set payout_usd=%~4
if "%payout_usd%"=="" set payout_usd=12000
set threshold_usd=%~5
if "%threshold_usd%"=="" set threshold_usd=2500
set approved=%~6
if "%approved%"=="" set approved=0

set /a total_settled=%settled% + %new_settled%
set hitl_required=false
set transfer_allowed=true
set status=APPROVED_EXECUTION

if %payout_usd% GTR %threshold_usd% (
    set hitl_required=true
    if NOT "%approved%"=="1" (
        set transfer_allowed=false
        set status=GATED_PENDING_APPROVAL
    )
)

set /a mixed=%total_settled% + %pipeline%
set isolated=false
if NOT %total_settled% EQU %mixed% set isolated=true

echo {"language":"Windows Batch","settled_cash_inr":!total_settled!,"pipeline_value_inr":%pipeline%,"hitl_required":!hitl_required!,"transfer_allowed":!transfer_allowed!,"settled_vs_pipeline_isolated":!isolated!,"status":"!status!"}
