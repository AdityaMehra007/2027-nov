"""12-Layer 24/7/365 Perpetual Architecture, 7 Multi-Horizon Cadences & Deploy Templates (ADR-0022 / V16B)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class PerpetualLayerSpec:
    """One architectural layer (L00..L11) in the 24/7/365 Perpetual OMNIVERSE OS."""

    layer_id: str
    rank: int
    name: str
    domain: str
    primary_module: str
    health_probe: str
    resilience_mechanism: str
    failover_protocol: str
    sla_target: str
    hitl_gated: bool
    script_slug: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class CadenceSpec:
    """Multi-horizon execution cadence spanning 60-second heartbeats to 365-day annual compaction."""

    cadence_id: str
    interval_seconds: int
    label: str
    annual_runs_target: int
    layer_ids: tuple[str, ...]
    description: str
    requires_hitl_for_live_transfer: bool

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class InfraTemplateSpec:
    """Cross-platform 24/7/365 process supervisor & container deployment template."""

    template_id: str
    filename: str
    platform: str
    restart_policy: str
    description: str
    content: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


PERPETUAL_LAYERS_12: tuple[PerpetualLayerSpec, ...] = (
    PerpetualLayerSpec(
        layer_id="L00",
        rank=0,
        name="Hardware, RTOS & Process Watchdog Layer",
        domain="INFRASTRUCTURE_PHYSICS",
        primary_module="omniverse.operations.health",
        health_probe="shutil.disk_usage >= 1.0 GiB + RSS ceiling + signal SIGINT/SIGTERM trap",
        resilience_mechanism="Exponential jittered backoff supervisor & graceful drain",
        failover_protocol="Pause non-critical writes if free disk < 1 GiB; alert operator",
        sla_target="99.99% supervisor liveness across host restarts",
        hitl_gated=False,
        script_slug="hardware_process_watchdog",
    ),
    PerpetualLayerSpec(
        layer_id="L01",
        rank=1,
        name="Durable Persistence & SQLite WAL Hash-Chain Layer",
        domain="STORAGE_LEDGER",
        primary_module="omniverse.perpetual_365.engine",
        health_probe="PRAGMA journal_mode=WAL + SHA-256 prev_hash/row_hash integrity walk",
        resilience_mechanism="Deterministic contextlib.closing handles + bounded 365-day WAL checkpoint",
        failover_protocol="Roll back uncommitted tx cleanly and verify chain continuity before resume",
        sla_target="Zero silent partial writes or corrupted checkpoints across 365 days",
        hitl_gated=False,
        script_slug="wal_hash_chain_persistence",
    ),
    PerpetualLayerSpec(
        layer_id="L02",
        rank=2,
        name="Polyglot Native Compute Kernels Layer",
        domain="SYSTEMS_RUNTIME",
        primary_module="omniverse.polyglot.polyglot_engine",
        health_probe="Rust aether_core/planetary_node, Go omniverse_go_engine & WASM parity check",
        resilience_mechanism="Compiled binary artifacts + Python deterministic fallback parity",
        failover_protocol="Route to verified native wheel or pure-Python parity kernel on binary drift",
        sla_target="Cross-language settled-cash parity == 100%",
        hitl_gated=False,
        script_slug="polyglot_native_compute",
    ),
    PerpetualLayerSpec(
        layer_id="L03",
        rank=3,
        name="SecurityGovernor, AST SQL Firewall & Circuit-Breaker Layer",
        domain="APPSEC_GOVERNANCE",
        primary_module="omniverse.omega_atlas.security",
        health_probe="10/10 SQLi blocked + CLOSED->OPEN->HALF_OPEN->CLOSED breaker verification",
        resilience_mechanism="5x consecutive failure trip + PendingActionsQueue HITL firewall",
        failover_protocol="Trip circuit OPEN cleanly, isolate UNTRUSTED_DATA, block external execution",
        sla_target="Zero unapproved transfers, blasts, or AST SQL bypasses",
        hitl_gated=True,
        script_slug="security_governor_circuit_breaker",
    ),
    PerpetualLayerSpec(
        layer_id="L04",
        rank=4,
        name="Idempotent Crash Recovery & Dead-Letter Queue (DLQ) Layer",
        domain="DISTRIBUTED_RELIABILITY",
        primary_module="omniverse.omega_atlas.durable_kernel",
        health_probe="Step checkpoint resume reexecuted_steps == 0 + DLQ pending count == 0",
        resilience_mechanism="Deterministic replay keys with bounded retry & HMAC audit signing",
        failover_protocol="Enqueue transient fault to DLQ -> idempotent replay -> mark RECOVERED",
        sla_target="Zero dropped workflows across 8,760 hourly cycles/year",
        hitl_gated=False,
        script_slug="dlq_crash_recovery",
    ),
    PerpetualLayerSpec(
        layer_id="L05",
        rank=5,
        name="Multi-Cadence 24/7/365 Perpetual Scheduler Layer",
        domain="ORCHESTRATION_CALENDAR",
        primary_module="omniverse.perpetual_365.engine",
        health_probe="Persistent cadence lease timestamps across 60s -> 365-day horizons",
        resilience_mechanism="Durable due-window calculation surviving mid-year downtime & restarts",
        failover_protocol="Execute missed highest-priority health/audit tick cleanly without storming",
        sla_target="365/365 daily & 52/52 weekly cadences accounted for annually",
        hitl_gated=False,
        script_slug="perpetual_365_scheduler",
    ),
    PerpetualLayerSpec(
        layer_id="L06",
        rank=6,
        name="Citation Knowledge, FTS5 & Memory Fabric Layer",
        domain="KNOWLEDGE_RETRIEVAL",
        primary_module="omniverse.qa_workflow_os.workflow_engine",
        health_probe="DevUniverse 44,976 nodes + 1,000-QA FTS5 BM25 + HybridRAG ground check",
        resilience_mechanism="Read-only FTS5 indexes with prompt-injection strip tags",
        failover_protocol="Drop retrieved snippet and abstain when confidence < threshold",
        sla_target="Sub-10ms BM25 lookup with zero citation hallucinations",
        hitl_gated=False,
        script_slug="knowledge_memory_fabric",
    ),
    PerpetualLayerSpec(
        layer_id="L07",
        rank=7,
        name="Multi-AgentOS, Swarm & OmniRoute Inference Layer",
        domain="AGENT_INTELLIGENCE",
        primary_module="omniverse.agents.unified_stack",
        health_probe="25 least-privilege OmegaAgentOS roles + 8 Swarm + OmniRoute token budget cap",
        resilience_mechanism="Strict least-privilege role firewall & cheap-model-first tier routing",
        failover_protocol="Fallback to smaller local/cached model when cloud quota or budget saturates",
        sla_target="Inference COGS <= 8% of software revenue floor",
        hitl_gated=True,
        script_slug="multi_agent_omniroute",
    ),
    PerpetualLayerSpec(
        layer_id="L08",
        rank=8,
        name="Continuous Self-Healing QA, AST Auditor & Merkle SBOM Layer",
        domain="QUALITY_ASSURANCE",
        primary_module="omniverse.it_world_guardian.engine",
        health_probe="Golden 100 Eval pass >= 99% + Vibe AST slop == 0 + Merkle SBOM 100%",
        resilience_mechanism="Red-Green automated checks & tamper-evident artifact hashes",
        failover_protocol="Halt release promotion automatically on test regression or hash mismatch",
        sla_target="Zero unverified mutations promoted to release artifacts",
        hitl_gated=False,
        script_slug="self_healing_qa_sbom",
    ),
    PerpetualLayerSpec(
        layer_id="L09",
        rank=9,
        name="Global Incomes, Outcomes & Double-Entry Treasury Layer",
        domain="FINANCIAL_EXECUTION",
        primary_module="omniverse.daily_treasury_outcomes.engine",
        health_probe="Reconciled Collected Revenue strictly separated from Pipeline & Sandbox",
        resilience_mechanism="Section 44ADA / 87A / 0% GST Export LUT / DSO <= 14d guardrails",
        failover_protocol="Freeze capital drawdown & reject negative/unverified settlement entries",
        sla_target="100% accounting integrity + Zero speculative guarantees",
        hitl_gated=True,
        script_slug="daily_treasury_outcomes_layer",
    ),
    PerpetualLayerSpec(
        layer_id="L10",
        rank=10,
        name="Sovereign Control Plane, FastAPI, MCP & Nexus Hub Layer",
        domain="CONTROL_PLANE_API",
        primary_module="omniverse.nexus_hub",
        health_probe="All HTTP routes 200 OK + JSON-RPC 2.0 stdio + OpenAPI 3.1 schema parity",
        resilience_mechanism="Read-safe defaults, strict path-traversal rejection & typed Pydantic DTOs",
        failover_protocol="Degrade non-critical dashboard cards while keeping /healthz & /readyz online",
        sla_target="100% Control Plane route availability & tool parity",
        hitl_gated=False,
        script_slug="control_plane_api_mcp",
    ),
    PerpetualLayerSpec(
        layer_id="L11",
        rank=11,
        name="Cross-Platform 24/7 Self-Deploying Supervisor & Infra Layer",
        domain="DEPLOYMENT_AUTOMATION",
        primary_module="omniverse.perpetual_365.layers",
        health_probe="Valid Docker Compose, systemd unit, Windows Watchdog PS1 & K8s CronJob/Deploy",
        resilience_mechanism="Restart=always / backoff supervisor scripts decoupled from manual shells",
        failover_protocol="Respawn crashed worker cleanly with backoff; trigger HITL alert after threshold",
        sla_target="24/7/365 unsupervised local/container restart readiness",
        hitl_gated=True,
        script_slug="cross_platform_247_infra",
    ),
)

CADENCE_SCHEDULE_24_7_365: tuple[CadenceSpec, ...] = (
    CadenceSpec(
        cadence_id="EVERY_60S",
        interval_seconds=60,
        label="Heartbeat, Disk/RAM Watchdog & Liveness Probe",
        annual_runs_target=525_600,
        layer_ids=("L00", "L01", "L10"),
        description="Verify process RSS, >= 1 GiB free disk, SQLite WAL readiness, and /healthz status.",
        requires_hitl_for_live_transfer=False,
    ),
    CadenceSpec(
        cadence_id="EVERY_5M",
        interval_seconds=300,
        label="Circuit-Breaker Probe & DLQ Auto-Replay Sweep",
        annual_runs_target=105_120,
        layer_ids=("L03", "L04"),
        description="Replay transient DLQ failures idempotently and reset half-open circuit breakers.",
        requires_hitl_for_live_transfer=False,
    ),
    CadenceSpec(
        cadence_id="HOURLY",
        interval_seconds=3_600,
        label="Hourly OmniRoute Margin Check & Pipeline Discovery",
        annual_runs_target=8_760,
        layer_ids=("L06", "L07", "L09"),
        description="Enforce LLM inference cost floors and stage B2B client value leads inside PendingActionsQueue.",
        requires_hitl_for_live_transfer=True,
    ),
    CadenceSpec(
        cadence_id="DAILY_365",
        interval_seconds=86_400,
        label="Daily Treasury V14B & V15B 12-Division Grand Cycle",
        annual_runs_target=365,
        layer_ids=("L02", "L05", "L09"),
        description="Execute daily non-speculative revenue playbook, reconcile cash vs pipeline, and seal SHA-256 tick.",
        requires_hitl_for_live_transfer=True,
    ),
    CadenceSpec(
        cadence_id="WEEKLY_52",
        interval_seconds=604_800,
        label="Weekly 100-Case Red-Team Eval, AST & Merkle SBOM Audit",
        annual_runs_target=52,
        layer_ids=("L03", "L08"),
        description="Re-verify OWASP LLM safety gates, Vibe AST firewall, and cryptographic SBOM hashes.",
        requires_hitl_for_live_transfer=False,
    ),
    CadenceSpec(
        cadence_id="QUARTERLY_4",
        interval_seconds=7_884_000,
        label="Quarterly India Advance Tax, Section 44ADA & GST-LUT Review",
        annual_runs_target=4,
        layer_ids=("L09", "L11"),
        description="Verify tax escrow sufficiency, 0% GST Export LUT validity, and prepare CA sign-off brief.",
        requires_hitl_for_live_transfer=True,
    ),
    CadenceSpec(
        cadence_id="ANNUAL_365",
        interval_seconds=31_536_000,
        label="Annual WAL Vacuum, Archive Rotation & 30-Year Rebalance",
        annual_runs_target=1,
        layer_ids=("L01", "L05", "L11"),
        description="Compact SQLite WAL logs, verify full-year hash chain, and roll annual OMEGA-GOALS horizon.",
        requires_hitl_for_live_transfer=True,
    ),
)

_DOCKER_COMPOSE_YML = """services:
  omniverse-api:
    image: python:3.13-slim
    working_dir: /app
    command: ["python", "-u", "-m", "uvicorn", "omniverse.api.app:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
    restart: always
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/healthz', timeout=3)"]
      interval: 30s
      timeout: 5s
      retries: 3
    volumes:
      - ./:/app
  omniverse-perpetual-daemon:
    image: python:3.13-slim
    working_dir: /app
    command: ["python", "-u", "-m", "omniverse.cli", "perpetual-ops", "--run-cycles", "0", "--interval-seconds", "60"]
    restart: always
    depends_on:
      omniverse-api:
        condition: service_healthy
    volumes:
      - ./:/app
"""

_SYSTEMD_UNIT = """[Unit]
Description=PROJECT OMEGA V16B 24/7/365 Perpetual Multi-Layer Daemon
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=/opt/omniverse
ExecStart=/usr/bin/python3 -u -m omniverse.cli perpetual-ops --run-cycles 0 --interval-seconds 60
Restart=always
RestartSec=5
StartLimitIntervalSec=0
MemoryMax=2G
CPUQuota=150%
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
"""

_WINDOWS_WATCHDOG_PS1 = """# PROJECT OMEGA V16B — 24/7/365 Crash-Resilient Watchdog Supervisor (Windows PowerShell)
param(
    [int]$IntervalSeconds = 60,
    [int]$MaxRestarts = 0
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$RestartCount = 0
$BackoffSeconds = 5

while ($true) {
    $RestartCount++
    Write-Host "[V16B-WATCHDOG] Launching perpetual-ops generation #$RestartCount at $(Get-Date -Format o)"
    Push-Location $RepoRoot
    try {
        & python -u -m omniverse.cli perpetual-ops --run-cycles 0 --interval-seconds $IntervalSeconds
        $ExitCode = $LASTEXITCODE
    } finally {
        Pop-Location
    }
    if ($ExitCode -eq 0) {
        Write-Host "[V16B-WATCHDOG] Clean shutdown (exit 0)."
        break
    }
    if ($MaxRestarts -gt 0 -and $RestartCount -ge $MaxRestarts) {
        Write-Error "[V16B-WATCHDOG] Reached MaxRestarts=$MaxRestarts; halting supervisor."
        exit 1
    }
    $SleepSec = [Math]::Min(300, $BackoffSeconds * [Math]::Pow(2, [Math]::Min(5, $RestartCount - 1)))
    Write-Warning "[V16B-WATCHDOG] Exited $ExitCode; sleeping $SleepSec s before self-healing restart..."
    Start-Sleep -Seconds $SleepSec
}
"""

_K8S_MANIFEST_YAML = """apiVersion: apps/v1
kind: Deployment
metadata:
  name: omniverse-perpetual-365
  labels:
    app: omniverse-perpetual-365
    tier: v16b-multi-layer
spec:
  replicas: 1
  selector:
    matchLabels:
      app: omniverse-perpetual-365
  template:
    metadata:
      labels:
        app: omniverse-perpetual-365
    spec:
      containers:
        - name: perpetual-engine
          image: omniverse-os:v16b
          command: ["python", "-u", "-m", "omniverse.cli", "perpetual-ops", "--run-cycles", "0", "--interval-seconds", "60"]
          securityContext:
            runAsNonRoot: true
            allowPrivilegeEscalation: false
          resources:
            requests:
              cpu: "250m"
              memory: "256Mi"
            limits:
              cpu: "1000m"
              memory: "1Gi"
---
apiVersion: batch/v1
kind: CronJob
metadata:
  name: omniverse-daily-365-treasury-verify
spec:
  schedule: "5 0 * * *"
  concurrencyPolicy: Forbid
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: daily-treasury-verify
              image: omniverse-os:v16b
              command: ["python", "-u", "-m", "omniverse.cli", "perpetual-ops", "--simulate-365", "--verify"]
"""

INFRA_TEMPLATES_247: tuple[InfraTemplateSpec, ...] = (
    InfraTemplateSpec(
        template_id="INFRA-01",
        filename="docker-compose.perpetual.yml",
        platform="DOCKER_COMPOSE",
        restart_policy="restart: always",
        description="Dual-service API + 24/7 Perpetual Daemon stack with HTTP /healthz gating.",
        content=_DOCKER_COMPOSE_YML,
    ),
    InfraTemplateSpec(
        template_id="INFRA-02",
        filename="omniverse-perpetual.service",
        platform="LINUX_SYSTEMD",
        restart_policy="Restart=always",
        description="Systemd service unit with unbounded restart window and 2G memory limit.",
        content=_SYSTEMD_UNIT,
    ),
    InfraTemplateSpec(
        template_id="INFRA-03",
        filename="watchdog_24_7_365.ps1",
        platform="WINDOWS_POWERSHELL",
        restart_policy="Exponential backoff self-healing loop (5s -> 300s cap)",
        description="Windows 24/7 crash-recovery supervisor respawning perpetual-ops on failure.",
        content=_WINDOWS_WATCHDOG_PS1,
    ),
    InfraTemplateSpec(
        template_id="INFRA-04",
        filename="k8s-perpetual-daemon.yaml",
        platform="KUBERNETES",
        restart_policy="Deployment + concurrencyPolicy: Forbid Daily CronJob",
        description="Non-root Kubernetes continuous Deployment + daily 00:05 UTC CronJob verification.",
        content=_K8S_MANIFEST_YAML,
    ),
)


def get_perpetual_architecture_catalog() -> dict[str, Any]:
    """Return all 12 architecture layers, 7 continuous cadences, and 4 cross-platform infra templates."""
    return {
        "layers_12": [layer.to_dict() for layer in PERPETUAL_LAYERS_12],
        "cadences_7": [cadence.to_dict() for cadence in CADENCE_SCHEDULE_24_7_365],
        "infra_templates_4": [tpl.to_dict() for tpl in INFRA_TEMPLATES_247],
        "totals": {
            "layers_count": len(PERPETUAL_LAYERS_12),
            "cadences_count": len(CADENCE_SCHEDULE_24_7_365),
            "infra_templates_count": len(INFRA_TEMPLATES_247),
            "hitl_gated_layers_count": sum(1 for layer in PERPETUAL_LAYERS_12 if layer.hitl_gated),
            "zero_speculative_guarantees": True,
        },
    }


__all__ = [
    "CADENCE_SCHEDULE_24_7_365",
    "INFRA_TEMPLATES_247",
    "PERPETUAL_LAYERS_12",
    "CadenceSpec",
    "InfraTemplateSpec",
    "PerpetualLayerSpec",
    "get_perpetual_architecture_catalog",
]
