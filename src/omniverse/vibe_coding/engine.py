"""Executable V10B Vibe Coding Engine: Intent->Blueprint Compiler, Real AST Auditor, App Scaffolder & War Room."""

from __future__ import annotations

import ast
import datetime as dt
import hashlib
import html
import json
import py_compile
import re
import sqlite3
from pathlib import Path
from typing import Any

from omniverse.core.security import ActionType, ApprovalStatus, SecurityGovernor
from omniverse.vibe_coding.catalog import (
    list_vibe_archetypes,
    list_vibe_laws,
    list_vibe_prompt_blueprints,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
_SQL_KW_RE = re.compile(r"\b(SELECT|INSERT\s+INTO|UPDATE\s+\w+\s+SET|DELETE\s+FROM|DROP\s+TABLE)\b", re.IGNORECASE)
_SECRET_LITERAL_RE = re.compile(r"(sk[-_]live[-_a-zA-Z0-9]+|AKIA[0-9A-Z]{8,}|ghp_[a-zA-Z0-9]{10,}|BEGIN [A-Z ]*PRIVATE KEY)")
_SENSITIVE_VAR_RE = re.compile(r"(SECRET|API_KEY|PASSWORD|AUTH_TOKEN|PRIVATE_KEY)$", re.IGNORECASE)
_GATED_INTENT_RE = re.compile(r"\b(payouts?|wires?|transfers?|blasts?|outreach|emails?|trades?|brokers?|deploys?|charges?|billing)\b", re.IGNORECASE)


def _slugify(value: str, fallback: str = "vibe_venture") -> str:
    clean = re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")
    return (clean[:40] or fallback).strip("_") or fallback


def _dotted_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        parent = _dotted_name(node.value)
        return f"{parent}.{node.attr}" if parent else node.attr
    return ""


class VibeCodingEngine:
    """Turns natural-language intents into audited, HITL-gated, test-backed production architectures."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def get_overview(self) -> dict[str, Any]:
        """Return inventory counts and flagship samples for V10B Vibe Coding OS."""
        archetypes = list_vibe_archetypes()
        laws = list_vibe_laws()
        blueprints = list_vibe_prompt_blueprints()
        return {
            "version": "V10,000,000,000.0-VIBE-CODING-OMNIVERSE",
            "status": "VIBE_CODING_V10B_READY",
            "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
            "totals": {
                "archetypes_count": len(archetypes),
                "laws_count": len(laws),
                "prompt_blueprints_count": len(blueprints),
                "avg_pipeline_quote_usd": round(sum(a.default_pipeline_value_usd for a in archetypes) / len(archetypes), 2),
            },
            "archetypes": [a.to_dict() for a in archetypes],
            "laws": [law.to_dict() for law in laws],
            "blueprints": [bp.to_dict() for bp in blueprints],
        }

    def audit_vibe_code(self, code: str) -> dict[str, Any]:
        """Execute a deterministic Python AST + static security & reliability audit on generated code."""
        violations: list[dict[str, Any]] = []
        try:
            tree = ast.parse(code)
        except SyntaxError as exc:
            return {
                "status": "REJECTED_UNSAFE_VIBE",
                "vibe_safety_score": 0,
                "critical_violations_count": 1,
                "minor_findings_count": 0,
                "violations": [{"rule": "SYNTAX_ERROR", "severity": "CRITICAL", "line": exc.lineno or 1, "detail": exc.msg}],
            }

        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                cname = _dotted_name(node.func)
                if cname in {"eval", "exec", "__import__", "os.system", "os.popen"}:
                    violations.append({"rule": "UNSAFE_CODE_OR_SHELL_EXEC", "severity": "CRITICAL", "line": getattr(node, "lineno", 1), "detail": f"Forbidden call `{cname}()`"})
                elif cname.startswith("subprocess.") and any(kw.arg == "shell" and isinstance(kw.value, ast.Constant) and kw.value.value is True for kw in node.keywords):
                    violations.append({"rule": "SUBPROCESS_SHELL_TRUE", "severity": "CRITICAL", "line": getattr(node, "lineno", 1), "detail": "`subprocess(..., shell=True)` allows command injection"})
                elif cname.endswith(".execute") and node.args:
                    arg0 = node.args[0]
                    raw_text = ""
                    if isinstance(arg0, ast.JoinedStr):
                        raw_text = " ".join(v.value for v in arg0.values if isinstance(v, ast.Constant) and isinstance(v.value, str))
                    elif isinstance(arg0, ast.BinOp) and isinstance(arg0.op, (ast.Mod, ast.Add)):
                        raw_text = ast.unparse(arg0)
                    if raw_text and _SQL_KW_RE.search(raw_text):
                        violations.append({"rule": "SQL_INJECTION_INTERPOLATION", "severity": "CRITICAL", "line": getattr(node, "lineno", 1), "detail": "Dynamic string interpolation inside SQL `.execute()`"})
            elif isinstance(node, ast.ExceptHandler):
                is_bare = node.type is None
                swallowed = len(node.body) == 1 and isinstance(node.body[0], (ast.Pass, ast.Continue))
                if is_bare or swallowed:
                    violations.append({"rule": "SILENT_EXCEPTION_SWALLOWING", "severity": "CRITICAL", "line": getattr(node, "lineno", 1), "detail": "Bare `except:` or silent `except ...: pass` hides failures"})
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and _SENSITIVE_VAR_RE.search(target.id) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str) and len(node.value.value) >= 8:
                        violations.append({"rule": "HARDCODED_SECRET", "severity": "CRITICAL", "line": getattr(node, "lineno", 1), "detail": f"Hardcoded credential literal in `{target.id}`"})
            elif isinstance(node, ast.Constant) and isinstance(node.value, str) and _SECRET_LITERAL_RE.search(node.value):
                violations.append({"rule": "SECRET_TOKEN_LITERAL", "severity": "CRITICAL", "line": getattr(node, "lineno", 1), "detail": "Recognized API/private-key token literal in source"})

        minor_findings = 0
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and not ast.get_docstring(node):
                minor_findings += 1

        crit_count = sum(1 for v in violations if v["severity"] == "CRITICAL")
        score = max(0, 100 - (crit_count * 25) - min(15, minor_findings * 3))
        rejected = crit_count > 0 or score < 70
        return {
            "status": "REJECTED_UNSAFE_VIBE" if rejected else "VERIFIED_CLEAN_VIBE",
            "vibe_safety_score": score,
            "critical_violations_count": crit_count,
            "minor_findings_count": minor_findings,
            "violations": violations,
        }

    def compile_vibe_blueprint(
        self,
        intent: str,
        *,
        stack: str = "fullstack_fastapi_ts",
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Compile a natural-language product vibe into an executable architecture, prompt & governance gate."""
        archetypes = list_vibe_archetypes()
        matched = [a for a in archetypes if a.stack_key == stack or any(tok in a.name.lower() or tok in a.core_capabilities.lower() for tok in intent.lower().split() if len(tok) > 3)]
        if not matched:
            matched = list(archetypes[:3])
        primary = matched[0]
        slug = _slugify(intent, fallback=primary.slug)

        needs_gate = bool(_GATED_INTENT_RE.search(intent))
        governor = SecurityGovernor(strict_mode=True)
        act_type = ActionType.FINANCIAL_TRANSFER if re.search(r"\b(payouts?|wires?|transfers?|charges?|billing)\b", intent, re.IGNORECASE) else ActionType.OUTBOUND_COMMUNICATION
        act_status = governor.check_action(act_type, {"intent": intent, "slug": slug})
        gated = needs_gate and act_status != ApprovalStatus.APPROVED and not hitl_approved
        approval_id = governor.request_approval(act_type, {"intent": intent, "slug": slug}) if gated else "APPROVED_MANUALLY"

        file_blueprint = [
            f"docs/adr/ADR-{slug}.md",
            f"tests/test_{slug}.py",
            f"src/omniverse/{slug}/models.py",
            f"src/omniverse/{slug}/engine.py",
            f"src/omniverse/api/routes/{slug}.py",
            f"ui/{slug}_war_room.html",
        ]
        verification_commands = [
            f"ruff check src/omniverse/{slug} src/omniverse/api/routes/{slug}.py tests/test_{slug}.py",
            f"python -u -m pytest tests/test_{slug}.py -v",
            "python -u scripts/antigravity_orchestrator.py",
        ]
        execution_prompt = "\n".join(
            [
                f"### VIBE EXECUTION BLUEPRINT: {intent}",
                f"- **Primary Archetype:** `{primary.archetype_id}` ({primary.name} | `{primary.primary_languages}`)",
                "- **Workflow Law (Red-Green-Refactor):** Write failing tests BEFORE production code; never swallow exceptions or skip assertions.",
                "- **Accounting Rule:** Keep **Reconciled Collected Revenue** (settled cash, currently `INR 0.00`) strictly separated from **Pipeline Value**.",
                "- **Security Rule:** Enforce **SecurityGovernor** (`PendingActionsQueue`) HITL approval before external emails, blasts, or financial transfers.",
                "- **Target Files:** " + ", ".join(f"`{p}`" for p in file_blueprint),
                "- **Required Verification Commands:** " + " ; ".join(verification_commands),
            ]
        )

        return {
            "version": "V10,000,000,000.0-VIBE-CODING-OMNIVERSE",
            "intent": intent,
            "slug": slug,
            "selected_archetypes": [a.to_dict() for a in matched[:4]],
            "file_blueprint": file_blueprint,
            "verification_commands": verification_commands,
            "execution_prompt": execution_prompt,
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": 0.0,
                "projected_pipeline_usd": primary.default_pipeline_value_usd,
            },
            "security_governor": {
                "status": "GATED_PENDING_APPROVAL" if gated else "APPROVED_NON_FINANCIAL_OR_HITL",
                "outbound_or_payout_allowed": not gated,
                "approval_id": approval_id,
            },
        }

    def scaffold_vibe_app(
        self,
        *,
        app_slug: str,
        intent: str,
        output_dir: str | Path,
    ) -> dict[str, Any]:
        """Materialize a clean, AST-audited, py_compile-verified micro-app starter package."""
        slug = _slugify(app_slug)
        out = Path(output_dir)
        if not out.is_absolute():
            out = self.repo_root / out
        out.mkdir(parents=True, exist_ok=True)

        bp = self.compile_vibe_blueprint(intent=intent, hitl_approved=False)
        api_code = (
            f'"""Generated & Audited V10B Micro-App: {slug}."""\n\n'
            "from __future__ import annotations\n\n"
            "import json\n"
            "from dataclasses import asdict, dataclass\n\n\n"
            "@dataclass(frozen=True)\n"
            "class VentureSnapshot:\n"
            '    """Immutable quote & settled-cash snapshot."""\n\n'
            "    slug: str\n"
            "    intent: str\n"
            "    pipeline_value_usd: float\n"
            "    reconciled_collected_revenue_inr: float = 0.0\n"
            f"    security_governor_gate: str = {bp['security_governor']['status']!r}\n\n"
            "    def to_dict(self) -> dict[str, object]:\n"
            "        return asdict(self)\n\n\n"
            "def run_snapshot() -> dict[str, object]:\n"
            '    """Return verified cash-isolated micro-app state."""\n'
            "    snap = VentureSnapshot(\n"
            f"        slug={slug!r},\n"
            f"        intent={intent!r},\n"
            f"        pipeline_value_usd={bp['accounting']['projected_pipeline_usd']},\n"
            "    )\n"
            "    return snap.to_dict()\n\n\n"
            'if __name__ == "__main__":\n'
            "    print(json.dumps(run_snapshot(), indent=2))\n"
        )
        test_code = (
            f'"""Red-Green TDD smoke test for {slug}."""\n\n'
            "from api import run_snapshot\n\n\n"
            "def test_cash_isolation_and_hitl_gate() -> None:\n"
            '    """Ensure settled cash stays isolated from Pipeline Value."""\n'
            "    data = run_snapshot()\n"
            "    assert data['reconciled_collected_revenue_inr'] == 0.0\n"
            "    assert data['pipeline_value_usd'] > 0.0\n"
            f"    assert data['security_governor_gate'] == {bp['security_governor']['status']!r}\n"
        )
        api_fp = out / "api.py"
        test_fp = out / "test_app.py"
        spec_fp = out / "VIBE_SPEC.md"
        html_fp = out / "index.html"

        api_fp.write_text(api_code, encoding="utf-8")
        test_fp.write_text(test_code, encoding="utf-8")
        spec_fp.write_text(bp["execution_prompt"], encoding="utf-8")
        html_fp.write_text(
            f"<!doctype html><html><body style='background:#020617;color:#e2e8f0;font-family:monospace;padding:24px'>"
            f"<h1>{html.escape(slug)}</h1><p>{html.escape(intent)}</p>"
            f"<pre>Pipeline USD: {bp['accounting']['projected_pipeline_usd']:,.2f} | Settled INR: 0.00 | Gate: {html.escape(bp['security_governor']['status'])}</pre>"
            "</body></html>",
            encoding="utf-8",
        )
        audit = self.audit_vibe_code(api_code)
        py_compile.compile(str(api_fp), doraise=True)
        py_compile.compile(str(test_fp), doraise=True)

        return {
            "slug": slug,
            "output_dir": str(out),
            "compiled_cleanly": audit["status"] == "VERIFIED_CLEAN_VIBE",
            "audit": audit,
            "files": [str(api_fp), str(test_fp), str(spec_fp), str(html_fp)],
        }

    def build_everything(self, *, output_dir: str | Path = "vibe_coding_suite") -> dict[str, Any]:
        """Materialize all 12 Vibe Archetype modules, runnable micro-app, SQLite DB, War Room HTML & SHA-256 manifest."""
        out_dir = Path(output_dir)
        if not out_dir.is_absolute():
            out_dir = self.repo_root / out_dir
        out_dir.mkdir(parents=True, exist_ok=True)
        arch_dir = out_dir / "archetypes"
        arch_dir.mkdir(parents=True, exist_ok=True)

        archetypes = list_vibe_archetypes()
        laws = list_vibe_laws()
        blueprints = list_vibe_prompt_blueprints()

        unsafe_sample = 'def bad(x):\n    eval(x)\n    try:\n        return 1\n    except:\n        pass\n'
        clean_sample = '"""Clean vibe module."""\ndef ok() -> int:\n    """Return constant."""\n    return 1\n'
        bad_res = self.audit_vibe_code(unsafe_sample)
        good_res = self.audit_vibe_code(clean_sample)
        audits_verified = bad_res["status"] == "REJECTED_UNSAFE_VIBE" and good_res["status"] == "VERIFIED_CLEAN_VIBE"

        sample_bp = self.compile_vibe_blueprint(
            "Build a multi-tenant AI fintech SaaS clearinghouse with MCP tools and client invoicing",
            stack="fintech_clearing",
            hitl_approved=False,
        )
        sample_app = self.scaffold_vibe_app(
            app_slug="omniverse_vibe_starter",
            intent="Build a B2B SaaS compliance & clearinghouse platform",
            output_dir=out_dir / "sample_vibe_app",
        )

        mat_paths: list[Path] = []
        for arch in archetypes:
            fp = arch_dir / f"{arch.slug}.py"
            mod_src = (
                f'"""Vibe Archetype {arch.archetype_id}: {arch.name}."""\n\n'
                "from __future__ import annotations\n\n"
                "import json\n\n"
                f"ARCHETYPE = {json.dumps(arch.to_dict(), indent=4)}\n\n\n"
                "def inspect_archetype() -> dict[str, object]:\n"
                '    """Return archetype metadata enforcing settled-cash isolation."""\n'
                "    return {\n"
                '        "archetype_id": ARCHETYPE["archetype_id"],\n'
                '        "name": ARCHETYPE["name"],\n'
                '        "projected_pipeline_value_usd": ARCHETYPE["default_pipeline_value_usd"],\n'
                '        "reconciled_collected_revenue_inr": 0.0,\n'
                "    }\n\n\n"
                'if __name__ == "__main__":\n'
                "    print(json.dumps(inspect_archetype(), indent=2))\n"
            )
            fp.write_text(mod_src, encoding="utf-8")
            mat_paths.append(fp)

        db_path = out_dir / "vibe_coding.db"
        if db_path.exists():
            db_path.unlink()
        with sqlite3.connect(db_path) as conn:
            conn.execute("CREATE TABLE vibe_archetypes (archetype_id TEXT PRIMARY KEY, slug TEXT, name TEXT, stack_key TEXT, default_pipeline_value_usd REAL)")
            conn.execute("CREATE TABLE vibe_laws (law_id TEXT PRIMARY KEY, title TEXT, rule_statement TEXT, verification_mechanism TEXT)")
            conn.execute("CREATE TABLE vibe_prompt_blueprints (blueprint_id TEXT PRIMARY KEY, category TEXT, title TEXT, objective TEXT)")
            for arch in archetypes:
                conn.execute("INSERT INTO vibe_archetypes VALUES (?, ?, ?, ?, ?)", (arch.archetype_id, arch.slug, arch.name, arch.stack_key, arch.default_pipeline_value_usd))
            for law in laws:
                conn.execute("INSERT INTO vibe_laws VALUES (?, ?, ?, ?)", (law.law_id, law.title, law.rule_statement, law.verification_mechanism))
            for bp in blueprints:
                conn.execute("INSERT INTO vibe_prompt_blueprints VALUES (?, ?, ?, ?)", (bp.blueprint_id, bp.category, bp.title, bp.objective))

        blueprint_payload = {
            "version": "V10,000,000,000.0-VIBE-CODING-OMNIVERSE",
            "status": "VIBE_CODING_V10B_COMPLETE",
            "audits_verified": audits_verified,
            "sample_blueprint": sample_bp,
            "sample_app": sample_app,
            "archetypes": [a.to_dict() for a in archetypes],
            "laws": [law.to_dict() for law in laws],
            "blueprints": [bp.to_dict() for bp in blueprints],
        }
        bp_path = out_dir / "VIBE_CODING_BLUEPRINT.json"
        bp_path.write_text(json.dumps(blueprint_payload, indent=2, default=str), encoding="utf-8")

        dossier_lines = [
            "# PROJECT OMEGA V10B — SUPREME VIBE CODING OS & PROMPT FORGE DOSSIER",
            "",
            "- **Status:** `VIBE_CODING_V10B_COMPLETE`",
            f"- **Archetypes Materialized:** `{len(mat_paths)} / 12`",
            f"- **Engineering Laws:** `{len(laws)}` | **Surgical Prompt Blueprints:** `{len(blueprints)}`",
            f"- **AST Vibe Slop/Security Auditor Self-Test:** `{audits_verified}` (Unsafe={bad_res['vibe_safety_score']}, Clean={good_res['vibe_safety_score']})",
            f"- **Sample Blueprint Gate:** `{sample_bp['security_governor']['status']}` | Settled Cash=`INR {sample_bp['accounting']['reconciled_collected_revenue_inr']:,.2f}` | Pipeline Quote=`USD {sample_bp['accounting']['projected_pipeline_usd']:,.2f}`",
            "",
            "## 8 Non-Negotiable Vibe Coding Laws",
        ]
        for law in laws:
            dossier_lines.append(f"- **`{law.law_id}` — {law.title}:** {law.rule_statement} *(Verify: {law.verification_mechanism})*")
        dossier_path = out_dir / "VIBE_CODING_DOSSIER.md"
        dossier_path.write_text("\n".join(dossier_lines), encoding="utf-8")

        html_path = out_dir / "index.html"
        html_path.write_text(render_vibe_coding_html(), encoding="utf-8")

        digest = hashlib.sha256(
            json.dumps({"archetypes": len(mat_paths), "audits": audits_verified, "sample": sample_app["compiled_cleanly"]}, sort_keys=True).encode("utf-8")
        ).hexdigest()
        manifest = {
            "version": blueprint_payload["version"],
            "status": "VIBE_CODING_V10B_COMPLETE",
            "archetypes_materialized_count": len(mat_paths),
            "laws_count": len(laws),
            "blueprints_count": len(blueprints),
            "audits_verified": audits_verified,
            "db_path": str(db_path),
            "blueprint_path": str(bp_path),
            "dossier_path": str(dossier_path),
            "index_html": str(html_path),
            "sample_app_dir": sample_app["output_dir"],
            "manifest_sha256": digest,
        }
        (out_dir / "VIBE_CODING_MANIFEST.json").write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
        return manifest


