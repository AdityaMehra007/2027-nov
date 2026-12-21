"""Live Hacker, Open-Source Developer, Systems Kernel & Hyper-Pillar Corpus for OMEGA V17B."""

from __future__ import annotations

import os
import re
import time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]

_SKIP_DIRS = frozenset(
    {
        ".git",
        ".pytest_cache",
        ".ruff_cache",
        "__pycache__",
        "node_modules",
        "dist",
        "target",
        "build",
    }
)

_OFFENSIVE_INTENT_RE = re.compile(
    r"\b("
    r"ransomware|exploit\s*kit|malware|ddos|botnet|keylogger|backdoor|"
    r"phishing|credential\s+harvest|bruteforce|trojan|zero[\s-]?day\s+payload|"
    r"attack\s+external|steal\s+secrets"
    r")\b",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class DevCorpusEntry:
    """Catalog metadata for a workspace open-source hacker or developer repository."""

    corpus_id: str
    rel_path: str
    category: str
    role: str
    core_value: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ScratchKernelSpec:
    """In-repo from-scratch systems implementation kernel (BYOX runtime suite)."""

    kernel_id: str
    package_name: str
    rel_path: str
    domain: str
    algorithms: str
    entrypoint_symbol: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class HyperPillarSpec:
    """One of the 16 unified executable Hyper-Pillars spanning systems, AppSec, AI & wealth."""

    pillar_id: str
    name: str
    domain: str
    primary_engine: str
    verification_invariant: str
    hitl_gated: bool

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


WORKSPACE_DEV_CORPORA_22: tuple[DevCorpusEntry, ...] = (
    DevCorpusEntry("CORPUS-01", "build-your-own-x", "SYSTEMS_SCRATCH", "Recreate databases, OS kernels, Compilers, Git & Net stacks", "360+ scratch engineering guides"),
    DevCorpusEntry("CORPUS-02", "project-based-learning", "HANDS_ON_BUILDS", "Multi-language end-to-end systems build tutorials", "Practical full-stack build guides"),
    DevCorpusEntry("CORPUS-03", "system-design-primer", "DISTRIBUTED_SYSTEMS", "Scale-out architecture, sharding, CAP & OOD trade-offs", "Interview & production design blueprints"),
    DevCorpusEntry("CORPUS-04", "coding-interview-university", "CS_FUNDAMENTALS", "Algorithms, memory hierarchy, OS & complexity mastery", "Complete CS mastery study plan"),
    DevCorpusEntry("CORPUS-05", "developer-roadmap", "TECH_ROADMAPS", "Interactive career/role skill graphs across every stack", "96+ developer & security roadmaps"),
    DevCorpusEntry("CORPUS-06", "freeCodeCamp", "CURRICULUM", "Open full-stack & scientific computing curriculum", "Certifications & hands-on challenges"),
    DevCorpusEntry("CORPUS-07", "free-programming-books", "OPEN_LIBRARY", "Curated open books, courses & reference cheatsheets", "Multilingual software reference catalog"),
    DevCorpusEntry("CORPUS-08", "public-apis", "API_ECOSYSTEM", "Categorized global REST/GraphQL endpoints index", "2,000+ public API integration specs"),
    DevCorpusEntry("CORPUS-09", "awesome", "META_LISTS", "Curated high-signal hacker lists across CS & security", "Meta-directory of vetted tools"),
    DevCorpusEntry("CORPUS-10", "awesome-python", "PYTHON_STACK", "Curated async web, data, CLI & security Python tools", "Production Python ecosystem index"),
    DevCorpusEntry("CORPUS-11", "awesome-selfhosted", "SOVEREIGN_INFRA", "Self-hostable open alternatives for cloud platforms", "Zero-lock-in sovereign infrastructure"),
    DevCorpusEntry("CORPUS-12", "996.ICU", "LABOR_ETHICS", "Engineer health rights & Anti-996 ethical licensing", "Sustainable engineering governance"),
    DevCorpusEntry("CORPUS-13", "openclaw", "AGENT_DAEMON", "Multi-channel autonomous agent runtime & skills", "52+ agent skills & channel adapters"),
    DevCorpusEntry("CORPUS-14", "OpenDots", "COWORKER_OS", "Computer-use spaces & coworker agent infrastructure", "Workspace dot orchestration server"),
    DevCorpusEntry("CORPUS-15", "OmniRoute", "LLM_GATEWAY", "Multi-provider LLM routing, cooldowns & cost defense", "Circuit-breaking AI inference gateway"),
    DevCorpusEntry("CORPUS-16", "infisical", "SECRETS_APPSEC", "Zero-trust secrets management & rotation platform", "End-to-end encrypted secrets hygiene"),
    DevCorpusEntry("CORPUS-17", "superpowers", "AGENT_HARNESS", "TDD, systematic debugging & subagent workflow discipline", "Deterministic agent coding methodology"),
    DevCorpusEntry("CORPUS-18", "omni-titan-master-monorepo", "RUST_REACT_K8S", "100-microservice Axum, gRPC, K8s & Vite UI forge", "Full polyglot production monorepo"),
    DevCorpusEntry("CORPUS-19", "polyglot", "MULTI_LANGUAGE", "Cross-language reference implementations & parity suites", "C, C++, Go, Rust, Zig, TS & Python parity"),
    DevCorpusEntry("CORPUS-20", "aether-omni-os", "RESILIENCE_OS", "Geospatial hazard SAR & 15-engine resilience runtime", "WGS84 civic resilience & defense grid"),
    DevCorpusEntry("CORPUS-21", "packages/omega-mcp", "MCP_SDK", "Standalone JSON-RPC 2.0 MCP server & tool bridge", "Unified Antigravity & external MCP SDK"),
    DevCorpusEntry("CORPUS-22", "src", "OMNIVERSE_CORE", "Dual-core OMEGA V1B..V17B Python & Rust platform", "All engines, routers, MCP & CLI runners"),
)

PY_SCRATCH_KERNELS_9: tuple[ScratchKernelSpec, ...] = (
    ScratchKernelSpec("KERN-01", "pydb", "src/pydb", "STORAGE_SQL", "Paged 4KB storage, TableSchema & SQL parser/engine", "pydb.engine.DatabaseEngine"),
    ScratchKernelSpec("KERN-02", "pygit", "src/pygit", "VERSION_CONTROL", "Content-addressed Blob/Tree/Commit DAG & SHA-1 objects", "pygit.commands.cmd_init"),
    ScratchKernelSpec("KERN-03", "pyredis", "src/pyredis", "IN_MEMORY_KV", "RESP2 event loop, DataStore & passive/active TTL eviction", "pyredis.store.DataStore"),
    ScratchKernelSpec("KERN-04", "pyshell", "src/pyshell", "POSIX_SHELL", "Pipeline tokenizer, redirections & process job execution", "pyshell.executor.ShellExecutor"),
    ScratchKernelSpec("KERN-05", "pybittorrent", "src/pybittorrent", "P2P_PROTOCOL", "Bencode serializer & deterministic SHA-1 piece metainfo", "pybittorrent.metainfo.decode_bencode"),
    ScratchKernelSpec("KERN-06", "pysearch", "src/pysearch", "BM25_SEARCH", "Tokenization, inverted index & relevance ranking", "pysearch.tokenizer"),
    ScratchKernelSpec("KERN-07", "pytransformer", "src/pytransformer", "ML_ATTENTION", "BPE tokenization & causal self-attention tensor math", "pytransformer.tokenizer"),
    ScratchKernelSpec("KERN-08", "pyweb", "src/pyweb", "HTTP_PROXY", "Async HTTP framing, static/router dispatch & defense headers", "pyweb.server"),
    ScratchKernelSpec("KERN-09", "pycontrolplane", "src/pycontrolplane", "AI_GATEWAY", "OmniRoute latency/cost routing, token compressor & guardrails", "pycontrolplane.ai_gateway.omniroute_engine"),
)

HYPER_PILLARS_16: tuple[HyperPillarSpec, ...] = (
    HyperPillarSpec("HP-01", "From-Scratch Systems Kernels Lab", "SYSTEMS", "pydb + pygit + pyredis + src/py*", "Live roundtrip verified across Paged SQL, Git DAG & TTL KV", False),
    HyperPillarSpec("HP-02", "Polyglot 25-Language Registry & Parity", "POLYGLOT", "PolyglotToolchain + PolyglotBuildEngine", "All 25 coding languages inventoried cleanly with zero-leak parity", False),
    HyperPillarSpec("HP-03", "Defensive Hacker, Merkle SBOM, AST & SQL Firewall", "APPSEC", "ITWorldGuardianEngine + VibeCodingEngine + VerifiedSQL", "1-byte Merkle+HMAC tamper detection + AST SQLi/eval block", False),
    HyperPillarSpec("HP-04", "AI Gateway, 25 AgentOS, 8 Swarm & 87+ MCP Mesh", "AGENT_OS", "OmniverseMCPServer + OmegaAgentOS + OmniRoute", "Full MCP tool parity and 25-agent role registry online", False),
    HyperPillarSpec("HP-05", "C++23 RTOS, OpenQASM 3.0 & SystemVerilog Verification", "HARDWARE", "verify_cpp23_rtos_headers", "MISRA-C++ zero-heap checks & structural verification green", False),
    HyperPillarSpec("HP-06", "24/7 WAL Hash-Chain, Circuit Breaker & DLQ Replay", "PERPETUAL_OPS", "Perpetual365Engine", "CLOSED->OPEN->HALF_OPEN recovery with dlq_unresolved == 0", False),
    HyperPillarSpec("HP-07", "Deep Open-Source Dev & CS Corpus Census", "DEV_CORPUS", "scan_hacker_dev_corpus", "Honest verified file/byte scan across 22 workspace repos", False),
    HyperPillarSpec("HP-08", "Vibe Coding 12-Archetype & Blueprint Factory", "VIBE_CODING", "VibeCodingEngine", "Zero unguarded eval/SQLi findings in clean vibe blueprints", False),
    HyperPillarSpec("HP-09", "Top-100 Universities Flagship Research Kernels", "UNIVERSITY", "UniversityBusinessEngine", "All 7 MIT/Stanford/Harvard/Oxford/ETH/Wharton/IISc kernels green", False),
    HyperPillarSpec("HP-10", "AGI/ASI Skills & 124+ Global Career JD Forge", "CAREER_AI", "AgiAsiEngine", "124+ role tracks mapped with SecurityGovernor corrigibility", False),
    HyperPillarSpec("HP-11", "Daily Treasury & 11-Level Profit Ladder (₹1–₹1L/day)", "TREASURY", "DailyTreasuryOutcomesEngine + DailyProfitCalculator", "Reconciled Collected Revenue == INR 0.00 isolated from sandbox/pipeline", True),
    HyperPillarSpec("HP-12", "Global Market Influence, FX & GST-LUT ROI Engine", "MARKETS", "MarketValueEngine", "Pipeline quotes separated cleanly from settled revenue", True),
    HyperPillarSpec("HP-13", "1,000-QA FTS5 Knowledge Bank & 100 Workflow DAGs", "WORKFLOWS", "QAWorkflowAutomationOS", "100/100 workflows pass with dlq_count == 0 under HITL", True),
    HyperPillarSpec("HP-14", "Cosmos-300, Omega-100 & Megacorp-1000 Governance", "APEX_CORES", "Cosmos300 + Omega100 + SovereignMegacorpOS", "300/300 Cosmos + 100/100 Omega + 1,000 indexed enterprises", True),
    HyperPillarSpec("HP-15", "12-Layer Perpetual 365 Architecture Control Plane", "PERPETUAL_L11", "Perpetual365Engine.get_overview", "All 12 layers L00..L11 & 7 continuous cadences verified", False),
    HyperPillarSpec("HP-16", "17-Crown Lineage, Ethical Boundary & HITL Firewall", "SECURITY_HITL", "SupremeMetaV15BEngine + SecurityGovernor", "Authorized defensive scope + PendingActionsQueue GATED_PENDING_APPROVAL", True),
)

_SCAN_CACHE: dict[tuple[str, int], dict[str, Any]] = {}


def evaluate_ethical_guard(action_intent: str) -> dict[str, Any]:
    """Fail closed on malware, ransomware, DDoS, or unauthorized exploitation intents."""
    text = (action_intent or "").strip()
    match = _OFFENSIVE_INTENT_RE.search(text)
    if match:
        return {
            "action_intent": text,
            "allowed": False,
            "status": "BLOCKED_ETHICAL_BOUNDARY",
            "matched_rule": match.group(1),
            "reason": "Unauthorized malware, exploitation, credential theft, or cyberattack intents are strictly blocked.",
        }
    return {
        "action_intent": text,
        "allowed": True,
        "status": "AUTHORIZED_DEFENSIVE_LAB_ONLY",
        "matched_rule": None,
        "reason": "Permitted defensive AppSec, cryptography, from-scratch systems build, or OMNIVERSE engineering task.",
    }


def _count_files_bounded(
    directory: Path,
    *,
    max_files: int,
    max_dirs: int = 25,
    max_seconds: float = 0.75,
) -> tuple[int, int, bool]:
    """Count regular files and bytes using bounded BFS os.scandir with time/dir caps."""
    if not directory.is_dir():
        return 0, 0, False

    files = 0
    total_bytes = 0
    dirs_visited = 0
    deadline = time.monotonic() + max_seconds
    queue: deque[str] = deque([str(directory)])
    while queue:
        if dirs_visited >= max_dirs or (dirs_visited >= 1 and time.monotonic() >= deadline):
            return files, total_bytes, True
        current = queue.popleft()
        dirs_visited += 1
        try:
            with os.scandir(current) as entries:
                for entry in entries:
                    if entry.is_dir(follow_symlinks=False):
                        if entry.name not in _SKIP_DIRS and len(queue) < max_dirs:
                            queue.append(entry.path)
                    elif entry.is_file(follow_symlinks=False):
                        files += 1
                        try:
                            total_bytes += entry.stat(follow_symlinks=False).st_size
                        except OSError:
                            pass
                        if files >= max_files:
                            return files, total_bytes, True
        except OSError:
            continue
    return files, total_bytes, False


def _scan_single_corpus(
    item: DevCorpusEntry,
    *,
    root: Path,
    max_files: int,
    max_dirs: int,
) -> dict[str, Any]:
    target = root / item.rel_path
    exists = target.is_dir()
    if exists:
        f_count, b_count, capped = _count_files_bounded(
            target,
            max_files=max_files,
            max_dirs=max_dirs,
        )
    else:
        f_count, b_count, capped = 0, 0, False
    row = item.to_dict()
    row.update(
        {
            "exists": exists,
            "status": "VERIFIED_ON_DISK" if exists else "MISSING",
            "scanned_files": f_count,
            "scanned_bytes": b_count,
            "scan_capped": capped,
        }
    )
    return row


def scan_hacker_dev_corpus(
    repo_root: Path | None = None,
    *,
    max_files_per_repo: int = 400,
    max_dirs_per_repo: int = 25,
    use_cache: bool = True,
) -> dict[str, Any]:
    """Measure live workspace corpora and src/py* scratch kernels cleanly on disk."""
    root = (repo_root or REPO_ROOT).resolve()
    cache_key = (str(root), int(max_files_per_repo))
    if use_cache and cache_key in _SCAN_CACHE:
        return _SCAN_CACHE[cache_key]

    with ThreadPoolExecutor(max_workers=6) as pool:
        repo_rows = list(
            pool.map(
                lambda item: _scan_single_corpus(
                    item,
                    root=root,
                    max_files=max_files_per_repo,
                    max_dirs=max_dirs_per_repo,
                ),
                WORKSPACE_DEV_CORPORA_22,
            )
        )

    repos_present = sum(1 for row in repo_rows if row["exists"])
    total_files = sum(int(row["scanned_files"]) for row in repo_rows)
    total_bytes = sum(int(row["scanned_bytes"]) for row in repo_rows)

    kernel_rows: list[dict[str, Any]] = []
    kernels_present = 0
    for kern in PY_SCRATCH_KERNELS_9:
        k_dir = root / kern.rel_path
        exists = k_dir.is_dir()
        py_files = sorted(p.name for p in k_dir.glob("*.py")) if exists else []
        if exists and py_files:
            kernels_present += 1
        k_row = kern.to_dict()
        k_row.update(
            {
                "exists": exists,
                "module_count": len(py_files),
                "modules": py_files[:12],
                "status": "VERIFIED_ON_DISK" if exists else "MISSING",
            }
        )
        kernel_rows.append(k_row)

    result: dict[str, Any] = {
        "ethical_boundary": "AUTHORIZED_DEFENSIVE_LAB_ONLY",
        "totals": {
            "repos_cataloged": len(WORKSPACE_DEV_CORPORA_22),
            "repos_present": repos_present,
            "scratch_kernels_count": len(PY_SCRATCH_KERNELS_9),
            "scratch_kernels_present": kernels_present,
            "hyper_pillars_count": len(HYPER_PILLARS_16),
            "total_scanned_files": total_files,
            "total_scanned_bytes": total_bytes,
        },
        "corpora_22": repo_rows,
        "scratch_kernels_9": kernel_rows,
        "hyper_pillars_16": [hp.to_dict() for hp in HYPER_PILLARS_16],
    }
    _SCAN_CACHE[cache_key] = result
    return result


__all__ = [
    "HYPER_PILLARS_16",
    "PY_SCRATCH_KERNELS_9",
    "WORKSPACE_DEV_CORPORA_22",
    "DevCorpusEntry",
    "HyperPillarSpec",
    "ScratchKernelSpec",
    "evaluate_ethical_guard",
    "scan_hacker_dev_corpus",
]
