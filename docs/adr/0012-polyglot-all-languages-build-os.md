# ADR-0012: OMEGA POLYGLOT OS — Unified Multi-Language Build & Parity Engine

- **Status**: Accepted
- **Date**: 2026-12-03
- **Lineage**: Builds cleanly atop `ADR-0002`..`ADR-0011`, `BuildEverythingOrchestrator`, and `NexusControlHubEngine`.

## Decision
Construct `src/omniverse/polyglot/` (`toolchain_registry.py`, `polyglot_engine.py`) and native source modules under `polyglot/` compiling, executing, and verifying **every coding language** available on the workspace and host:
1. **Compiled Native & VM Languages (Built & Executed Live):**
   - **Go (`go1.27+`)**: `polyglot/go/` native Windows PE binary (`omniverse_go_engine.exe`) + `go test`.
   - **Rust (`rustc` / `cargo`)**: `libaether_core.rlib`, `libplanetary_node.rlib`, plus emitted x86_64 `.s` assembly.
   - **TypeScript (`tsc` 5.6 + `Node.js` v26 + React/Vite)**: compiled TypeScript settlement kernel + monorepo Vite UIs.
   - **WebAssembly (`.wat` + `.wasm`)**: verified `\0asm` binary module instantiated & executed natively in Node.js.
   - **C# (`csc.exe`), VB.NET (`vbc.exe`), MSIL/CIL (`ilasm.exe`), JScript .NET (`jsc.exe`)**: compiled Windows `.NET` PE `.exe` binaries executed live.
2. **Data, Systems Scripting & Shell Languages (Executed Live):**
   - **Python `3.13`**, **SQL (`SQLite 3.50` + `DuckDB` OLAP)**, **Perl 5**, **GNU Awk 5**, **POSIX Bash**, **PowerShell**, **Windows Batch**.
3. **Offline-Verified Hardware, Quantum, Systems & Protocol Specs:**
   - **C** (`src/ebpf/xdp_zero_trust_mesh.c`), **C++23** (`src/rtos/`, `src/cislunar/`, `src/hardware/`, `src/reversible_2085/`), **CUDA** (`src/cuda/flash_mhd_wgmma.cu`), **SystemVerilog RTL** (`src/silicon/`, `src/neuromorphic/`), **OpenQASM 3.0** (`src/qpu/surface_code_vqe.qasm`), **Protobuf** (`.proto`), **HTML5/CSS3/YAML/TOML/Dockerfile** — verified honestly offline (disclosing when host compilers like MSVC `link.exe`/`gcc`/`iverilog` are absent).

## Non-Negotiable Invariants
1. **Cross-Language Accounting Parity:** Every language asserts `Reconciled Collected Revenue` stays strictly isolated from `Pipeline Value`.
2. **Cross-Language Security Parity:** Every language enforces `SecurityGovernor` HITL blocking (`transfer_allowed == false` when `proposed_payout_usd > 2500` and `hitl_approved == false`).
3. **Zero Fabricated Compilers:** Never claim a compiler ran if missing on the host; distinguish `COMPILED_AND_EXECUTED`, `EXECUTED`, and `OFFLINE_VERIFIED`.
4. **TDD Discipline:** Red-green-refactor verified by `pytest`, `ruff check`, native compiler runs, and `scripts/antigravity_orchestrator.py`.
