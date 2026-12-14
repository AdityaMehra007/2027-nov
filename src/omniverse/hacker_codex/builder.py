"""Build-Everything Engine for PROJECT OMEGA V4B Hacker, Developer & Open-Source Codex."""

from __future__ import annotations

import hashlib
import html
import json
import sqlite3
import subprocess
import sys
import time
from dataclasses import asdict
from pathlib import Path
from typing import Any

from omniverse.hacker_codex.inventory import (
    DEV_PROTOTYPES_4,
    HACKER_DEV_ARCHETYPES_12,
    REPO_ROOT,
    SCRATCH_BUILD_SYSTEMS_16,
    HackerDevUniverseInventory,
)


def render_hacker_codex_html(repo_root: Path | None = None) -> str:
    """Render interactive terminal cockpit HTML for V4B Hacker/Dev Codex."""
    snap = HackerDevUniverseInventory(repo_root=repo_root).collect_snapshot(sample_query="distributed")
    repo_rows = "".join(
        f"<tr><td><code>{html.escape(r['repo_id'])}</code></td>"
        f"<td>{html.escape(r['domain'])}</td>"
        f"<td>{'ACTIVE' if r['present_in_workspace'] else 'MISSING'}</td>"
        f"<td>{html.escape(r['highlight'])}</td></tr>"
        for r in snap["workspace_repos"]
    )
    scratch_rows = "".join(
        f"<li><strong>{html.escape(b.build_id)} {html.escape(b.name)}</strong> "
        f"<code>{html.escape(b.target_language)}</code> — {html.escape(b.core_algorithms)}</li>"
        for b in SCRATCH_BUILD_SYSTEMS_16
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>OMNIVERSE V4B HACKER & DEVELOPER CODEX</title>
<style>
  body {{ font-family: ui-monospace, Consolas, monospace; background: #070b12; color: #e2e8f0; margin: 0; padding: 24px; }}
  h1, h2 {{ color: #22d3ee; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin: 16px 0; }}
  .card {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 8px; padding: 14px; }}
  .val {{ font-size: 26px; font-weight: 700; color: #4ade80; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 12px; }}
  th, td {{ border: 1px solid #1e293b; padding: 8px; text-align: left; font-size: 13px; }}
  th {{ background: #111827; color: #38bdf8; }}
</style>
</head>
<body>
  <h1>PROJECT OMEGA V4,000,000,000.0 — HACKER, DEVELOPER &amp; OPEN-SOURCE CODEX</h1>
  <p>Guardrail Mode: <strong>{html.escape(snap['ethical_guardrail'])}</strong></p>
  <div class="grid">
    <div class="card"><div>Workspace Repos</div><div class="val">{snap['workspace_repos_count']}</div></div>
    <div class="card"><div>DevUniverse Nodes</div><div class="val">{snap['dev_universe_total_resources']:,}</div></div>
    <div class="card"><div>Scratch Systems</div><div class="val">{len(SCRATCH_BUILD_SYSTEMS_16)}</div></div>
    <div class="card"><div>Hacker Archetypes</div><div class="val">{len(HACKER_DEV_ARCHETYPES_12)}</div></div>
    <div class="card"><div>BYOX Benchmarks</div><div class="val">{len(snap['byox_benchmarks'])}</div></div>
  </div>
  <h2>Workspace Hacker &amp; Engineering Repositories</h2>
  <table><thead><tr><th>Repo</th><th>Domain</th><th>State</th><th>Scope</th></tr></thead><tbody>{repo_rows}</tbody></table>
  <h2>16 Build-Your-Own-X Systems Blueprints</h2>
  <ul>{scratch_rows}</ul>
</body>
</html>"""


class HackerDevBuildEverythingEngine:
    """Materializes SQLite Codex DB, Scratch Prototypes, Benchmarks, HTML & Manifest."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()
        self.inventory = HackerDevUniverseInventory(repo_root=self.repo_root)

    def _write_sqlite(self, db_path: Path, snap: dict[str, Any]) -> None:
        if db_path.exists():
            db_path.unlink()
        with sqlite3.connect(db_path) as conn:
            conn.execute(
                """
                CREATE TABLE repo_atlas (
                    repo_id TEXT PRIMARY KEY,
                    domain TEXT NOT NULL,
                    role TEXT NOT NULL,
                    present_in_workspace INTEGER NOT NULL,
                    highlight TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE scratch_builds (
                    build_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    domain TEXT NOT NULL,
                    target_language TEXT NOT NULL,
                    core_algorithms TEXT NOT NULL,
                    verification_invariant TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE dev_archetypes (
                    archetype_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    primary_stack TEXT NOT NULL,
                    systems_focus TEXT NOT NULL,
                    flagship_deliverable TEXT NOT NULL,
                    ethical_charter TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                "INSERT INTO repo_atlas VALUES (?, ?, ?, ?, ?)",
                [
                    (r["repo_id"], r["domain"], r["role"], int(r["present_in_workspace"]), r["highlight"])
                    for r in snap["workspace_repos"]
                ],
            )
            conn.executemany(
                "INSERT INTO scratch_builds VALUES (?, ?, ?, ?, ?, ?)",
                [
                    (b.build_id, b.name, b.domain, b.target_language, b.core_algorithms, b.verification_invariant)
                    for b in SCRATCH_BUILD_SYSTEMS_16
                ],
            )
            conn.executemany(
                "INSERT INTO dev_archetypes VALUES (?, ?, ?, ?, ?, ?)",
                [
                    (a.archetype_id, a.title, a.primary_stack, a.systems_focus, a.flagship_deliverable, a.ethical_charter)
                    for a in HACKER_DEV_ARCHETYPES_12
                ],
            )
            conn.commit()

    def _build_and_verify_prototypes(self, proto_dir: Path) -> list[dict[str, str]]:
        proto_dir.mkdir(parents=True, exist_ok=True)
        results: list[dict[str, str]] = []
        for fname, source in DEV_PROTOTYPES_4.items():
            fpath = proto_dir / fname
            fpath.write_text(source, encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(fpath)],
                capture_output=True,
                text=True,
                timeout=15,
                check=False,
            )
            if proc.returncode != 0 or "VERIFIED" not in proc.stdout:
                raise RuntimeError(f"Prototype {fname} verification failed: {proc.stderr}")
            results.append({"file": str(fpath), "stdout": proc.stdout.strip()})
        return results

    def build_everything(self, output_dir: Path | str = "hacker_codex_suite") -> dict[str, Any]:
        """Materialize full V4B Hacker/Developer Codex suite cleanly."""
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        snap = self.inventory.collect_snapshot(sample_query="distributed")

        db_path = out / "hacker_codex.db"
        self._write_sqlite(db_path, snap)

        proto_results = self._build_and_verify_prototypes(out / "prototypes")

        matrices_path = out / "HACKER_DEV_MATRICES.json"
        matrices_payload = {
            "snapshot": snap,
            "scratch_builds": [asdict(b) for b in SCRATCH_BUILD_SYSTEMS_16],
            "dev_archetypes": [asdict(a) for a in HACKER_DEV_ARCHETYPES_12],
            "prototype_runs": proto_results,
        }
        matrices_path.write_text(json.dumps(matrices_payload, indent=2), encoding="utf-8")

        md_path = out / "BYOX_BENCHMARKS_AND_SYSTEMS.md"
        bench_lines = [
            "# HACKER CODEX: BUILD-YOUR-OWN-X SYSTEMS & MEASURED BENCHMARKS",
            "",
            f"- **DevUniverse Indexed Resources:** `{snap['dev_universe_total_resources']:,}`",
            f"- **Active Workspace Repos:** `{snap['workspace_repos_count']}`",
            f"- **Ethical Guardrail:** `{snap['ethical_guardrail']}`",
            "",
            "## Measured BYOX Benchmarks",
            "",
            "| Benchmark | Total Ops | Ops/Sec | Mean Latency (ms) |",
            "|---|---:|---:|---:|",
        ]
        for b in snap["byox_benchmarks"]:
            mean_ms = b.get("latency_ms", {}).get("mean", 0.0)
            bench_lines.append(f"| {b['name']} | {b.get('total_ops', 0)} | {b.get('ops_per_sec', 0)} | {mean_ms} |")
        bench_lines.extend(["", "## Verified Executable Prototypes", ""])
        for p in proto_results:
            bench_lines.append(f"- `{Path(p['file']).name}` -> `{p['stdout']}`")
        md_path.write_text("\n".join(bench_lines) + "\n", encoding="utf-8")

        html_path = out / "index.html"
        html_path.write_text(render_hacker_codex_html(repo_root=self.repo_root), encoding="utf-8")

        core_manifest = {
            "status": "HACKER_CODEX_BUILD_EVERYTHING_COMPLETE",
            "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "output_dir": str(out),
            "db_path": str(db_path),
            "matrices_json": str(matrices_path),
            "benchmarks_md": str(md_path),
            "index_html": str(html_path),
            "workspace_repos_count": snap["workspace_repos_count"],
            "dev_universe_total_resources": snap["dev_universe_total_resources"],
            "scratch_systems_count": len(SCRATCH_BUILD_SYSTEMS_16),
            "archetypes_count": len(HACKER_DEV_ARCHETYPES_12),
            "prototypes_built": len(proto_results),
            "prototype_runs": proto_results,
        }
        digest = hashlib.sha256(json.dumps(core_manifest, sort_keys=True).encode("utf-8")).hexdigest()
        core_manifest["manifest_sha256"] = digest
        manifest_path = out / "HACKER_CODEX_MANIFEST.json"
        manifest_path.write_text(json.dumps(core_manifest, indent=2), encoding="utf-8")
        return core_manifest
