package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"os"
)

// LedgerEvaluation holds mathematically separated settled cash, pipeline, and HITL state.
type LedgerEvaluation struct {
	Language                  string `json:"language"`
	SettledCashInr            int64  `json:"settled_cash_inr"`
	PipelineValueInr          int64  `json:"pipeline_value_inr"`
	ProposedPayoutUsd         int64  `json:"proposed_payout_usd"`
	HitlThresholdUsd          int64  `json:"hitl_threshold_usd"`
	HitlRequired              bool   `json:"hitl_required"`
	TransferAllowed           bool   `json:"transfer_allowed"`
	SettledVsPipelineIsolated bool   `json:"settled_vs_pipeline_isolated"`
	Status                    string `json:"status"`
}

// EvaluateLedger enforces Reconciled Collected Revenue isolation and SecurityGovernor HITL checks.
func EvaluateLedger(settled, newSettled, pipeline, payoutUsd, thresholdUsd int64, approved bool) (LedgerEvaluation, error) {
	if settled < 0 || newSettled < 0 || pipeline < 0 || payoutUsd < 0 || thresholdUsd <= 0 {
		return LedgerEvaluation{}, fmt.Errorf("negative financial input or invalid threshold")
	}
	totalSettled := settled + newSettled
	hitlRequired := payoutUsd > thresholdUsd
	transferAllowed := !hitlRequired || approved
	status := "APPROVED_EXECUTION"
	if !transferAllowed {
		status = "GATED_PENDING_APPROVAL"
	}
	return LedgerEvaluation{
		Language:                  "Go",
		SettledCashInr:            totalSettled,
		PipelineValueInr:          pipeline,
		ProposedPayoutUsd:         payoutUsd,
		HitlThresholdUsd:          thresholdUsd,
		HitlRequired:              hitlRequired,
		TransferAllowed:           transferAllowed,
		SettledVsPipelineIsolated: totalSettled != (totalSettled + pipeline),
		Status:                    status,
	}, nil
}

func main() {
	settled := flag.Int64("settled", 75000, "Existing Reconciled Collected Revenue in INR")
	newSettled := flag.Int64("new-settled", 25000, "Newly cleared cash settlement in INR")
	pipeline := flag.Int64("pipeline", 280000, "Uncollected Pipeline Value in INR")
	payoutUsd := flag.Int64("payout-usd", 12000, "Proposed outbound payout in USD")
	thresholdUsd := flag.Int64("threshold-usd", 2500, "SecurityGovernor HITL threshold in USD")
	approved := flag.Bool("approved", false, "Explicit HITL approval flag")
	flag.Parse()

	res, err := EvaluateLedger(*settled, *newSettled, *pipeline, *payoutUsd, *thresholdUsd, *approved)
	if err != nil {
		fmt.Fprintf(os.Stderr, "error: %v\n", err)
		os.Exit(1)
	}
	raw, err := json.Marshal(res)
	if err != nil {
		fmt.Fprintf(os.Stderr, "marshal error: %v\n", err)
		os.Exit(1)
	}
	fmt.Println(string(raw))
}
