# BYOX 10-Engine Multi-System Benchmark Report

**Generated:** 2026-11-26 01:19:22 UTC  
**Total Run Time:** 16.28 seconds  
**Engines Evaluated:** 10 Systems (22 Benchmarks)

| Benchmark Target | Total Ops | Duration (s) | Throughput (ops/s) | p50 (ms) | p95 (ms) | p99 (ms) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **PyRedis Concurrent SET** | 500 | 0.096 | 5,228.1 | 1.50 | 2.92 | 3.70 |
| **PyRedis Pipelined GET (50-op batch)** | 10 | 0.009 | 1,095.3 | 0.97 | 1.08 | 1.08 |
| **PyDB Row Insertion** | 500 | 0.061 | 8,212.4 | 0.12 | 0.18 | 0.24 |
| **PyDB SELECT WHERE Query** | 200 | 0.595 | 336.3 | 2.80 | 4.48 | 4.87 |
| **PyWeb HTTP/1.1 JSON Request** | 300 | 0.288 | 1,039.8 | 1.86 | 2.83 | 3.11 |
| **PyWeb WebSocket Frame Roundtrip** | 200 | 0.039 | 5,114.2 | 0.17 | 0.29 | 0.38 |
| **PyGit Object Hashing & zlib Compression** | 100 | 0.094 | 1,064.9 | 0.75 | 1.03 | 1.46 |
| **PyGit Index Staging (150 files)** | 100 | 1.078 | 92.8 | 10.78 | 10.78 | 10.78 |
| **PyGit Tree Construction & Commit** | 1 | 0.027 | 36.6 | 27.32 | 27.32 | 27.32 |
| **PyShell Built-in Execution (echo)** | 300 | 0.037 | 8,149.4 | 0.06 | 0.08 | 0.12 |
| **PyShell File Redirection (>>)** | 300 | 0.087 | 3,457.8 | 0.28 | 0.40 | 0.47 |
| **PyTransformer Autograd Graph Backprop** | 200 | 0.029 | 6,830.2 | 0.03 | 0.06 | 0.41 |
| **PyTransformer Autoregressive Token Generation** | 15 | 13.507 | 1.1 | 1024.19 | 1638.15 | 1638.15 |
| **PyChain Transaction Ingestion** | 100 | 0.003 | 37,116.8 | 0.03 | 0.05 | 0.07 |
| **PyChain Block Mining (Diff=1)** | 2 | 0.004 | 552.5 | 0.11 | 0.11 | 0.11 |
| **PyChain Full Chain Verification** | 1 | 0.002 | 575.5 | 1.74 | 1.74 | 1.74 |
| **PySearch Document Indexing** | 300 | 0.012 | 25,964.4 | 0.04 | 0.07 | 0.10 |
| **PySearch BM25 Ranking Queries** | 150 | 0.020 | 7,537.2 | 0.10 | 0.32 | 0.46 |
| **PyVM Two-Pass Assembly** | 300 | 0.051 | 5,928.2 | 0.14 | 0.28 | 0.39 |
| **PyVM Factorial(10) Execution** | 300 | 0.053 | 5,634.0 | 0.17 | 0.33 | 0.54 |
| **PyControlPlane End-to-End Invocations** | 150 | 0.014 | 10,422.0 | 0.05 | 0.10 | 0.16 |
| **PyControlPlane Semantic Vector Lookups** | 150 | 0.000 | 337,381.9 | 0.00 | 0.00 | 0.01 |
| **PyControlPlane Merkle Audit SHA-256 Chaining** | 150 | 0.002 | 71,066.5 | 0.01 | 0.03 | 0.04 |
