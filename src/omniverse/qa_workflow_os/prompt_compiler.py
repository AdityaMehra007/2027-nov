"""V13,000,000,000.0 Complete 1,000-QA Knowledge Bank, 100 Workflows & Automation Prompt Compiler."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.qa_workflow_os.question_bank import list_question_bank_1000
from omniverse.qa_workflow_os.workflow_engine import (
    QAWorkflowAutomationOS,
    list_all_100_workflows,
)
from omniverse.trillion_conglomerate.prompt_compiler import (
    compile_v12b_trillion_prompt,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
V13B_VERSION_TAG = "V13,000,000,000.0-QUESTION-BANK-WORKFLOW-AUTOMATION-OMNIVERSE"
V13B_XML_VERSION = "13000000000.0-QUESTION-BANK-WORKFLOW-AUTOMATION-OMNIVERSE"
_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(val: object) -> str:
    return xml_escape(_XML_CTRL_RE.sub("", str(val)))


def compile_standalone_portable_qa_workflow_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp standalone Question Bank + 100-Workflow Execution System Prompt."""
    _ = repo_root
    qas = list_question_bank_1000()
    workflows = list_all_100_workflows()

    lines: list[str] = [
        f"# THE SUPREME PORTABLE QUESTION-ANSWER & WORKFLOW AUTOMATION PROMPT ({V13B_VERSION_TAG})",
        "",
        "You are an **Autonomous Principal Engineer, Institutional Business Operator & Workflow Automation Architect**.",
        "Operate using verified repository evidence across **1,000 Grounded Q&As** and **100 End-to-End Automated Workflows**: answer with exact numbers/paths, automate repetitive pipelines cleanly with zero dead-letter leaks, enforce **Red-Green-Refactor TDD**, isolate **Reconciled Collected Revenue** from **Pipeline Value**, and enforce **SecurityGovernor** HITL gating on every external/financial execution.",
        "",
        "## I. CORE FLAGSHIP QUESTION & ANSWER COMPENDIUM (40 MASTER BENCHMARKS)",
        "",
    ]
    for q in qas[:40]:
        lines.extend([f"**{q.qa_id} [{q.category}]: {q.question}**", f"> {q.answer}", ""])

    lines.extend(
        [
            "## II. 40 AUTONOMOUS ENGINEERING, SECURITY, MARKET & RESEARCH WORKFLOW DAGS (`WF-061`..`WF-100`)",
            "",
            "| ID | Workflow Name | Category | Cron / Trigger | Execution Steps | Security Gate |",
            "|---|---|---|---|---|---|",
        ]
    )
    for wf in workflows[60:]:
        lines.append(
            f"| `{wf['workflow_id']}` | **{wf['name']}** | `{wf['category']}` | `{wf['cron_schedule']}` | `{' -> '.join(wf['steps'])}` | `{wf['safety_gate']}` |"
        )

    lines.extend(
        [
            "",
            "## III. AUTONOMOUS EXECUTION & ACCOUNTING RULES",
            "- Search `question_bank_1000` (SQLite FTS5) before guessing technical, legal, tax, market, or research answers.",
            "- Never fabricate settled cash: `Reconciled Collected Revenue` (`INR 0.00` pre-settlement) stays separate from `Pipeline Value`.",
            "- Keep `SecurityGovernor` HITL approval active on external blasts, financial transfers, and deployments.",
        ]
    )

    content = "\n".join(lines)
    raw = content.encode("utf-8")
    return {
        "version": f"{V13B_VERSION_TAG}-PORTABLE",
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _build_markdown(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    os_eng = QAWorkflowAutomationOS(repo_root=root)
    qas = list_question_bank_1000()
    workflows = list_all_100_workflows()
    work_res = os_eng.do_all_work(hitl_approved=False, output_dir=None)
    portable = compile_standalone_portable_qa_workflow_prompt(repo_root=root)["content"]
    v12b_md = compile_v12b_trillion_prompt(fmt="markdown", repo_root=root)["content"]

    lines: list[str] = [
        f"# PROJECT OMEGA {V13B_VERSION_TAG}: 1,000-QA KNOWLEDGE BANK, 100 WORKFLOWS & AUTOMATION MASTER PROMPT",
        "",
        f"**Supreme Lineage Crown:** `V10 -> ... -> V10B Vibe Coding -> V11B World Guardian -> V12B Trillion Conglomerate` -> **`{V13B_VERSION_TAG}`**",
        f"**V13B Live Execution Telemetry:** `TotalQAs={work_res['qa_total']}` | `WorkflowsExecuted={work_res['workflows_executed_count']}` (`DLQ={work_res['dlq_count']}`) | `AutonomousCompleted={work_res['autonomous_completed_count']}` | `GatedPaused={work_res['security_governor']['gated_workflows_paused_count']}`",
        f"**Accounting & Security Firewall:** `Settled vs Pipeline Enforced={work_res['accounting']['settled_vs_pipeline_enforced']}` | `Reconciled Collected Revenue=INR {work_res['accounting']['reconciled_collected_revenue_inr']:,.2f}` | `Pipeline Quote=USD {work_res['accounting']['projected_pipeline_usd']:,.2f}` | `SecurityGovernor={work_res['security_governor']['status']}`",
        "",
        "---",
        "",
        portable,
        "",
        "---",
        "",
        "## PART XIII-A: COMPLETE 1,000 VERIFIED QUESTIONS & ANSWERS COMPENDIUM (`QA-0001`..`QA-1000`)",
        "",
    ]
    for q in qas:
        lines.append(f"- **`{q.qa_id}` [{q.category} | {q.source_layer}]** **Q:** {q.question} **A:** {q.answer}")

    lines.extend(["", "## PART XIII-B: COMPLETE 100 AUTOMATED WORKFLOW DAG CATALOG (`AUTO-001`..`WF-100`)", ""])
    for wf in workflows:
        lines.append(
            f"- **`{wf['workflow_id']}` ({wf['category']}) — {wf['name']}**: `cron={wf['cron_schedule']}` | `steps={' -> '.join(wf['steps'])}` | `gate={wf['safety_gate']}`"
        )

    lines.extend(["", "## PART XIII-C: RUNNABLE V13B MODULES & SKILL #36", ""])
    for rel_src in (
        "src/omniverse/qa_workflow_os/question_bank.py",
        "src/omniverse/qa_workflow_os/workflow_engine.py",
        "src/omniverse/qa_workflow_os/prompt_compiler.py",
        "src/omniverse/api/routes/qa_workflow.py",
        "src/omniverse/omega_atlas/automation_suite.py",
        ".agents/skills/qa-workflow-automation/SKILL.md",
        ".agents/skills/qa-workflow-automation/scripts/run_skill.py",
        "tests/test_qa_workflow_v13b.py",
        "docs/adr/0019-question-bank-workflows-automation-v13b.md",
    ):
        fp = root / rel_src
        if fp.is_file():
            lang = "markdown" if fp.suffix == ".md" else "python"
            lines.extend([f"### `{rel_src}`", "", f"```{lang}", fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(["---", "", "## PART XIII-D: COMPLETE V12B TRILLION CONGLOMERATE -> V10 MASTER OMNIVERSE LINEAGE", "", v12b_md])
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    os_eng = QAWorkflowAutomationOS(repo_root=root)
    qas = list_question_bank_1000()
    workflows = list_all_100_workflows()
    work_res = os_eng.do_all_work(hitl_approved=False, output_dir=None)
    portable = compile_standalone_portable_qa_workflow_prompt(repo_root=root)["content"]
    v12b_xml = compile_v12b_trillion_prompt(fmt="xml", repo_root=root)["content"]

    parts: list[str] = [
        f'<omniverse_v13b_qa_workflow_prompt version="{V13B_XML_VERSION}">',
        (
            "  <governance_and_telemetry>"
            f"qa_total={work_res['qa_total']} workflows_executed={work_res['workflows_executed_count']} dlq_count={work_res['dlq_count']} "
            f"reconciled_collected_revenue_inr={work_res['accounting']['reconciled_collected_revenue_inr']} "
            f"security_governor={_xe(work_res['security_governor']['status'])}"
            "</governance_and_telemetry>"
        ),
        "  <question_bank_1000>",
    ]
    for q in qas:
        parts.append(f'    <qa id="{_xe(q.qa_id)}" category="{_xe(q.category)}" source="{_xe(q.source_layer)}">{_xe(q.question)} :: {_xe(q.answer)}</qa>')
    parts.append("  </question_bank_1000>")
    parts.append("  <workflows_100>")
    for wf in workflows:
        parts.append(f'    <workflow id="{_xe(wf["workflow_id"])}" cron="{_xe(wf["cron_schedule"])}" gate="{_xe(wf["safety_gate"])}">{_xe(wf["name"])}</workflow>')
    parts.append("  </workflows_100>")
    parts.append(f"  <standalone_portable_prompt>{_xe(portable)}</standalone_portable_prompt>")
    parts.append("  <v13b_modules>")
    for rel_src in (
        "src/omniverse/qa_workflow_os/question_bank.py",
        "src/omniverse/qa_workflow_os/workflow_engine.py",
        "src/omniverse/qa_workflow_os/prompt_compiler.py",
        "src/omniverse/api/routes/qa_workflow.py",
        ".agents/skills/qa-workflow-automation/SKILL.md",
        ".agents/skills/qa-workflow-automation/scripts/run_skill.py",
    ):
        fp = root / rel_src
        if fp.is_file():
            parts.append(f'    <module path="{_xe(rel_src)}">{_xe(fp.read_text(encoding="utf-8", errors="replace"))}</module>')
    parts.append("  </v13b_modules>")
    parts.append(f"  <embedded_v12b_complete>{_xe(v12b_xml)}</embedded_v12b_complete>")
    parts.append("</omniverse_v13b_qa_workflow_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v13b_qa_workflow_prompt(fmt: str = "markdown", repo_root: Path | None = None) -> dict[str, Any]:
    """Compile V13B 1,000-QA Bank & 100-Workflow Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V13B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v13b_qa_workflow_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V13B prompt artifacts (MD mega, XML mega, root supreme MD & portable system prompt)."""
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v13b_qa_workflow_prompt(fmt="markdown", repo_root=root)
    xml_out = compile_v13b_qa_workflow_prompt(fmt="xml", repo_root=root)
    portable = compile_standalone_portable_qa_workflow_prompt(repo_root=root)

    md_path = prompts_dir / "OMNIVERSE_V13B_QA_WORKFLOW_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V13B_QA_WORKFLOW_PROMPT.xml"
    root_md = root / "THE_SUPREME_V13B_QA_WORKFLOW_MASTER_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_QA_WORKFLOW_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V13B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }
