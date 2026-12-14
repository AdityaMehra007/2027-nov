---
name: nexus-build-everything
description: Operates the Unified Sovereign Nexus Switchboard (/nexus) and Master BuildEverythingOrchestrator (omniverse.cli build-everything --full --verify) across native Rust kernels, Python wheels, Vite UIs, deliverables, monorepo, and hardware verification.
---

# Sovereign Nexus & Master Build-Everything Orchestrator

## Capabilities
1. **Unified Build Orchestrator (`Omniverse Build-Everything`):**
   - Class: `omniverse.build_everything.BuildEverythingOrchestrator`
   - Compiles all `16` stages: Sovereign Nexus Hub (`21` consoles / `47` Master Prompts), Singularity V5B, Hacker Codex V4B, OMEGA INFINITY V3B, Global Money Engine (`₹1/day -> ₹1,00,000/day`), BBA 12-Project Portfolio, OMEGA ATLAS + Bengaluru V200M + APEX V1B, Cosmos-300 + Megacorp-1000 + Omega-100, `omni-stack` (`18` skills / `25` AgentOS / `8` Swarm / `46` MCP tools), `30` Canonical Deliverables + `3` Micro-SaaS apps, Hardware/RTOS/OpenQASM/SystemVerilog + Quantum QAOA + 100 Engines + Selfhosted Compose stacks, `500` SEO pages + Client Forge + `1,603`-file Deep Production Audit, Aether-Omni-OS + Bengaluru Banking, Native Rust libraries (`target/release/*.rlib`), Fresh Python wheels (`.whl`/`.tar.gz`), and React/Vite production bundles.
2. **Nexus Control Switchboard (`/nexus` & API):**
   - Web Switchboard: `GET /nexus`
   - Overview & Toolchain Artifacts: `GET /api/v1/nexus/overview`
   - Safe Prompt Explorer (traversal-guarded): `GET /api/v1/nexus/prompts` & `/api/v1/nexus/prompts/{filename}`
   - Static Hub Export: `POST /api/v1/nexus/build-everything`
   - Master Multi-Layer Build: `POST /api/v1/nexus/build-all`
3. **MCP Tools & Resources:**
   - `nexus_overview`, `nexus_build_everything`, `build_everything_status`, `build_everything_execute`
   - Resources: `omniverse://nexus`, `omniverse://build-manifest`
   - Prompt: `omniverse_build_everything`

## Standard CLI Execution
```bash
python -u -m omniverse.cli build-everything --full --verify
python -u -m omniverse.cli nexus --build-everything --verify
```

## Security & Accounting Rules
- Keep `reconciled_collected_revenue` (settled cash) strictly separate from `pipeline_value` in every manifest, API payload, and dashboard.
- Enforce `SecurityGovernor` / HITL approval gates before any external payout, blast, or broker execution.
