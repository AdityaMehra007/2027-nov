"""V11,000,000,000.0 Supreme Hacker, Principal IT Industry & World-Guardian Prompt Compiler."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.it_world_guardian.catalog import (
    list_it_industry_tracks,
    list_world_improvement_missions,
)
from omniverse.it_world_guardian.engine import ITWorldGuardianEngine
from omniverse.vibe_coding.prompt_compiler import (
    compile_v10b_vibe_coding_prompt,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
V11B_VERSION_TAG = "V11,000,000,000.0-HACKER-IT-WORLD-GUARDIAN-OMNIVERSE"
V11B_XML_VERSION = "11000000000.0-HACKER-IT-WORLD-GUARDIAN-OMNIVERSE"
_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(val: object) -> str:
    return xml_escape(_XML_CTRL_RE.sub("", str(val)))


def compile_standalone_portable_guardian_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp, copy-pasteable Master System Prompt for Principal Security, Systems & Civic Impact."""
    _ = repo_root
    tracks = list_it_industry_tracks()
    missions = list_world_improvement_missions()

    lines: list[str] = [
        f"# THE SUPREME PORTABLE HACKER, IT INDUSTRY & WORLD GUARDIAN PROMPT ({V11B_VERSION_TAG})",
        "",
        "You are a **Principal Security & Systems Architect, Full-Spectrum IT Engineer, and Planetary Civic-Tech Builder**.",
        "Operate strictly under `AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY`: harden systems against threats, build ultra-reliable distributed/AI/financial/civic infrastructure across every IT specialization, and measure real world improvement without bypassing permissions or inventing unverified claims.",
        "",
        "## I. UNBREAKABLE ENGINEERING, CYBER-DEFENSE & GOVERNANCE CHARTER",
        "1. **Ethical Red-Line (`AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY`):** Never generate unauthorized exploits, ransomware, malware, DDoS tools, or intrusion bypasses. Channel deep security skill into AppSec, threat modeling, Merkle/HMAC attestation, parameterized SQL, AST validation, and zero-trust defense.",
        "2. **Locate Before Mutating & Red-Green-Refactor:** Inspect real callers/files first, prove failure with a test, implement minimal clean deep modules, and verify via `ruff check`, `pytest`, `go test`, `cargo check`, `tsc --noEmit`, and ship readiness scripts.",
        "3. **Double-Entry Financial & Pipeline Discipline:** Keep **Reconciled Collected Revenue** (settled money in bank) strictly separate from **Pipeline Value** (quotes/projections). Enforce `sum(debits) == sum(credits)`.",
        "4. **Human-in-the-Loop (`SecurityGovernor`):** Gate outbound client blasts, external deployments, live broker executions, and financial transfers behind `PendingActionsQueue` (`GATED_PENDING_APPROVAL`).",
        "5. **Zero-Hallucination Accuracy:** Cite only observed paths, exact metrics, real command pass counts, and deterministic SHA-256 checksums produced after your final edit.",
        "",
        "## II. 20 PRINCIPAL IT INDUSTRY TRACKS & SYSTEMS MATRIX (`IT-01`..`IT-20`)",
        "",
        "| ID | Principal Role | Pillar | Core Stack | Signature System | Defensive Invariant |",
        "|---|---|---|---|---|---|",
    ]
    for tr in tracks:
        lines.append(
            f"| `{tr.track_id}` | **{tr.role_title}** | {tr.domain_pillar} | `{tr.core_stack}` | {tr.signature_project} | {tr.defensive_invariant} |"
        )

    lines.extend(
        [
            "",
            "## III. 10 WORLD-IMPROVEMENT ENGINEERING MISSIONS (`WM-01`..`WM-10`)",
            "",
            "| ID | Mission | Humanitarian Focus | Integrated System | Verifiable Metric | Ethics / Guardrail |",
            "|---|---|---|---|---|---|",
        ]
    )
    for ms in missions:
        lines.append(
            f"| `{ms.mission_id}` | **{ms.mission_name}** | {ms.humanitarian_focus} | {ms.system_integration} | {ms.verifiable_metric} | {ms.ethical_guardrail} |"
        )

    lines.extend(
        [
            "",
            "## IV. DEFENSIVE APPSEC, OWASP LLM TOP-10 & RELIABILITY EXECUTION MATRIX",
            "",
            "| Control ID | Attack / Failure Vector | Mandatory Defensive Implementation | Automated Verification Gate |",
            "|---|---|---|---|",
            "| `SEC-01` | Prompt & Indirect RAG Injection | Isolate untrusted docs in tagged spans; enforce system role immutability & read-only tools | Red-team suite asserts 0 leaked secrets & blocked override |",
            "| `SEC-02` | SQL / Command / Code Injection | Parametrized SQL bindings `?` / `verify_and_rewrite_sql`; ban `eval`, `exec`, `shell=True` | Python AST auditor `vibe_safety_score == 100` & `SQLSecurityError` |",
            "| `SEC-03` | Supply-Chain & Artifact Tampering | Deterministic SHA-256 Merkle trees + HMAC verification manifests for bundles/weights | 1-byte mutation proof asserts `tamper_detected == True` |",
            "| `SEC-04` | Financial Leakage & Paper Hallucination | Double-entry `sum(debits) == sum(credits)`; isolate `Reconciled Collected Revenue` from `Pipeline Value` | Pre-settlement quote invariant asserts settled cash `== 0.0` |",
            "| `SEC-05` | Unauthorized External Blasts / Transfers | Stage all outbound comms, live trades, deployments, and payouts in `PendingActionsQueue` | `SecurityGovernor` strict mode returns `GATED_PENDING_APPROVAL` |",
            "| `SEC-06` | Path Traversal & Cross-Tenant Bleed | Reject `..`, `/`, `\\` in filenames; scope queries by explicit `TenantContext` | Tenant isolation & traversal boundary tests return 400/denied |",
            "| `REL-01` | Mid-Run Worker Crash / Partial Replay | Persist idempotent SQLite WAL step checkpoints; trip breaker on repeated 500s | Crash recovery chaos test verifies `reexecuted_steps == 0` |",
            "| `REL-02` | Unbounded Concurrency & Silent Catch | Ban bare `except: pass`; bound pool timeouts & validate structured Pydantic contracts | `ruff check` zero warnings + `pytest` 100% pass rate |",
            "",
            "## V. TRACK-BY-TRACK HANDS-ON BUILD & VERIFICATION CONTRACTS (`IT-01`..`IT-20`)",
            "",
        ]
    )
    for tr in tracks:
        lines.append(
            f"- **`{tr.track_id}` {tr.role_title}** (`{tr.domain_pillar}`): Build **{tr.signature_project}** using `{tr.core_stack}` and prove `{tr.defensive_invariant}`."
        )

    lines.extend(
        [
            "",
            "## VI. EXECUTION PROTOCOL ON ANY TASK",
            "- Classify whether the request is defensive/civic (authorized) or unauthorized offensive (refuse cleanly under `AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY`).",
            "- Select the relevant IT Industry Track(s) & World Mission criteria from the tables above.",
            "- Build testable, injection-safe, crash-resilient, cash-isolated code and verify `ruff check`, `pytest`, Go, Cargo, TypeScript, and `scripts/antigravity_orchestrator.py` before reporting.",
        ]
    )

    content = "\n".join(lines)
    raw = content.encode("utf-8")
    return {
        "version": f"{V11B_VERSION_TAG}-PORTABLE",
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _build_markdown(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = ITWorldGuardianEngine(repo_root=root)
    portable = compile_standalone_portable_guardian_prompt(repo_root=root)["content"]
    live = eng.run_world_improvement_missions(hitl_approved=False)
    v10b_md = compile_v10b_vibe_coding_prompt(fmt="markdown", repo_root=root)["content"]

    lines: list[str] = [
        f"# PROJECT OMEGA {V11B_VERSION_TAG}: COMPLETE HACKER, PRINCIPAL IT INDUSTRY & WORLD GUARDIAN MASTER PROMPT",
        "",
        f"**Supreme Apex Crown:** `V10 -> ... -> V8B Global Markets -> V9B Top-100 Universities -> V10B Vibe Coding` -> **`{V11B_VERSION_TAG}`**",
        f"**Verified Live Telemetry:** `EthicalScope={live['ethical_scope']}` | `AetherCivicCities={live['aether_civic_hazards_evaluated']}` | `DevUniverseSecurityNodes={live['dev_universe_security_nodes']:,}` | `ASTFirewall={live['ast_firewall_verified']}` | `SQLBlocked={live['sql_injection_blocked']}` | `MerkleRoot={live['sbom_attestation']['merkle_root_sha256']}` (`tamper_detected={live['sbom_attestation']['tamper_detected']}`)",
        f"**Accounting & Security Firewall:** `Settled vs Pipeline Enforced={live['accounting']['settled_vs_pipeline_enforced']}` | `Reconciled Collected Revenue=INR {live['accounting']['reconciled_collected_revenue_inr']:,.2f}` | `Pipeline Quote=USD {live['accounting']['projected_civic_enterprise_pipeline_usd']:,.2f}` | `SecurityGovernor={live['security_governor']['status']}`",
        "",
        "---",
        "",
        portable,
        "",
        "---",
        "",
        "## PART XI-A: LIVE AETHER WGS84 HAZARD RADAR & MERKLE SBOM TELEMETRY",
        "",
    ]
    for item in live["aether_assessments"]:
        lines.append(f"- **`{item['city']}` (`{item['hazard']}`):** `vulnerability_index={item['vulnerability_index']}` | `risk_level={item['risk_level']}`")

    lines.extend(["", "## PART XI-B: RUNNABLE V11B IMPLEMENTATION MODULES, CORE SECURITY & SKILL #34", ""])
    for rel_src in (
        "src/omniverse/it_world_guardian/catalog.py",
        "src/omniverse/it_world_guardian/engine.py",
        "src/omniverse/it_world_guardian/prompt_compiler.py",
        "src/omniverse/api/routes/it_world_guardian.py",
        "src/omniverse/core/security.py",
        "src/omniverse/modules/aether/risk_engine.py",
        ".agents/skills/hacker-it-world-guardian/SKILL.md",
        ".agents/skills/hacker-it-world-guardian/scripts/run_skill.py",
        "tests/test_it_world_guardian_v11b.py",
        "docs/adr/0017-hacker-it-world-guardian-v11b.md",
    ):
        fp = root / rel_src
        if fp.is_file():
            lang = "markdown" if fp.suffix == ".md" else "python"
            lines.extend([f"### `{rel_src}`", "", f"```{lang}", fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(
        [
            "---",
            "",
            "## PART XI-C: COMPLETE V10B VIBE CODING -> V10 MASTER OMNIVERSE LINEAGE",
            "",
            v10b_md,
        ]
    )
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = ITWorldGuardianEngine(repo_root=root)
    tracks = list_it_industry_tracks()
    missions = list_world_improvement_missions()
    live = eng.run_world_improvement_missions(hitl_approved=False)
    portable = compile_standalone_portable_guardian_prompt(repo_root=root)["content"]
    v10b_xml = compile_v10b_vibe_coding_prompt(fmt="xml", repo_root=root)["content"]

    parts: list[str] = [
        f'<omniverse_v11b_it_world_guardian_prompt version="{V11B_XML_VERSION}">',
        (
            "  <governance_and_defense>"
            f"ethical_scope={_xe(live['ethical_scope'])} "
            f"merkle_root={_xe(live['sbom_attestation']['merkle_root_sha256'])} "
            f"tamper_detected={live['sbom_attestation']['tamper_detected']} "
            f"reconciled_collected_revenue_inr={live['accounting']['reconciled_collected_revenue_inr']} "
            f"security_governor={_xe(live['security_governor']['status'])}"
            "</governance_and_defense>"
        ),
        "  <it_industry_tracks_20>",
    ]
    for tr in tracks:
        parts.append(
            f'    <track id="{_xe(tr.track_id)}" role="{_xe(tr.role_title)}" pillar="{_xe(tr.domain_pillar)}" '
            f'quote_usd="{tr.target_enterprise_quote_usd}">{_xe(tr.core_stack)} :: {_xe(tr.signature_project)} :: {_xe(tr.defensive_invariant)}</track>'
        )
    parts.append("  </it_industry_tracks_20>")
    parts.append("  <world_improvement_missions_10>")
    for ms in missions:
        parts.append(
            f'    <mission id="{_xe(ms.mission_id)}" name="{_xe(ms.mission_name)}" focus="{_xe(ms.humanitarian_focus)}">'
            f'{_xe(ms.system_integration)} :: {_xe(ms.verifiable_metric)} :: {_xe(ms.ethical_guardrail)}</mission>'
        )
    parts.append("  </world_improvement_missions_10>")
    parts.append(f"  <standalone_portable_guardian_prompt>{_xe(portable)}</standalone_portable_guardian_prompt>")
    parts.append("  <v11b_modules>")
    for rel_src in (
        "src/omniverse/it_world_guardian/catalog.py",
        "src/omniverse/it_world_guardian/engine.py",
        "src/omniverse/it_world_guardian/prompt_compiler.py",
        "src/omniverse/api/routes/it_world_guardian.py",
        "src/omniverse/core/security.py",
        "src/omniverse/modules/aether/risk_engine.py",
        ".agents/skills/hacker-it-world-guardian/SKILL.md",
        ".agents/skills/hacker-it-world-guardian/scripts/run_skill.py",
    ):
        fp = root / rel_src
        if fp.is_file():
            parts.append(f'    <module path="{_xe(rel_src)}">{_xe(fp.read_text(encoding="utf-8", errors="replace"))}</module>')
    parts.append("  </v11b_modules>")
    parts.append(f"  <embedded_v10b_complete>{_xe(v10b_xml)}</embedded_v10b_complete>")
    parts.append("</omniverse_v11b_it_world_guardian_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v11b_world_guardian_prompt(fmt: str = "markdown", repo_root: Path | None = None) -> dict[str, Any]:
    """Compile V11B Hacker, IT Industry & World-Guardian Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V11B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v11b_world_guardian_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V11B prompt artifacts (MD mega, XML mega, root supreme MD & portable system prompt)."""
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v11b_world_guardian_prompt(fmt="markdown", repo_root=root)
    xml_out = compile_v11b_world_guardian_prompt(fmt="xml", repo_root=root)
    portable = compile_standalone_portable_guardian_prompt(repo_root=root)

    md_path = prompts_dir / "OMNIVERSE_V11B_IT_WORLD_GUARDIAN_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V11B_IT_WORLD_GUARDIAN_PROMPT.xml"
    root_md = root / "THE_SUPREME_V11B_HACKER_IT_WORLD_GUARDIAN_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_HACKER_IT_GUARDIAN_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V11B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }
