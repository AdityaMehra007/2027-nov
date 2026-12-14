BEGIN {
    FS = ","
    settled = (settled != "" ? settled + 0 : 75000)
    new_settled = (new_settled != "" ? new_settled + 0 : 25000)
    pipeline = (pipeline != "" ? pipeline + 0 : 280000)
    payout_usd = (payout_usd != "" ? payout_usd + 0 : 12000)
    threshold_usd = (threshold_usd != "" ? threshold_usd + 0 : 2500)
    approved = (approved != "" ? approved + 0 : 0)

    total_settled = settled + new_settled
    hitl_required = (payout_usd > threshold_usd ? 1 : 0)
    transfer_allowed = (!hitl_required || approved == 1 ? 1 : 0)
    isolated = (total_settled != (total_settled + pipeline) ? 1 : 0)
    status = (transfer_allowed ? "APPROVED_EXECUTION" : "GATED_PENDING_APPROVAL")

    printf "{\"language\":\"GNU Awk\",\"settled_cash_inr\":%d,\"pipeline_value_inr\":%d,\"hitl_required\":%s,\"transfer_allowed\":%s,\"settled_vs_pipeline_isolated\":%s,\"status\":\"%s\"}\n",
        total_settled,
        pipeline,
        (hitl_required ? "true" : "false"),
        (transfer_allowed ? "true" : "false"),
        (isolated ? "true" : "false"),
        status
    exit 0
}
