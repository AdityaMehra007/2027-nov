---
name: polyglot-build-everything
description: Operates OMEGA POLYGLOT OS compiling and running every coding language on the host & repo (Go, Rust, C#, VB.NET, MSIL, JScript.NET, TypeScript, WebAssembly, Python, Node.js, SQLite, DuckDB, Perl, GNU Awk, POSIX Bash, PowerShell, Batch + offline C/C++23/CUDA/SystemVerilog/OpenQASM/Protobuf) with cross-language parity verification.
---

# OMEGA POLYGLOT OS — Build Everything Across All Coding Languages

## Capabilities
1. **Honest Host Toolchain Discovery (`discover_language_catalog`):** Audits `25` coding languages across native executables, CLR PE assemblies, WASM VMs, Python/Node interpreters, SQLite & DuckDB SQL engines, systems scripting shells, and offline hardware/HDL/quantum specs.
2. **Cross-Language Compilation & Mathematical Parity (`PolyglotBuildEngine`):**
   - Compiles & runs `Go` (`.exe` + `go test`), `C#` (`csc.exe`), `VB.NET` (`vbc.exe`), `MSIL` (`ilasm.exe`), `JScript.NET` (`jsc.exe`), `TypeScript` (`tsc` + `Node.js`), `WebAssembly` (`.wasm`), `Python` (`.pyc`), and `Rust` (`.rlib` + `.s` asm).
   - Executes `Node.js`, `SQLite3`, `DuckDB`, `Perl`, `GNU Awk`, `Bash`, `PowerShell`, and `Batch` alongside offline checks for `C`, `C++23`, `CUDA`, `SystemVerilog`, `OpenQASM 3.0`, `Protobuf`, and `React/TSX/Vite`.
   - Proves identical `settled_cash_inr`, strict isolation from `pipeline_value_inr`, and `SecurityGovernor` HITL blocking (`transfer_allowed == false` when unapproved above threshold).
3. **Web War Room, MCP & CLI Integration:**
   - Web Console: `GET /polyglot` & `/api/v1/polyglot/{overview, execute, build-everything}`
   - CLI: `python -u -m omniverse.cli polyglot --build-everything --verify` & `build-everything --full --verify`
   - MCP Tools: `polyglot_inventory`, `polyglot_build_everything` (`omniverse://polyglot`, prompt `polyglot_build_everything_all_languages`)
