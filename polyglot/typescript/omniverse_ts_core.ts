declare const process: { argv: string[]; exit: (code?: number) => never };

export interface PolyglotSettlementReceipt {
  language: string;
  settled_cash_inr: number;
  pipeline_value_inr: number;
  proposed_payout_usd: number;
  hitl_threshold_usd: number;
  hitl_required: boolean;
  transfer_allowed: boolean;
  settled_vs_pipeline_isolated: boolean;
  status: string;
}

export function evaluateLedger(
  settled: number,
  newSettled: number,
  pipeline: number,
  payoutUsd: number,
  thresholdUsd: number,
  approved: boolean,
): PolyglotSettlementReceipt {
  if (settled < 0 || newSettled < 0 || pipeline < 0 || payoutUsd < 0 || thresholdUsd <= 0) {
    throw new Error("Invalid negative financial input or threshold");
  }
  const totalSettled = settled + newSettled;
  const hitlRequired = payoutUsd > thresholdUsd;
  const transferAllowed = !hitlRequired || approved;
  return {
    language: "TypeScript",
    settled_cash_inr: totalSettled,
    pipeline_value_inr: pipeline,
    proposed_payout_usd: payoutUsd,
    hitl_threshold_usd: thresholdUsd,
    hitl_required: hitlRequired,
    transfer_allowed: transferAllowed,
    settled_vs_pipeline_isolated: totalSettled !== totalSettled + pipeline,
    status: transferAllowed ? "APPROVED_EXECUTION" : "GATED_PENDING_APPROVAL",
  };
}

const a = process.argv.slice(2);
const settled = a.length > 0 ? Number(a[0]) : 75000;
const newSettled = a.length > 1 ? Number(a[1]) : 25000;
const pipeline = a.length > 2 ? Number(a[2]) : 280000;
const payoutUsd = a.length > 3 ? Number(a[3]) : 12000;
const thresholdUsd = a.length > 4 ? Number(a[4]) : 2500;
const approved = a.length > 5 && a[5] === "1";

console.log(JSON.stringify(evaluateLedger(settled, newSettled, pipeline, payoutUsd, thresholdUsd, approved)));
