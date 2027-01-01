# Antigravity Superpower & Top-Repos Audit Report

> Generated: `2026-12-21` (grounded directly from workspace inspection of `E:\2027 nov`).

## 1. Host Hardware & Toolchains

| Check | Result | Notes |
|---|---|---|
| Total / Free RAM | `15.8 GB` total / `4.3 GB` free | Constrain local LLMs & parallel builds (`max_workers <= 4`) |
| Python | FOUND | `C:\Users\amehr\AppData\Local\Programs\Python\Python313\python.exe` |
| Node.js | FOUND | `C:\Program Files\nodejs\node.exe` |
| Go | FOUND | `C:\Program Files\Go\bin\go.exe` |
| Cargo / Rust | FOUND | `C:\Users\amehr\.cargo\bin\cargo.exe` |
| Docker | FOUND | `C:\Program Files\Docker\Docker\resources\bin\docker.exe` |
| Git / GitHub CLI | FOUND | `git.exe`, `gh.exe` |

## 2. Installed Workspace Assets (`E:\2027 nov`)

- **Workspace Skills:** **44** valid skill directories under `.agents/skills/` (including `agent-first-startup-os`, `persistent-agents-os`, `omega-mcp-bridge`, `hacker-dev-ultimate-v17b`, `global-investments-os`, `global-tech-empire-os`, etc.)
- **MCP Servers Available:** `firecrawl`, `firecrawl-hosted`, `omniverse-supreme_omniverse-mcp` (`95` tools), `rea` (*Reverse Engineer Anything*)
- **Cloned Reference Repositories (19):**
  - Top-10 Global GitHub Repos already present locally:
    1. `build-your-own-x` (cloned)
    2. `awesome` (cloned)
    3. `public-apis` (cloned & **updated to `7551f699`**, indexed into [public_apis.db](file:///e:/2027%20nov/data/public_apis.db): `2,788` APIs / `51` categories / `104` MCP servers)
    4. `rea` (active MCP server + skill)
    5. `freeCodeCamp` (cloned)
    6. `free-programming-books` (cloned)
    7. `openclaw` (cloned)
    8. `system-design-primer` (cloned)
    9. `developer-roadmap` (cloned)
    10. `coding-interview-university` (cloned)
  - Additional high-value local clones: `DeFormer`, `NOCA`, `infisical`, `OmniRoute`, `OpenDots`, `superpowers`, `awesome-python`, `awesome-selfhosted`, `project-based-learning`, `996.ICU`

## 3. Coverage vs. Shared ChatGPT "12-Repo Superpower Pack"

| # | Recommended Repo | Status in Workspace |
|---|---|---|
| 1 | `obra/superpowers` | **Present** (local clone + plugin skills) |
| 2 | `affaan-m/ECC` *(fka `everything-claude-code`)* | **Audited (`v2.2.3` / `b5aa19e`)** — see `ECC_ANALYSIS.md` (`72` agents, `329` skills, `99` commands; `browser-qa` collision verified skipped; memory vault & IOC/harness audit ported to Python) |
| 3 | `NousResearch/hermes-agent` | Not cloned (candidate to inspect) |
| 4 | `stablyai/orca` | Not cloned (candidate to inspect; OMNIVERSE has `25`-agent OS + `8`-agent Swarm) |
| 5 | `langchain-ai/langgraph` | Covered via OMNIVERSE stateful/persistent runners (`V23B`) |
| 6 | `n8n-io/n8n` | **Covered** (`100+` validated n8n/DAG workflows in `V13B`) |
| 7 | `microsoft/playwright` | **Present** (skill + headless Chromium QA verified) |
| 8 | `Firecrawl/firecrawl` | **Active** (`firecrawl` & `firecrawl-hosted` MCP servers) |
| 9 | `BerriAI/litellm` | **Covered** (`OmniRoute` cloned + `ai-foundry-optimizer` skill) |
| 10 | `ollama/ollama` | External/optional (keep lightweight on `15.8 GB` RAM) |
| 11 | `supabase/supabase` | SQLite WAL + FTS5 used locally (zero-overhead on 16GB RAM) |
| 12 | `Significant-Gravitas/AutoGPT` | Covered via `V22B` / `V23B` persistent autonomous agent OS |

## 4. Newly Indexed `public-apis` Asset (`7551f699`)

- **Database:** `data/public_apis.db` (SQLite WAL + FTS5, BM25-ranked)
- **Counts:** `2,788` APIs across `51` categories + `104` MCP servers
- **FastAPI Endpoints:**
  - `GET /api/v1/public-apis/summary`
  - `GET /api/v1/public-apis/categories`
  - `GET /api/v1/public-apis/search`
  - `GET /api/v1/public-apis/mcp-servers`
- **Exported Snapshots:** `public_apis_suite/` (`MANIFEST.json`, `categories.json`, `mcp_servers.json`, `category_{finance,machine_learning,business,jobs,security}.json`)

## 5. Recommended Next Safe Actions

1. **Commit locally (when ready):** `V21B`, `V22B`, `V23B`, `src/omniverse/public_apis`, `src/omniverse/api/routes/public_apis.py`, `public_apis_suite/`, and this audit report (keeping `NOCA/`, `DeFormer/`, `public-apis/`, and large build artifacts out of git unless desired).
2. **Adopt `NVIDIA/NOCA` security patterns:** Add opaque reference-only credential handles (`ncu1:...`-style) and a fail-closed input-guardrails preflight before forwarding model requests.
3. **Keep RAM headroom:** With `4.3 GB` free on `15.8 GB` total, prefer cloud inference via `OmniRoute` and keep local Docker/LLM services stopped when not in use.
