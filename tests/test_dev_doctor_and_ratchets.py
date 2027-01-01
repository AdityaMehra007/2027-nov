"""Tests for dev_doctor.py and scripts/ci/check_ratchets.py."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(rel: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_dev_doctor_reports_healthy_workspace(tmp_path: Path) -> None:
    doc = _load("scripts/dev_doctor.py", "dev_doctor")
    (tmp_path / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    report = doc.run_doctor(tmp_path)
    assert report["healthy"] is True
    assert report["disk_free_gb"] >= 0
    assert report["key_files"]["AGENTS.md"] is True
    assert report["key_files"]["Makefile"] is False


def test_ratchets_catch_broken_links_flaky_sleep_silent_except_and_size(tmp_path: Path) -> None:
    rat = _load("scripts/ci/check_ratchets.py", "check_ratchets")
    md = tmp_path / "README.md"
    (tmp_path / "exists.md").write_text("ok", encoding="utf-8")
    md.write_text(
        "[ok](exists.md) [ext](https://example.com) [anchor](#top) [bad](missing.md)\n",
        encoding="utf-8",
    )
    bad_test = tmp_path / "test_bad.py"
    sleep_call = "time." + "sleep(0.1)"
    bad_test.write_text(f"import time\ndef test_x():\n    {sleep_call}\n", encoding="utf-8")
    bad_py = tmp_path / "bad.py"
    bad_py.write_text("try:\n    x = 1\nexcept Exception:\n    pass\n", encoding="utf-8")
    big_py = tmp_path / "big.py"
    big_py.write_text("\n".join(f"x_{i} = {i}" for i in range(12)), encoding="utf-8")

    assert len(rat.check_local_markdown_links(tmp_path, [md])) == 1
    assert len(rat.check_flaky_test_patterns([bad_test])) == 1
    assert len(rat.check_silent_except_pass([bad_py])) == 1
    assert len(rat.check_max_lines([big_py], max_lines=10)) == 1
