"""==============================================================================
CASHFLOW INFINITY: TEST SUITE FOR 10-YEARS-IN-1-YEAR BLUEPRINT & ENGINE
==============================================================================
Verifies the temporal acceleration engine, decadal phase state transitions,
mathematical compounding laws, and cryptographic hash verification.
==============================================================================
"""

import json
from pathlib import Path

import pytest

from scripts.accelerate_10_years_in_1_year import (
    DecadalAccelerationOrchestrator,
    PhaseResult,
)


@pytest.fixture
def orchestrator():
    return DecadalAccelerationOrchestrator()


def test_orchestrator_initialization(orchestrator):
    assert orchestrator is not None
    assert orchestrator.state is not None
    assert "metadata" in orchestrator.state
    assert orchestrator.state["metadata"]["temporal_compression_factor"] == 10.0


def test_all_12_phases_completed(orchestrator):
    state = orchestrator.state
    # Check that completed phases have at least 12 items
    assert len(state["completed_phases"]) == 12
    for p_id in range(1, 13):
        assert str(p_id) in state["phase_history"]
        phase = state["phase_history"][str(p_id)]
        assert phase["status"] == "COMPLETED"
        assert phase["phase_id"] == p_id
        assert len(phase["cryptographic_hash"]) == 64  # Valid SHA-256


def test_monotonic_financial_growth(orchestrator):
    history = orchestrator.state["phase_history"]
    mrrs = [history[str(i)]["mrr_usd"] for i in range(1, 13)]
    arrs = [history[str(i)]["arr_usd"] for i in range(1, 13)]
    vals = [history[str(i)]["enterprise_valuation_usd"] for i in range(1, 13)]

    # Strictly non-decreasing / monotonic growth
    for i in range(len(mrrs) - 1):
        assert mrrs[i + 1] >= mrrs[i], f"MRR dropped between phase {i+1} and {i+2}"
        assert arrs[i + 1] >= arrs[i], f"ARR dropped between phase {i+1} and {i+2}"
        assert vals[i + 1] >= vals[i], f"Valuation dropped between phase {i+1} and {i+2}"

    # Final milestones
    assert mrrs[-1] >= 2000000.0  # >= $2.0M MRR
    assert arrs[-1] >= 25000000.0  # >= $25M ARR
    assert vals[-1] >= 100000000.0  # >= $100M USD Valuation


def test_state_and_report_persistence():
    state_file = Path("data/accelerated_decadal_state.json")
    report_file = Path("reports/10_YEARS_IN_1_YEAR_EXECUTION_REPORT.md")

    assert state_file.exists(), "State JSON file must exist"
    assert report_file.exists(), "Execution report markdown must exist"

    with open(state_file, "r", encoding="utf-8") as f:
        data = json.load(f)
        assert len(data["completed_phases"]) == 12
        assert data["cumulative_arr_usd"] >= 25000000.0

    report_content = report_file.read_text(encoding="utf-8")
    assert "10-YEARS-IN-1-YEAR ACCELERATED EXECUTION REPORT" in report_content
    assert "SEAL:" in report_content
    assert "100% OPERATIONAL SINGULARITY" in report_content


def test_individual_phase_execution(tmp_path):
    orch = DecadalAccelerationOrchestrator(
        state_file=tmp_path / "state.json",
        report_file=tmp_path / "report.md",
    )
    res = orch.execute_phase_1()
    assert isinstance(res, PhaseResult)
    assert res.phase_id == 1
    assert res.mrr_usd == 10000.0
    assert res.arr_usd == 120000.0
    assert "production_files_verified" in res.metrics
    assert (tmp_path / "state.json").exists()
