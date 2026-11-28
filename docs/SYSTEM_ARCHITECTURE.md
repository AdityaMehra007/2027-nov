# OMEGA ATLAS: System Architecture

## 1. Architectural Strategy & Legacy Isolation
- **Reuse First:** Compose cleanly atop `OmniRouteEngine` (`src/pycontrolplane/ai_gateway/omniroute_engine.py`), `SecurityGovernor` (`src/omniverse/core/security.py`), `CareerOSEngine` (`src/omniverse/modules/career/engine.py`), `GlobalMacroMarketsEngine` (`src/omniverse/omniversal/macro_markets.py`), `ACADEMY_100_UNIVERSITIES`, and `TOP_1000_COMPANIES`.
- **Legacy Preservation:** Zero destructive edits or deletions in legacy root scripts (`omega_genesis.py`, `omnia_nexus/`, `OmniRoute/`, etc.) or prior packages (`cosmos300`, `megacorp`, `omniversal`).
- **Modular Package Boundaries:** All new OMEGA ATLAS subsystems reside under `src/omniverse/omega_atlas/` with pure-Python + Pydantic/SQLModel contracts, optional local/hosted LLM execution via `OmniRouteEngine`, and zero bloated external broker dependencies until required at production scale.

## 2. High-Level Topology (`Mermaid`)

```mermaid
flowchart TB
    UI["Omega Command Center Web UI (/atlas) & CLI (omega-atlas)"]
    API["FastAPI Versioned Gateway (/api/v1/atlas/*) + Security Headers + Rate Limiter"]
    SEC["Security, RBAC, Tenant Isolation & Untrusted-Input Firewall"]
    GOV["Air-Gapped Security Governor (PendingActionsQueue HMAC-SHA256)"]

    UI --> API --> SEC
    SEC --> GOV

    subgraph CoreOS ["OMEGA ATLAS Interoperable Subsystems"]
        AGENTS["Omega Agent OS (25 Specialized Agents + Tool Registry)"]
        ROUTER["OmniRoute Model Router (Cost/Tier/Cooldown/Cache)"]
        KG["Temporal Knowledge Graph + World Research Engine (5-Tier Epistemic)"]
        FIN["Asset-Class Isolated Financial Engine + Bias-Free Quant Lab"]
        AIOPS["AI Operations Workforce (15 Templates + n8n Adapter + Rollback)"]
        FDE["FDE Workbench (12-Stage Customer Workspaces)"]
        VENTURE["Venture Studio (13 Verticals + TAM/SAM/SOM) + Company Intel"]
        CAREER["CareerHub + Candidate Truth Layer (CareerOSEngine Adapter)"]
        MATH["Mathematical & Simulation Lab (Reproducible Kernels)"]
    end

    SEC --> AGENTS
    SEC --> KG
    SEC --> FIN
    SEC --> AIOPS
    SEC --> FDE
    SEC --> VENTURE
    SEC --> CAREER
    SEC --> MATH

    AGENTS --> ROUTER
    AGENTS --> GOV
    FIN --> GOV
```

## 3. Resource & Hardware Constraints
- Supports single-host local execution alongside PostgreSQL + Redis + Vector PGVector expansion without loading large local LLM weights unconditionally.
- Caches expensive deterministic computations and semantic lookups cleanly; enforces per-tenant rate limiting and token expenditure budgets.
