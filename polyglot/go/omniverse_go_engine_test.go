package main

import "testing"

func TestEvaluateLedgerParityAndIsolation(t *testing.T) {
	res, err := EvaluateLedger(75000, 25000, 280000, 12000, 2500, false)
	if err != nil {
		t.Fatalf("unexpected error: %v", err)
	}
	if res.SettledCashInr != 100000 {
		t.Fatalf("expected 100000 settled INR, got %d", res.SettledCashInr)
	}
	if res.PipelineValueInr != 280000 {
		t.Fatalf("expected 280000 pipeline INR, got %d", res.PipelineValueInr)
	}
	if !res.HitlRequired || res.TransferAllowed || res.Status != "GATED_PENDING_APPROVAL" {
		t.Fatalf("expected HITL gate block, got %+v", res)
	}
	if !res.SettledVsPipelineIsolated {
		t.Fatalf("expected strict settled vs pipeline separation")
	}

	approved, err := EvaluateLedger(75000, 25000, 280000, 12000, 2500, true)
	if err != nil {
		t.Fatalf("unexpected error on approved case: %v", err)
	}
	if !approved.TransferAllowed || approved.Status != "APPROVED_EXECUTION" {
		t.Fatalf("expected approved execution, got %+v", approved)
	}
}
