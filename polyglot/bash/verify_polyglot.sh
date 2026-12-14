#!/usr/bin/env bash
set -euo pipefail

SETTLED="${1:-75000}"
NEW_SETTLED="${2:-25000}"
PIPELINE="${3:-280000}"
PAYOUT_USD="${4:-12000}"
THRESHOLD_USD="${5:-2500}"
APPROVED="${6:-0}"

TOTAL_SETTLED=$((SETTLED + NEW_SETTLED))
HITL_REQUIRED="false"
TRANSFER_ALLOWED="true"
STATUS="APPROVED_EXECUTION"

if [ "$PAYOUT_USD" -gt "$THRESHOLD_USD" ]; then
  HITL_REQUIRED="true"
  if [ "$APPROVED" != "1" ]; then
    TRANSFER_ALLOWED="false"
    STATUS="GATED_PENDING_APPROVAL"
  fi
fi

ISOLATED="false"
if [ "$TOTAL_SETTLED" -ne $((TOTAL_SETTLED + PIPELINE)) ]; then
  ISOLATED="true"
fi

printf '{"language":"Bash","settled_cash_inr":%d,"pipeline_value_inr":%d,"hitl_required":%s,"transfer_allowed":%s,"settled_vs_pipeline_isolated":%s,"status":"%s"}\n' \
  "$TOTAL_SETTLED" "$PIPELINE" "$HITL_REQUIRED" "$TRANSFER_ALLOWED" "$ISOLATED" "$STATUS"
