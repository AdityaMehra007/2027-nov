"""Red-Green TDD smoke test for omniverse_vibe_starter."""

from api import run_snapshot


def test_cash_isolation_and_hitl_gate() -> None:
    """Ensure settled cash stays isolated from Pipeline Value."""
    data = run_snapshot()
    assert data['reconciled_collected_revenue_inr'] == 0.0
    assert data['pipeline_value_usd'] > 0.0
    assert data['security_governor_gate'] == 'APPROVED_NON_FINANCIAL_OR_HITL'
