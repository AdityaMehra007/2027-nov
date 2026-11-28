"""Red-Green TDD suite verifying Cosmos-300 taxonomy, mathematical kernels,
Air-Gapped Security Governor gating, tamper-evident hash chain, and standalone materialization.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

from omniverse.cosmos300 import (
    COSMOS_300_CATALOG,
    CoreAlignment,
    Cosmos300Engine,
    GovernanceClass,
    MasteryLevel,
    get_project_spec,
)
from omniverse.cosmos300.materializer import materialize_cosmos_300


def test_catalog_has_300_unique_projects_across_6_levels_and_30_domains():
    """Verify exact 300-project structure: 6 levels x 50 projects, 30 domains x 10 projects."""
    assert len(COSMOS_300_CATALOG) == 300

    ids = [p.project_id for p in COSMOS_300_CATALOG]
    slugs = [p.slug for p in COSMOS_300_CATALOG]
    names = [p.name for p in COSMOS_300_CATALOG]

    assert ids == list(range(1, 301))
    assert len(set(slugs)) == 300
    assert all(isinstance(n, str) and len(n) >= 3 for n in names)

    level_counts = {lvl: 0 for lvl in MasteryLevel}
    domain_counts: dict[str, int] = {}
    alignments: set[CoreAlignment] = set()
    governances: set[GovernanceClass] = set()

    for spec in COSMOS_300_CATALOG:
        level_counts[spec.level] += 1
        domain_counts[spec.domain_code] = domain_counts.get(spec.domain_code, 0) + 1
        alignments.add(spec.core_alignment)
        governances.add(spec.governance)

    assert len(level_counts) == 6
    assert all(count == 50 for count in level_counts.values()), level_counts
    assert len(domain_counts) == 30
    assert all(count == 10 for count in domain_counts.values()), domain_counts
    assert CoreAlignment.CORE_ALPHA in alignments
    assert CoreAlignment.CORE_BETA in alignments
    assert GovernanceClass.AUTONOMOUS_TASK in governances
    assert GovernanceClass.GATED_OPERATION in governances


@pytest.mark.parametrize(
    "project_id",
    [1, 11, 21, 31, 41, 51, 61, 71, 81, 91, 101, 111, 121, 131, 141, 151, 161, 171, 181, 191, 201, 211, 221, 231, 241, 251, 261, 271, 281, 291, 300],
)
def test_every_domain_executes_authentic_computation_and_holds_invariant(project_id: int):
    """Verify at least one representative system per domain executes real math and holds its invariant."""
    engine = Cosmos300Engine(strict_governance=False)
    res = engine.execute_project(project_id, params={"primary": 12, "secondary": 4})

    assert res.project_id == project_id
    assert res.status == "EXECUTED"
    assert res.invariant_held is True
    assert len(res.sha256_seal) == 64
    assert isinstance(res.metric_value, (int, float))
    assert math.isfinite(float(res.metric_value))
    assert isinstance(res.details, dict) and len(res.details) >= 2


def test_specific_mathematical_invariants_across_levels():
    """Verify domain algorithms compute genuine analytical/numerical answers, not constant stubs."""
    engine = Cosmos300Engine(strict_governance=False)

    # D05 #42: Shamir threshold secret sharing over GF(65537)
    r_shamir = engine.execute_project(42, params={"secret": 42424, "threshold": 3, "shares": 5})
    assert r_shamir.details["reconstructed_secret"] == 42424
    assert r_shamir.invariant_held is True

    # D07 #63: Black-Scholes European Option Call & Delta in (0, 1)
    r_bsm = engine.execute_project(63, params={"spot": 100.0, "strike": 100.0, "rate": 0.05, "vol": 0.2, "maturity": 1.0})
    assert 8.0 < r_bsm.details["call_price"] < 14.0
    assert 0.5 < r_bsm.details["call_delta"] < 0.75

    # D14 #131: Kahn Topological Sort Swarm DAG
    r_dag = engine.execute_project(131, params={"nodes": 6})
    assert len(r_dag.details["topological_order"]) == 6

    # D21 #201: Nussinov RNA Secondary Structure Folding
    r_rna = engine.execute_project(201, params={"sequence": "GGGAAACCC"})
    assert r_rna.details["max_base_pairs"] >= 3

    # D25 #241: Bell state quantum statevector normalization
    r_qsim = engine.execute_project(241, params={"qubits": 2})
    assert abs(r_qsim.details["total_probability"] - 1.0) < 1e-9
    assert r_qsim.details["bell_entangled_prob"] > 0.99


def test_air_gapped_security_governor_gates_high_value_operations():
    """Gated Operations > $10,000 USD must pause in PendingActionsQueue until cryptographically signed."""
    engine = Cosmos300Engine(strict_governance=True)

    # Project #58 (escrow-milestone-gate) is GATED_OPERATION
    blocked = engine.execute_project(58, params={"amount_usd": 25000.0, "vendor": "Enterprise_Client"})
    assert blocked.status == "GATED_PENDING_APPROVAL"
    assert blocked.approval_request_id is not None
    assert blocked.invariant_held is True
    assert len(engine.governor.get_pending_requests()) == 1

    # Sign via Air-Gapped Security Governor and re-execute cleanly
    sig = engine.governor.generate_signature(
        blocked.approval_request_id,
        secret_key="test-governor-secret",
    )
    released = engine.execute_project(
        58,
        params={
            "amount_usd": 25000.0,
            "approval_request_id": blocked.approval_request_id,
            "approval_signature": sig,
            "governor_secret": "test-governor-secret",
        },
    )
    assert released.status == "EXECUTED"
    assert released.invariant_held is True


def test_execute_all_300_and_detect_chain_tampering():
    """Executing all 300 projects seals an immutable SHA-256 chain; tampering invalidates verification."""
    engine = Cosmos300Engine(strict_governance=True)
    summary = engine.execute_all(primary=12, secondary=4)

    assert summary["total_projects"] == 300
    assert summary["invariants_passed"] == 300
    assert summary["chain_intact"] is True
    assert len(summary["terminal_sha256"]) == 64
    assert len(engine.ledger) == 300
    assert engine.verify_chain() is True

    # Ensure every single one of the 300 systems emits multi-key telemetry
    for pid in range(1, 301):
        res = engine.execute_project(pid, params={"primary": 12, "secondary": 4})
        assert res.invariant_held is True
        assert len(res.details) >= 2, (pid, res.slug, res.details)

    # Mutate one record in the middle and ensure tamper detection triggers
    engine.ledger[149]["metric_value"] = -999999.0
    assert engine.verify_chain() is False


def test_unknown_project_id_raises_key_error():
    """Out-of-range IDs must fail explicitly instead of silently falling back."""
    engine = Cosmos300Engine()
    with pytest.raises(KeyError):
        get_project_spec(0)
    with pytest.raises(KeyError):
        engine.execute_project(301)
    with pytest.raises(KeyError):
        engine.execute_project(-1)


def test_materialize_300_standalone_projects_and_execute_samples(tmp_path: Path):
    """Materializing 300 project folders writes 900 real zero-placeholder files and runs standalone."""
    manifest = materialize_cosmos_300(output_dir=tmp_path)
    assert manifest["total_projects"] == 300
    assert manifest["total_files"] == 900
    assert manifest["empty_files"] == 0
    assert manifest["placeholder_violations"] == 0

    for pid in (1, 150, 300):
        spec = get_project_spec(pid)
        proj_dir = tmp_path / f"{pid:03d}-{spec.slug}"
        assert (proj_dir / "spec.json").exists()
        assert (proj_dir / "engine.py").exists()
        assert (proj_dir / "README.md").exists()

        proc = subprocess.run(
            [sys.executable, str(proj_dir / "engine.py")],
            cwd=str(tmp_path),
            capture_output=True,
            text=True,
            check=True,
        )
        payload = json.loads(proc.stdout)
        assert payload["project_id"] == pid
        assert payload["invariant_held"] is True