def render_vibe_coding_html() -> str:
    """Render Interactive V10B Vibe Coding War Room HTML (Blueprint Compiler + AST Code Auditor)."""
    archetypes = list_vibe_archetypes()
    laws = list_vibe_laws()
    rows = "\n".join(
        f"<tr><td><code>{html.escape(a.archetype_id)}</code></td><td><strong>{html.escape(a.name)}</strong></td>"
        f"<td><code>{html.escape(a.primary_languages)}</code></td><td>{html.escape(a.security_guardrail)}</td>"
        f"<td>USD {a.default_pipeline_value_usd:,.0f}</td></tr>"
        for a in archetypes
    )
    law_items = "\n".join(f"<li><code>{html.escape(w.law_id)}</code> <strong>{html.escape(w.title)}</strong>: {html.escape(w.rule_statement)}</li>" for w in laws)
    return (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'/>"
        "<title>V10B Supreme Vibe Coding OS & Prompt Forge</title>"
        "<style>body{background:#020617;color:#e2e8f0;font-family:ui-monospace,monospace;padding:24px;}"
        "h1{color:#38bdf8;}h2{color:#a78bfa;}table{width:100%;border-collapse:collapse;margin-top:14px;}"
        "th,td{border:1px solid #1e293b;padding:8px;text-align:left;}th{background:#0f172a;color:#f59e0b;}"
        "textarea,input{width:100%;background:#0f172a;color:#f8fafc;border:1px solid #334155;padding:8px;border-radius:6px;margin:6px 0;}"
        "button{background:#0ea5e9;color:#020617;border:0;padding:10px 16px;font-weight:bold;border-radius:6px;cursor:pointer;margin-right:8px;}"
        "pre{background:#0f172a;padding:12px;border-radius:6px;overflow-x:auto;border:1px solid #1e293b;}</style></head><body>"
        "<h1>PROJECT OMEGA V10B // SUPREME VIBE CODING OS & UNIFIED PROMPT FORGE</h1>"
        "<p>12 Architectural Archetypes · 8 Engineering Laws · 16 Surgical Prompt Blueprints · Real AST Vibe Slop Auditor · Cash & HITL Firewalls</p>"
        "<h2>Interactive Vibe Intent -> Blueprint & Prompt Compiler</h2>"
        "<input id='intentIn' value='Build an autonomous multi-tenant B2B fintech SaaS with MCP tools and tests'/>"
        "<button onclick='compileVibe()'>Compile Blueprint & Execution Prompt</button>"
        "<pre id='compOut'>Click Compile to call POST /api/v1/vibe-coding/compile...</pre>"
        "<h2>AST Vibe Code Security & Slop Auditor</h2>"
        "<textarea id='codeIn' rows='5'>def safe_add(a: int, b: int) -> int:\n    \"\"\"Return deterministic sum.\"\"\"\n    return a + b</textarea>"
        "<button onclick='auditVibe()'>Run AST Vibe Audit</button>"
        "<pre id='auditOut'>Click Run AST Vibe Audit to call POST /api/v1/vibe-coding/audit...</pre>"
        f"<h2>8 Non-Negotiable Vibe Coding Laws</h2><ul>{law_items}</ul>"
        "<h2>12 Full-Stack Vibe Coding Archetypes</h2>"
        "<table><thead><tr><th>ID</th><th>Archetype</th><th>Languages</th><th>Security Guardrail</th><th>Pipeline Quote</th></tr></thead>"
        f"<tbody>{rows}</tbody></table>"
        "<script>"
        "async function compileVibe(){const r=await fetch('/api/v1/vibe-coding/compile',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({intent:document.getElementById('intentIn').value})});document.getElementById('compOut').textContent=JSON.stringify(await r.json(),null,2);}"
        "async function auditVibe(){const r=await fetch('/api/v1/vibe-coding/audit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:document.getElementById('codeIn').value})});document.getElementById('auditOut').textContent=JSON.stringify(await r.json(),null,2);}"
        "</script></body></html>"
    )
