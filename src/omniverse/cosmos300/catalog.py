"""Canonical 300-Project Cosmos-300 Catalog across 6 Mastery Levels & 30 Domains."""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from omniverse.cosmos300.models import (
    CoreAlignment,
    GovernanceClass,
    MasteryLevel,
    Project300Spec,
)

# Format per domain entry:
# (domain_code, domain_name, level, core_alignment, items)
# Each item: (slug, name, algorithm, metric_name, invariant_name, displaces, governance, sla_ms)
_A = GovernanceClass.AUTONOMOUS_TASK
_G = GovernanceClass.GATED_OPERATION

_DOMAIN_DEFINITIONS: Tuple[
    Tuple[
        str,
        str,
        MasteryLevel,
        CoreAlignment,
        Tuple[Tuple[str, str, str, str, str, str, GovernanceClass, float], ...],
    ],
    ...,
] = (
    # =========================================================================
    # LEVEL 1 — SOVEREIGN INFRASTRUCTURE & DISTRIBUTED KERNELS (#001 - #050)
    # =========================================================================
    (
        "D01",
        "Distributed Consensus & Clocks",
        MasteryLevel.LEVEL_1_FOUNDATION,
        CoreAlignment.DUAL_CORE,
        (
            ("spanner-hlc-clock", "Spanner HLC Clock", "Hybrid Logical Clock monotonicity advance", "hlc_logical_counter", "causal_monotonicity_preserved", "TrueTime Proprietary", _A, 0.2),
            ("raft-leader-quorum", "Raft Leader Quorum", "Majority term election quorum verifier", "quorum_votes", "single_leader_per_term", "etcd / Consul", _A, 0.5),
            ("paxos-ballot-acceptor", "Paxos Ballot Acceptor", "Promise/accept ballot monotonicity gate", "accepted_ballot", "ballot_safety_invariant", "Chubby", _A, 0.6),
            ("dynamo-vnode-ring", "Dynamo Virtual Node Ring", "Consistent hash ring virtual shard placer", "placed_shards", "ring_balance_bounded", "DynamoDB Router", _A, 0.4),
            ("vector-clock-causality", "Vector Clock Causality", "Fidge vector clock partial-order checker", "causal_depth", "partial_order_consistent", "Riak", _A, 0.3),
            ("gossip-swim-failure", "SWIM Gossip Failure Detector", "Infectious dissemination convergence rounds", "infected_nodes", "cluster_convergence_100pct", "Serf", _A, 0.5),
            ("calvin-epoch-sequencer", "Calvin Epoch Sequencer", "Deterministic lock-free transaction ordering", "sequenced_txns", "zero_deadlock_schedule", "2PC Locks", _A, 0.4),
            ("aurora-quorum-rw", "Aurora Quorum Read-Write", "Quorum intersection Vw + Vr > V solver", "quorum_overlap", "read_your_writes_guaranteed", "AWS Aurora", _A, 0.3),
            ("pbft-byzantine-quorum", "PBFT Byzantine Quorum", "Byzantine 3f + 1 prepare/commit safety", "bft_margin", "byzantine_safety_3f_plus_1", "Tendermint", _G, 0.8),
            ("merkle-crdt-sync", "Merkle CRDT Anti-Entropy", "Commutative LWW-Element-Set convergent merge", "converged_keys", "strong_eventual_consistency", "Automerge", _A, 0.5),
        ),
    ),
    (
        "D02",
        "Storage Engines & Erasure",
        MasteryLevel.LEVEL_1_FOUNDATION,
        CoreAlignment.DUAL_CORE,
        (
            ("lsm-memtable-compactor", "LSM Leveled Compactor", "Write amplification & L0->Lk size ratio", "write_amp_factor", "bounded_space_amplification", "RocksDB", _A, 0.4),
            ("btree-page-allocator", "4KB B+Tree Page Engine", "Fixed-page order fanout and height solver", "tree_height", "balanced_leaf_depth", "SQLite BTree", _A, 0.3),
            ("reed-solomon-gf256", "GF(2^8) Reed-Solomon Stripes", "Erasure coded (k, m) parity tolerance", "parity_tolerance", "mds_storage_overhead_optimal", "Ceph EC", _A, 0.6),
            ("bloom-filter-sizer", "Optimal Bloom Filter Sizer", "Information-theoretic bit-per-key optimizer", "bits_per_element", "zero_false_negatives", "Guava Bloom", _A, 0.2),
            ("wal-crc32-journal", "CRC32 WAL Recovery Log", "Write-Ahead Log frame CRC32 integrity check", "crc32_checksum", "torn_write_detection", "Postgres WAL", _A, 0.2),
            ("cow-snapshot-mapper", "CoW Page Snapshot Mapper", "Copy-on-Write shared block dedup factor", "cow_savings_pct", "snapshot_isolation_intact", "Neon / ZFS", _A, 0.4),
            ("gorilla-xor-timeseries", "Gorilla XOR Time-Series", "Delta-of-delta & float XOR bit packer", "compression_ratio", "lossless_series_roundtrip", "InfluxDB", _A, 0.5),
            ("content-cas-dedup", "CAS Chunk Deduplicator", "SHA-256 content-addressed block deduplication", "dedup_ratio", "collision_free_addressing", "Restic / Nix", _A, 0.5),
            ("mvcc-ssi-detector", "SSI Serialization Graph", "RW-antidependency danger-structure check", "clean_txns", "serializable_snapshot_intact", "Cockroach SSI", _A, 0.7),
            ("nvme-iouring-scheduler", "NVMe io_uring Batch Queue", "Little's Law queue depth vs IOPS latency", "effective_iops", "queue_latency_bounded", "SPDK / fio", _A, 0.3),
        ),
    ),
    (
        "D03",
        "Zero-Trust Networking & Routing",
        MasteryLevel.LEVEL_1_FOUNDATION,
        CoreAlignment.CORE_BETA,
        (
            ("token-bucket-shaper", "Token Bucket Rate Shaper", "Burst-tolerant fractional refill limiter", "tokens_remaining", "rate_ceiling_enforced", "Envoy Limiter", _A, 0.2),
            ("leaky-bucket-pacer", "Leaky Bucket Traffic Pacer", "Constant-cadence egress smoothing queue", "paced_packets", "zero_egress_burst", "Nginx Limit", _A, 0.2),
            ("ewma-circuit-breaker", "EWMA Fault Circuit Breaker", "Exponential failure rate trip & half-open", "ewma_error_rate", "fail_fast_protection_active", "Resilience4j", _A, 0.2),
            ("wireguard-mesh-planner", "WireGuard Mesh Planner", "Dijkstra overlay latency shortest path", "mesh_path_ms", "all_pairs_reachability", "Tailscale", _A, 0.5),
            ("quic-abr-controller", "QUIC ABR Congestion Loop", "BBR/AIMD pacing bitrate estimator", "target_kbps", "cwnd_stability_held", "Mux / QUIC", _A, 0.3),
            ("bgp-anycast-router", "Anycast POP Route Optimizer", "Geo-latency & health weighted POP chooser", "selected_pop_rtt", "healthy_egress_selected", "Cloudflare Argo", _A, 0.3),
            ("grpc-deadline-cascader", "gRPC Deadline Cascader", "End-to-end SLA budget hop subtraction", "remaining_budget_ms", "no_zombie_downstream_calls", "Linkerd", _A, 0.2),
            ("semantic-api-gateway", "Semantic Gateway Router", "Exact+vector L1/L2 cache hit savings", "cache_hit_pct", "bounded_p99_overhead", "Kong AI", _A, 0.4),
            ("hdr-latency-recorder", "HDR Latency Histogram", "Exact streaming P50/P95/P99 aggregator", "p99_latency_ms", "quantile_monotonic_order", "HdrHistogram", _A, 0.3),
            ("chaos-error-budget", "Error Budget Chaos Gate", "SLO burn-rate halt gate for fault tests", "remaining_error_budget", "slo_preservation_enforced", "Gremlin", _G, 0.3),
        ),
    ),
    (
        "D04",
        "Compilers, VMs & Formal Proof",
        MasteryLevel.LEVEL_1_FOUNDATION,
        CoreAlignment.DUAL_CORE,
        (
            ("ssa-const-folder", "SSA Constant Folder", "Static single assignment constant propagator", "folded_nodes", "semantic_equivalence_held", "LLVM instcombine", _A, 0.4),
            ("linear-scan-regalloc", "Linear-Scan Register Allocator", "Poletto-Sarkar interval register assignment", "spilled_vregs", "no_register_interference", "LuaJIT / Go", _A, 0.5),
            ("interval-bounds-prover", "Interval Bounds Prover", "Abstract Interpretation [min, max] safety", "proven_safe_accesses", "zero_oob_memory_proof", "ASTREE", _A, 0.4),
            ("dpll-sat-solver", "DPLL SAT Formula Prover", "Unit propagation & backtracking CNF solver", "satisfied_clauses", "cnf_assignment_verified", "MiniSat / Z3", _A, 0.8),
            ("stack-bytecode-vm", "Gas-Metered Stack VM", "Deterministic register/stack opcode VM", "vm_result", "gas_bound_respected", "EVM / Wasmtime", _A, 0.4),
            ("pratt-ast-parser", "Pratt Precedence AST Parser", "Top-down operator-precedence parser", "parsed_ast_depth", "grammar_unambiguous", "Rustc / V8", _A, 0.3),
            ("topological-build-dag", "Kahn Incremental Build DAG", "Cycle-free parallel target task scheduler", "scheduled_targets", "dag_acyclic_verified", "Bazel / Buck2", _A, 0.3),
            ("ast-merkle-cache", "Content-Hashed AST Cache", "Subtree structural SHA-256 cache resolver", "cache_hit_modules", "reproducible_build_hash", "Turbo / sccache", _A, 0.4),
            ("taint-flow-analyzer", "Interprocedural Taint Analyzer", "Source-to-sink reachability taint tracker", "clean_sinks", "zero_untrusted_sink_paths", "Semgrep Pro", _A, 0.5),
            ("wasm-sandbox-meter", "Wasm Fuel & Memory Sandbox", "Deterministic fuel metering & linear pages", "allocated_pages", "sandbox_memory_isolated", "Wasmtime", _A, 0.3),
        ),
    ),
    (
        "D05",
        "Post-Quantum Crypto & Zero-Knowledge",
        MasteryLevel.LEVEL_1_FOUNDATION,
        CoreAlignment.DUAL_CORE,
        (
            ("kyber-modlwe-ntt", "ML-KEM Kyber NTT Core", "Polynomial transform over Z_3329", "ntt_coeff_sum", "modular_ring_invariant", "RSA/ECC Legacy", _A, 0.5),
            ("shamir-gf65537-vault", "Shamir GF(65537) Vault", "(t, n) threshold share & Lagrange recovery", "reconstructed_secret", "threshold_secret_recovered", "Vault Enterprise", _A, 0.6),
            ("hmac-airgap-governor", "Air-Gap HMAC Signer", "Canonical payload HMAC-SHA256 verification", "signature_verified", "constant_time_hmac_valid", "Hardware HSM", _G, 0.2),
            ("blake3-merkle-prover", "Binary Merkle Tree Prover", "Deterministic O(log N) inclusion proofer", "tree_height", "merkle_inclusion_verified", "IPFS / Git", _A, 0.4),
            ("zk-fri-folding", "ZK-STARK FRI Poly Folder", "Low-degree Reed-Solomon folding verifier", "folded_degree", "degree_bound_halved", "StarkWare", _A, 0.7),
            ("additive-homomorphic-agg", "Additive Homomorphic Sum", "Ciphertext share aggregation mod 65537", "decrypted_aggregate", "homomorphic_sum_exact", "Paillier Light", _A, 0.4),
            ("laplace-dp-sanitizer", "Differential Privacy Guard", "Laplace noise budget epsilon accounting", "privacy_budget_remaining", "epsilon_dp_bound_held", "OpenDP", _A, 0.3),
            ("kanon-breach-prefix", "k-Anonymity Prefix Checker", "Hashed prefix bucket lookup without leak", "anonymity_set_k", "zero_plaintext_exposure", "HIBP Protocol", _A, 0.3),
            ("shannon-entropy-edr", "Shannon Entropy EDR", "8-bit byte entropy spike ransomware blocker", "shannon_entropy_bits", "entropy_within_0_8_bits", "CrowdStrike", _A, 0.3),
            ("zk-audit-sealer", "Immutable Audit Chain Sealer", "Sequential SHA-256 hash-linked ledger", "sealed_links", "chain_integrity_100pct", "QLDB", _A, 0.2),
        ),
    ),
    # =========================================================================
    # LEVEL 2 — CORE ALPHA: AUTONOMOUS COMMERCE & QUANT FINANCE (#051 - #100)
    # =========================================================================
    (
        "D06",
        "Double-Entry Ledgers & Clearing",
        MasteryLevel.LEVEL_2_CORE_ALPHA,
        CoreAlignment.CORE_ALPHA,
        (
            ("zero-float-ledger", "Zero-Float ACID Ledger", "Integer minor-unit balanced Dr == Cr check", "balanced_minor_units", "debits_equal_credits", "TigerBeetle", _A, 0.3),
            ("asc606-revenue-waterfall", "ASC-606 Revenue Waterfall", "Earned vs deferred straight-line schedule", "recognized_revenue_usd", "recognized_plus_deferred_eq_total", "Stripe RevRec", _A, 0.3),
            ("fx-triangular-arb", "Triangular FX Arbitrage", "3-pair cross rate net-of-bps edge check", "arb_edge_bps", "no_unhedged_fx_leak", "Wise FX Desk", _G, 0.4),
            ("multilateral-fx-netting", "Multilateral FX Netting", "Pairwise gross-to-net obligation matrix", "liquidity_saved_usd", "zero_net_imbalance", "CLS Settlement", _G, 0.5),
            ("covered-interest-parity", "CIP Forward Pricer", "Arbitrage-free FX forward parity solver", "forward_rate", "cip_no_arb_held", "Bloomberg FXFA", _A, 0.3),
            ("multi-psp-auth-router", "Multi-PSP Auth Router", "Expected approval yield net of PSP fees", "net_expected_yield_bps", "highest_net_psp_chosen", "Adyen Revenue", _A, 0.3),
            ("upi-autopay-scheduler", "UPI AutoPay Mandate Engine", "Idempotent recurring mandate & backoff", "scheduled_mandates", "unique_idempotency_key", "Razorpay AutoPay", _A, 0.3),
            ("escrow-milestone-gate", "Gated Escrow Release", "Multi-stage escrow settlement with Gov gate", "settled_amount_usd", "governor_threshold_enforced", "Stripe Connect", _G, 0.4),
            ("duplicate-invoice-guard", "Duplicate Invoice Blocker", "Normalized vendor/invoice digest dedup", "checked_invoices", "zero_duplicate_payouts", "Tipalti", _A, 0.2),
            ("aml-circular-detector", "AML Wash-Trade Detector", "Directed graph DFS cycle & structuring scan", "cycles_flagged", "aml_graph_scanned_complete", "Chainalysis", _A, 0.5),
        ),
    ),
    (
        "D07",
        "Quant Alpha & Algorithmic Markets",
        MasteryLevel.LEVEL_2_CORE_ALPHA,
        CoreAlignment.CORE_ALPHA,
        (
            ("limit-order-book-hft", "Price-Time L3 Order Book", "Priority heap bid/ask crossing & VWAP", "matched_volume", "price_time_priority_held", "LMAX / Nasdaq", _G, 0.4),
            ("avellaneda-stoikov-mm", "Avellaneda-Stoikov MM", "Reservation price & optimal bid/ask spread", "optimal_spread", "spread_strictly_positive", "Citadel MM", _G, 0.3),
            ("black-scholes-greeks", "Black-Scholes-Merton Engine", "Analytical call/put pricing & delta/gamma", "call_price", "put_call_parity_verified", "Bloomberg OVME", _A, 0.3),
            ("half-kelly-allocator", "Half-Kelly Risk Sizer", "Drawdown-capped optimal growth fraction", "allocation_fraction", "leverage_capped_within_20pct_dd", "QuantConnect", _G, 0.3),
            ("markowitz-mv-frontier", "Markowitz Mean-Variance", "Minimum variance & Sharpe portfolio solver", "portfolio_sharpe", "weights_sum_to_one", "FactSet Risk", _A, 0.5),
            ("monte-carlo-var95", "Monte Carlo 95% VaR", "Deterministic Box-Muller return tail VaR", "var_95_usd", "tail_quantile_valid", "RiskMetrics", _A, 0.8),
            ("yield-curve-bootstrap", "Zero-Coupon Curve Solver", "Discount factor & zero-rate bootstrapping", "ten_yr_zero_rate", "discount_factors_monotone", "Murex", _A, 0.4),
            ("altman-z-credit", "Altman Z & DSCR Credit", "Weighted solvency ratio & distress zone", "altman_z_score", "credit_tier_classified", "Moody's RiskCalc", _A, 0.3),
            ("benford-fraud-auditor", "Benford Forensic Auditor", "First-digit chi-square forensic test", "chi_square_stat", "benford_distribution_checked", "CaseWare IDEA", _A, 0.4),
            ("vwap-twap-slicer", "Institutional VWAP Slicer", "Volume-weighted schedule summing to parent", "sliced_qty_total", "child_orders_sum_to_parent", "FlexTrade", _G, 0.3),
        ),
    ),
    (
        "D08",
        "SaaS Unit Economics & Pricing",
        MasteryLevel.LEVEL_2_CORE_ALPHA,
        CoreAlignment.CORE_ALPHA,
        (
            ("ndr-cohort-engine", "SaaS NDR Cohort Matrix", "Net Dollar Retention & gross churn engine", "ndr_pct", "cohort_identity_balanced", "ChartMogul", _A, 0.3),
            ("ltv-cac-payback", "LTV / CAC & Rule of 40", "Margin-adjusted LTV & payback months", "ltv_cac_ratio", "payback_period_finite", "Baremetrics", _A, 0.3),
            ("linucb-bandit-pricer", "LinUCB Bandit Pricer", "Contextual upper-confidence price tier picker", "ucb_score", "regret_bound_tracked", "PriceIntelligently", _A, 0.4),
            ("thompson-tier-optimizer", "Thompson Conversion Bandit", "Beta-posterior price experiment selector", "expected_lift_pct", "posterior_mean_in_0_1", "Statsig", _A, 0.4),
            ("price-volume-mix-bridge", "Price-Volume-Mix Bridge", "Exact PVM variance decomposition identity", "bridge_delta_usd", "pvm_reconciles_exact_delta", "Anaplan", _A, 0.2),
            ("p25-saas-procure", "SaaS Procurement P25 Bench", "Target savings vs P25 market median", "annual_savings_usd", "savings_non_negative", "Vendr / Zylo", _A, 0.3),
            ("cap-table-waterfall", "Cap Table Exit Waterfall", "Liquidation preference vs common conversion", "founder_proceeds_usd", "total_payout_equals_exit", "Carta", _A, 0.4),
            ("rolling-13wk-cashflow", "13-Week Liquidity Forecast", "Weekly opening/receipts/disbursement roll", "min_cash_balance_usd", "runway_weeks_computed", "Jirav", _A, 0.3),
            ("vcg-auction-clearing", "VCG Truthful Auction", "Clarke pivot truthful mechanism payments", "social_welfare_value", "ic_and_ir_satisfied", "Google Ads Auction", _A, 0.5),
            ("usage-meter-aggregator", "Sub-ms Usage Meter", "Idempotent event rating & invoice rollup", "rated_revenue_usd", "zero_double_counted_events", "Orb / Metronome", _A, 0.3),
        ),
    ),
    (
        "D09",
        "Commercial Agency & RevOps",
        MasteryLevel.LEVEL_2_CORE_ALPHA,
        CoreAlignment.CORE_ALPHA,
        (
            ("icc-prospector-scorer", "Global Hub ICP Scorer", "Sector fit x budget capacity priority score", "icp_priority_score", "score_bounded_0_100", "Apollo.io", _A, 0.3),
            ("bayesian-pipeline-ev", "Weighted Pipeline vs Cash", "Strict Pipeline Value vs Reconciled Revenue", "expected_pipeline_usd", "pipeline_reconciled_segregated", "Clari", _A, 0.3),
            ("cost-of-inaction-audit", "Beachhead ROI Calculator", "Workflow toil savings & payback calculator", "roi_pct", "net_savings_positive", "McKinsey Diagnostic", _A, 0.3),
            ("abm-enterprise-matrix", "Enterprise ABM Scorer", "Multi-threading stakeholder readiness index", "abm_readiness_index", "account_tier_assigned", "6sense", _A, 0.3),
            ("pseo-cluster-compiler", "Programmatic SEO Compiler", "Hub-spoke internal link graph density", "link_coverage_pct", "zero_orphan_pages", "Byword", _A, 0.4),
            ("sla-outreach-throttle", "Gated Outreach Dispatcher", "Domain warmup cap & PendingActionsQueue", "queued_messages", "outbound_always_gated", "Smartlead", _G, 0.3),
            ("churn-early-warning", "Account Churn Hazard", "Usage decay hazard survival risk model", "retention_prob", "probability_in_0_1", "Gainsight", _A, 0.3),
            ("delivery-qa-gatekeeper", "Fulfillment QA Gatekeeper", "Non-empty file & test validation gate", "qa_pass_rate_pct", "zero_placeholder_delivery", "Agency Portal", _A, 0.3),
            ("commission-split-ledger", "Agent Attribution Splitter", "Prospector/Closer/Delivery rev share", "total_commission_usd", "split_ratios_sum_to_1", "CaptivateIQ", _A, 0.2),
            ("contract-redline-risk", "Contract Indemnity Scorer", "Liability cap multiplier & SLA risk flagger", "contract_risk_score", "risk_bounded_0_100", "Ironclad AI", _A, 0.4),
        ),
    ),
    (
        "D10",
        "Bengaluru GCC & Banking Rails",
        MasteryLevel.LEVEL_2_CORE_ALPHA,
        CoreAlignment.CORE_ALPHA,
        (
            ("india-new-tax-regime", "India New Tax Regime", "FY slab progressive tax & 4% cess engine", "net_take_home_inr", "tax_plus_net_equals_gross", "ClearTax", _A, 0.2),
            ("gcc-tco-arbitrage", "US vs Bengaluru GCC TCO", "Fully loaded corridor compensation savings", "annual_tco_savings_usd", "savings_ratio_valid", "Zinnov GCC", _A, 0.3),
            ("koramangala-col-sim", "Bengaluru Living Cost Sim", "Corridor rent, commute & investable surplus", "monthly_surplus_inr", "surplus_accounting_exact", "Numbeo Local", _A, 0.2),
            ("broker-spam-classifier", "Zero-Brokerage Radar", "Lexical direct-owner vs broker classifier", "owner_confidence_pct", "confidence_in_0_100", "NoBroker", _A, 0.3),
            ("smb-retainer-router", "Namma SMB Growth Router", "Corridor cluster retainer prioritization", "projected_mrr_inr", "pipeline_strictly_tagged", "UrbanClap B2B", _A, 0.3),
            ("upi-gst-reconciler", "UPI 18% GST Reconciler", "Tax-inclusive base + CGST/SGST 9%+9% split", "gst_amount_inr", "base_plus_cgst_sgst_eq_total", "Zoho Books", _A, 0.2),
            ("cit-cash-vault-router", "CIT Chest Vault Scheduler", "Armored cash chest threshold rebalance", "rebalance_amount_inr", "vault_min_reserve_held", "CMS Info", _G, 0.4),
            ("rbi-lcr-form-a-calc", "RBI LCR & Form-A Engine", "HQLA / 30-day net cash outflow LCR ratio", "lcr_pct", "rbi_basel3_lcr_ge_100pct", "Temenos India", _A, 0.3),
            ("psl-priority-tracker", "PSL Lending Quota Tracker", "40% ANBC Priority Sector gap analyzer", "psl_achievement_pct", "gap_reconciled_to_anbc", "Finacle Core", _A, 0.3),
            ("dtaa-wht-minimizer", "DTAA Treaty WHT Optimizer", "Domestic WHT vs treaty cap minimum selector", "net_remittance_usd", "tax_never_exceeds_domestic", "Deloitte Tax", _A, 0.3),
        ),
    ),
    # =========================================================================
    # LEVEL 3 — ARTIFICIAL INTELLIGENCE, SEARCH & COGNITIVE MESH (#101 - #150)
    # =========================================================================
    (
        "D11",
        "AI Inference, KV-Cache & Autograd",
        MasteryLevel.LEVEL_3_COGNITIVE,
        CoreAlignment.DUAL_CORE,
        (
            ("paged-kv-allocator", "PagedAttention KV Manager", "Non-contiguous block page allocation", "allocated_blocks", "zero_external_fragmentation", "vLLM Engine", _A, 0.3),
            ("flash-online-softmax", "FlashAttention Online Softmax", "Tiled streaming log-sum-exp normalization", "softmax_sum", "probability_simplex_sum_1", "FlashAttention-2", _A, 0.4),
            ("speculative-draft-verify", "Speculative Token Verifier", "Expected accepted tokens per draft burst", "effective_speedup_x", "lossless_target_distribution", "Medusa / Eagle", _A, 0.4),
            ("roofline-gpu-analyzer", "GPU Roofline Analyzer", "Arithmetic intensity vs HBM ridge point", "attainable_tflops", "bounded_by_peak_tflops", "Nsight Compute", _A, 0.3),
            ("moe-expert-router", "MoE Sparse Top-k Router", "Load-balancing auxiliary CV loss checker", "load_balance_score", "all_experts_bounded", "Mixtral Router", _A, 0.4),
            ("scalar-autograd-dag", "Reverse-Mode Autograd", "Computational DAG topological backward grad", "gradient_dx", "chain_rule_exact_match", "Micrograd / PyTorch", _A, 0.4),
            ("quantization-awq-snr", "INT4 Group Quantization", "Symmetric scale quantize-dequantize SNR", "quant_snr_db", "bounded_quant_error", "AutoAWQ", _A, 0.4),
            ("continuous-batcher", "Continuous Iteration Batcher", "Prefill/decode token slot utilization", "slot_utilization_pct", "kv_budget_never_exceeded", "TensorRT-LLM", _A, 0.3),
            ("lora-adapter-mux", "Multi-Tenant LoRA Mux", "Low-rank adapter VRAM cap eviction", "active_adapters", "vram_budget_respected", "S-LoRA", _A, 0.3),
            ("distill-kl-evaluator", "KL Distillation Verifier", "Non-negative KL(teacher || student) scorer", "kl_divergence", "gibbs_inequality_ge_zero", "DistilBERT", _A, 0.3),
        ),
    ),
    (
        "D12",
        "Vector Search & GraphRAG",
        MasteryLevel.LEVEL_3_COGNITIVE,
        CoreAlignment.DUAL_CORE,
        (
            ("bm25-inverted-ranker", "Okapi BM25 Ranker", "IDF-weighted TF length-normalized scorer", "top_bm25_score", "idf_monotone_ranking", "Elastic BM25", _A, 0.3),
            ("rrf-hybrid-fusion", "Reciprocal Rank Fusion", "1/(k+r) multi-retriever rank combiner", "top_rrf_score", "fused_order_consistent", "Weaviate Hybrid", _A, 0.3),
            ("cosine-semantic-cache", "Semantic Embedding Cache", "Normalized dot-product threshold cache", "cosine_similarity", "similarity_in_minus1_1", "GPTCache", _A, 0.3),
            ("pq-codebook-quantizer", "Product Quantization Engine", "Subvector centroid assignment & distortion", "compression_ratio", "mse_finite_bounded", "Faiss PQ", _A, 0.5),
            ("hnsw-ef-estimator", "HNSW Graph Recall Tuner", "Expected logarithmic hop count estimator", "estimated_hops", "sublinear_search_steps", "Qdrant", _A, 0.3),
            ("pagerank-knowledge-graph", "Knowledge Graph PageRank", "Damped power-iteration stationarity", "rank_sum", "probability_sum_equals_1", "Neo4j GDS", _A, 0.5),
            ("rbac-1hop-filter", "Bitmask RBAC Pre-Filter", "Constant-time ACL permission mask check", "authorized_docs", "zero_unauthorized_leak", "Glean RBAC", _A, 0.2),
            ("chunk-semantic-splitter", "Sliding Token Chunker", "Overlap-preserving boundary window packer", "chunk_count", "full_document_coverage", "LangChain Splitter", _A, 0.3),
            ("citation-groundedness", "Citation Groundedness Check", "Lexical claim-evidence coverage ratio", "groundedness_score", "score_in_0_1", "TruLens", _A, 0.3),
            ("multihop-bridge-finder", "Multi-Hop Entity Bridge", "BFS shortest relationship bridge length", "bridge_hops", "shortest_path_minimal", "GraphRAG", _A, 0.4),
        ),
    ),
    (
        "D13",
        "OmniRoute Gateway & Guardrails",
        MasteryLevel.LEVEL_3_COGNITIVE,
        CoreAlignment.DUAL_CORE,
        (
            ("tier-cascade-router", "Tier Cascade LLM Router", "Complexity vs SLA model tier selector", "selected_tier_cost", "latency_sla_satisfied", "OpenRouter", _A, 0.2),
            ("carbon-latency-arbitrage", "Cost-Latency-Carbon Router", "Normalized multi-objective scalarization", "pareto_score", "all_weights_sum_1", "WattTime AI", _A, 0.3),
            ("prompt-injection-shield", "Prompt Injection Firewall", "Heuristic override & delimiter trap scorer", "blocked_threats", "high_risk_prompts_blocked", "Lakera Guard", _A, 0.2),
            ("pii-regex-redactor", "Inline PII Redactor", "Email, phone & secret token scrubbing", "redacted_tokens", "zero_raw_email_retained", "Microsoft Presidio", _A, 0.2),
            ("schema-json-enforcer", "Strict JSON Schema Gate", "Required field & type conformance verifier", "validated_fields", "schema_contract_100pct", "Outlines", _A, 0.2),
            ("token-quota-governor", "Tenant Token Quota Gate", "Sliding consumption vs hard monthly limit", "tokens_remaining", "never_exceeds_hard_cap", "LiteLLM Proxy", _A, 0.2),
            ("kl-drift-sentinel", "Production Drift Sentinel", "Bin-wise relative entropy shift monitor", "drift_nats", "non_negative_divergence", "Arize AI", _A, 0.3),
            ("inter-rater-qa-judge", "Multi-Judge QA Consensus", "Pairwise Cohen/agreement quorum scorer", "agreement_pct", "agreement_ge_target", "Scale Eval", _A, 0.3),
            ("eval-golden-harness", "Golden Regression Scorer", "Exact win/tie/loss delta vs baseline set", "pass_rate_pct", "zero_regression_confirmed", "Braintrust", _A, 0.4),
            ("redteam-fuzz-probe", "Adversarial Boundary Probe", "Fuzz payload sanitization coverage check", "defense_rate_pct", "all_probes_accounted", "Garak", _A, 0.4),
        ),
    ),
    (
        "D14",
        "Autonomous Swarms & Self-Healing",
        MasteryLevel.LEVEL_3_COGNITIVE,
        CoreAlignment.DUAL_CORE,
        (
            ("kahn-swarm-dag", "Kahn Swarm DAG Executor", "Topological dependency execution planner", "nodes_scheduled", "topological_order_complete", "LangGraph", _A, 0.3),
            ("byzantine-agent-vote", "N-of-M Byzantine Consensus", "Supermajority signed action vote counter", "votes_cast", "quorum_threshold_checked", "OmniSwarm Mesh", _G, 0.3),
            ("contract-net-bidder", "Contract-Net Task Bidder", "Agent capability/load auction matcher", "matched_tasks", "every_task_assigned_valid", "FIPA ContractNet", _A, 0.4),
            ("welford-anomaly-watch", "Welford Streaming Watch", "Online exact variance & Z-score detector", "z_score", "variance_non_negative", "Datadog Watchdog", _A, 0.2),
            ("rca-trace-correlator", "Span Trace Root-Cause", "Deepest failing span attribution finder", "root_error_hops", "culprit_span_isolated", "Jaeger Analytics", _A, 0.3),
            ("closed-loop-healer", "Closed-Loop Self-Healer", "Rollback-safe remediation action chooser", "healed_actions", "rollback_plan_attached", "PagerDuty AIOps", _G, 0.3),
            ("mcts-puct-reasoner", "MCTS PUCT Tree Search", "UCB/PUCT exploitation vs exploration value", "puct_best_value", "visit_counts_consistent", "AlphaZero Search", _A, 0.5),
            ("ast-mutation-repair", "Python AST Code Auditor", "Safe AST function complexity checker", "functions_audited", "valid_python_ast_parsed", "SonarQube", _A, 0.4),
            ("durable-saga-journal", "Durable Forward/Back Saga", "Forward log & reverse compensation trace", "compensated_steps", "saga_atomicity_preserved", "Temporal Saga", _A, 0.3),
            ("timing-wheel-cron", "Hierarchical Timing Wheel", "O(1) slot modulo deadline scheduling", "scheduled_timers", "slot_bounds_valid", "HashedWheelTimer", _A, 0.2),
        ),
    ),
    (
        "D15",
        "Symbolic AI, Causal & Liquid ODEs",
        MasteryLevel.LEVEL_3_COGNITIVE,
        CoreAlignment.DUAL_CORE,
        (
            ("liquid-ode-stepper", "Liquid Time-Constant ODE", "RK4 continuous-time neuron integrator", "final_state", "bounded_ode_trajectory", "Liquid AI", _A, 0.5),
            ("symbolic-ast-regressor", "Symbolic Physics Regressor", "Candidate equation MSE vs AST parsimony", "fit_r2", "complexity_pareto_valid", "PySR / Eureqa", _A, 0.5),
            ("bayesian-ucb1-planner", "UCB1 Acquisition Planner", "Upper Confidence Bound arm selector", "selected_arm", "finite_regret_bound", "Optuna / Ax", _A, 0.3),
            ("do-calculus-adjuster", "Causal Backdoor Adjuster", "Stratified backdoor causal ATE estimator", "causal_ate", "stratum_weights_sum_1", "DoWhy", _A, 0.4),
            ("shannon-info-gain", "Entropy Information Gain", "Parent minus weighted child entropy split", "info_gain_bits", "gain_non_negative", "XGBoost Split", _A, 0.3),
            ("kalman-1d-tracker", "1D Kalman State Filter", "Predict-update covariance shrinkage", "posterior_variance", "covariance_decreases", "FilterPy", _A, 0.2),
            ("spectral-fft-harmonics", "Discrete Fourier Analyzer", "Real DFT harmonic magnitude spectrum", "peak_magnitude", "parseval_energy_conserved", "SciPy FFT", _A, 0.5),
            ("lyapunov-stability", "Discrete Lyapunov Verifier", "Spectral contraction factor check rho < 1", "spectral_radius", "asymptotic_stability_held", "MATLAB Control", _A, 0.3),
            ("conformal-prediction", "Conformal Quantile Band", "Finite-sample empirical coverage guarantee", "coverage_prob", "coverage_ge_target", "MAPIE", _A, 0.3),
            ("shapley-coalition-value", "Shapley Fair Attribution", "Exact marginal contribution averaging", "shapley_sum", "efficiency_axiom_exact", "SHAP Kernel", _A, 0.4),
        ),
    ),
    # =========================================================================
    # LEVEL 4 — CORE BETA: AETHER RESILIENCE, LOGISTICS & ROBOTICS (#151 - #200)
    # =========================================================================
    (
        "D16",
        "Aether Hazards & Geo-Resilience",
        MasteryLevel.LEVEL_4_CORE_BETA,
        CoreAlignment.CORE_BETA,
        (
            ("wgs84-haversine-grid", "WGS84 Haversine Engine", "Spherical earth geodesic distance solver", "distance_km", "symmetric_metric_inequality", "PostGIS Geo", _A, 0.2),
            ("sentinel-sar-flood", "Sentinel-1 SAR Flood Mask", "Water dB backscatter threshold classifier", "flooded_pct", "ratio_bounded_0_100", "Copernicus EMS", _A, 0.3),
            ("seismic-pga-attenuation", "Seismic PGA Attenuation", "Magnitude & distance peak accel model", "pga_g", "monotone_distance_decay", "USGS ShakeMap", _A, 0.3),
            ("relief-bipartite-alloc", "Relief Shelter Allocator", "Capacity-constrained nearest shelter match", "sheltered_population", "shelter_capacity_never_exceeded", "Palantir Aid", _G, 0.5),
            ("infra-cascade-graph", "Critical Infra Cascade", "BFS outage propagation across grid nodes", "affected_nodes", "cascade_reach_bounded", "Aether Fabric", _A, 0.3),
            ("wildfire-rothermel-spread", "Wildfire Spread Velocity", "Wind-slope weighted fire front rate", "spread_m_per_min", "non_negative_spread_rate", "BehavePlus", _A, 0.3),
            ("cyclone-surge-model", "Cyclone Storm Surge", "Pressure deficit & wind surge height", "surge_meters", "monotonic_with_pressure_drop", "NOAA SLOSH", _A, 0.3),
            ("drought-spi-index", "Standardized Precip Index", "Rainfall anomaly standardized Z-score", "spi_zscore", "finite_hydrological_index", "NDMC Drought", _A, 0.2),
            ("emergency-airdrop-vrp", "UAV Relief Airdrop Planner", "Payload & battery range sortie count", "sorties_required", "payload_cap_respected", "Zipline Ops", _G, 0.4),
            ("triage-qsofa-router", "Field qSOFA Triage Router", "Respiratory/SBP/GCS bedside score", "qsofa_score", "score_integer_in_0_3", "WHO Emergency", _A, 0.2),
        ),
    ),
    (
        "D17",
        "Supply Chain & Quick-Commerce",
        MasteryLevel.LEVEL_4_CORE_BETA,
        CoreAlignment.CORE_BETA,
        (
            ("eoq-lot-optimizer", "EOQ Inventory Optimizer", "Classic Wilson square-root optimal lot", "eoq_units", "holding_eq_ordering_cost", "SAP IBP", _A, 0.2),
            ("safety-stock-rop", "Safety Stock Reorder Point", "Demand-lead-time variance buffer calc", "reorder_point_units", "rop_ge_expected_demand", "BlueYonder", _A, 0.2),
            ("littles-law-wip", "Little's Law Flow Analyzer", "L = lambda * W throughput equilibrium", "wip_units", "littles_identity_exact", "Kinaxis", _A, 0.2),
            ("abc-xyz-matrix", "ABC-XYZ Inventory Matrix", "Pareto value & CV demand classification", "a_class_value_pct", "pareto_share_in_0_100", "NetSuite WMS", _A, 0.3),
            ("bullwhip-variance-damp", "Bullwhip Ratio Dampener", "Order vs demand variance amplification ratio", "bullwhip_ratio", "damping_reduces_ratio", "o9 Solutions", _A, 0.3),
            ("darkstore-wave-pick", "Dark-Store Wave Picker", "Manhattan aisle sweep pickup tour distance", "pick_distance_m", "all_skus_visited", "Blinkit Ops", _A, 0.4),
            ("coldchain-arrhenius", "Cold-Chain Arrhenius Decay", "Temperature excursion kinetic shelf-life", "remaining_shelf_pct", "monotone_temperature_decay", "Sensitech", _A, 0.3),
            ("otif-vendor-scorecard", "OTIF SLA Penalty Engine", "On-Time-In-Full ratio & rebate deduction", "otif_pct", "ratio_bounded_0_100", "Project44", _A, 0.2),
            ("port-congestion-reroute", "Maritime Port Rerouter", "Sailing + dwell + demurrage min-cost path", "selected_route_cost", "min_cost_path_chosen", "Flexport", _A, 0.4),
            ("reverse-rma-disposition", "Reverse RMA Disposition", "Net recovery value comparator", "net_recovery_usd", "optimal_disposition_chosen", "Optoro", _A, 0.2),
        ),
    ),
    (
        "D18",
        "Smart Grids, CleanTech & Carbon",
        MasteryLevel.LEVEL_4_CORE_BETA,
        CoreAlignment.CORE_BETA,
        (
            ("vpp-merit-dispatch", "VPP Merit-Order Dispatcher", "Sorted marginal-cost generator stack", "total_dispatch_cost", "supply_meets_demand_mw", "Tesla Autobidder", _G, 0.4),
            ("battery-arb-scheduler", "BESS Price Arbitrage", "Round-trip efficiency peak-trough margin", "net_arb_profit_usd", "soc_within_0_100pct", "Fluence Mosaic", _G, 0.3),
            ("scope123-lca-ledger", "Scope 1-2-3 Carbon Ledger", "BOM activity x emission factor CO2e total", "total_kg_co2e", "non_negative_emissions", "Watershed", _A, 0.3),
            ("duck-curve-ramp", "Solar Duck-Curve Ramper", "Net evening ramp MW & reserve margin", "peak_ramp_mw_hr", "spinning_reserve_sufficient", "CAISO Planner", _A, 0.3),
            ("ev-v2g-charger-mux", "Feeder-Capped EV Charger", "Transformer amp-limit fair rate allocator", "allocated_kw", "total_load_le_feeder_cap", "Ampeco", _A, 0.3),
            ("microgrid-island-sync", "Microgrid Droop Controller", "Power-frequency droop steady-state delta", "frequency_hz", "freq_within_nominal_band", "Schneider Microgrid", _A, 0.3),
            ("green-ppa-hedge", "Renewable PPA Settlement", "CfD strike price vs spot settlement net", "settlement_delta_usd", "cfd_identity_exact", "LevelTen", _G, 0.3),
            ("carbon-border-cbam", "EU CBAM Tariff Estimator", "Embedded emissions excess x EUA price", "cbam_liability_eur", "zero_liability_below_benchmark", "CarbonChain", _A, 0.3),
            ("chiller-cop-tuner", "Data-Center PUE & COP", "Total facility IT power & chiller efficiency", "pue_ratio", "pue_strictly_ge_1", "Vertiv Ops", _A, 0.2),
            ("curtailment-miner-mux", "Curtailed Power Router", "Negative-LMP flexible load diversion MW", "absorbed_mwh", "absorption_le_curtailment", "Lancium", _A, 0.3),
        ),
    ),
    (
        "D19",
        "Robotics, Fleets & Kinematics",
        MasteryLevel.LEVEL_4_CORE_BETA,
        CoreAlignment.CORE_BETA,
        (
            ("two-bone-3d-ik", "2-Bone Analytical IK", "Law of Cosines elbow/shoulder joint angles", "reach_error_mm", "forward_kinematics_matches_target", "MoveIt!", _A, 0.3),
            ("lipm-zmp-humanoid", "Humanoid LIPM ZMP Control", "Zero-Moment Point & Capture Point stability", "zmp_margin_m", "zmp_inside_support_polygon", "Boston Dynamics", _G, 0.3),
            ("spacetime-astar-mapf", "Space-Time A* MAPF", "2D grid collision-free path length solver", "path_steps", "path_reaches_goal_collision_free", "AutoStore", _A, 0.5),
            ("min-jerk-drone-spline", "Min-Jerk Drone Trajectory", "Quintic polynomial zero-vel/acc spline", "peak_jerk", "boundary_conditions_exact", "PX4 Offboard", _A, 0.4),
            ("icp-2d-odometry", "2D ICP Scan Alignment", "Point-cloud centroid translation recovery", "alignment_rmse", "error_reduced_after_align", "ROS2 SLAM", _A, 0.4),
            ("vrp-2opt-dispatcher", "2-Opt Fleet Route Optimizer", "Tour uncrossing swap distance minimizer", "tour_distance", "2opt_never_worsens_tour", "OR-Tools", _A, 0.5),
            ("bim-lidar-progress", "BIM vs LiDAR Progress", "Voxel grid overlap completion percentage", "completion_pct", "ratio_bounded_0_100", "OpenSpace", _A, 0.3),
            ("ndvi-agronomy-calc", "Hyperspectral NDVI Engine", "(NIR - Red) / (NIR + Red) vigor index", "ndvi_index", "ndvi_in_minus1_1", "John Deere Ops", _A, 0.2),
            ("m-m-c-queue-roster", "Erlang-C Staffing Queue", "Multi-server queuing delay & shift sizer", "utilization_rho", "stability_rho_lt_1", "Deputy / Workday", _A, 0.3),
            ("oee-sixsigma-cpk", "Six-Sigma OEE & Cpk", "Availability x Perf x Quality & spec Cpk", "cpk_index", "oee_in_0_1", "Siemens MindSphere", _A, 0.2),
        ),
    ),
    (
        "D20",
        "Spatial Computing & Real-Time DSP",
        MasteryLevel.LEVEL_4_CORE_BETA,
        CoreAlignment.CORE_BETA,
        (
            ("ray-aabb-cad", "Kay-Kajiya 3D Ray-AABB", "Parametric ray-box entry/exit slab solver", "t_hit", "tmin_le_tmax_when_hit", "Onshape Kernel", _A, 0.2),
            ("verlet-ecs-physics", "Symplectic Verlet Physics", "Harmonic step integration & energy drift", "total_energy", "symplectic_energy_bounded", "Bevy / Havok", _A, 0.3),
            ("gaussian-splat-sort", "3D Gaussian Splat Alpha", "Depth-sorted front-to-back transmittance", "composited_luminance", "transmittance_in_0_1", "Luma WebGPU", _A, 0.4),
            ("biquad-iir-dsp", "Audio Biquad IIR Filter", "2nd-order difference equation gain check", "output_rms", "bibo_pole_stability_held", "WebAudio DSP", _A, 0.3),
            ("cassowary-layout-box", "Constraint UI Layout Solver", "Priority weighted container width fit", "allocated_px", "children_fit_parent_width", "Yoga / Cassowary", _A, 0.2),
            ("dirty-rect-compositor", "Dirty-Rect Tile Diff", "Damaged pixel bounding union & blit ratio", "blit_savings_pct", "union_covers_all_dirty_tiles", "Chromium Viz", _A, 0.3),
            ("gop-timeline-cutter", "KeyFrame GOP Cutter", "Frame-accurate cut snapped to IDR boundary", "snapped_frame_idx", "cut_aligned_to_keyframe", "FFmpeg Muxer", _A, 0.2),
            ("frustum-cull-lod", "Frustum Cull & LOD Select", "Bounding-sphere depth distance LOD level", "lod_level", "lod_within_range", "Unreal Nanite", _A, 0.2),
            ("shader-dag-compiler", "Shader Graph Evaluator", "Topological uniform & node dependency eval", "evaluated_nodes", "no_shader_cycle", "Substance Graph", _A, 0.3),
            ("webrtc-rfc3550-jitter", "RFC-3550 Jitter Estimator", "Interarrival EWMA packet jitter smoothing", "jitter_ms", "jitter_non_negative", "LiveKit", _A, 0.2),
        ),
    ),
    # =========================================================================
    # LEVEL 5 — FRONTIER DEEP-TECH: BIO, SILICON, SPACE & QUANTUM (#201 - #250)
    # =========================================================================
    (
        "D21",
        "Computational Bio & Genomics",
        MasteryLevel.LEVEL_5_FRONTIER,
        CoreAlignment.DUAL_CORE,
        (
            ("nussinov-rna-folder", "Nussinov O(N^3) RNA Folder", "DP complementary base-pair maximizer", "max_base_pairs", "pairs_non_overlapping", "ViennaRNA", _A, 1.0),
            ("smith-waterman-align", "Smith-Waterman Aligner", "Local sequence DP score matrix", "alignment_score", "score_non_negative", "Illumina DRAGEN", _A, 0.6),
            ("lennard-jones-dock", "Lennard-Jones 12-6 Docking", "Van der Waals atomic repulsion/attraction", "interaction_energy", "minimum_at_r_eq_pow2_1_6", "AlphaFold Dock", _A, 0.3),
            ("rk4-pkpd-twocomp", "RK4 PK/PD Drug Kinetics", "2-compartment plasma/tissue ODE solver", "plasma_conc_mg_l", "mass_conservation_positive", "NONMEM", _A, 0.4),
            ("sir-epidemic-r0", "SIR Compartmental Solver", "Fixed-population epidemiological trajectory", "infected_peak", "s_plus_i_plus_r_invariant", "BlueDot Model", _A, 0.4),
            ("codon-cai-optimizer", "mRNA Codon CAI Optimizer", "Geometric mean codon adaptation score", "cai_score", "cai_strictly_in_0_1", "Moderna Designer", _A, 0.3),
            ("teager-neural-spike", "Teager Spike Energy", "Instantaneous Psi[x] spike peak detector", "detected_spikes", "noise_floor_thresholded", "NeuroLink DSP", _A, 0.3),
            ("ct-hounsfield-seg", "3D CT Hounsfield Segmenter", "HU window voxel tissue segmentation", "bone_voxel_count", "counts_partition_volume", "3D Slicer", _A, 0.3),
            ("biomarker-trial-match", "Genomic Trial Eligibility", "Mutation panel inclusion/exclusion matcher", "eligible_ratio_pct", "exclusion_takes_precedence", "Tempus Trial", _A, 0.2),
            ("icd10-edi837-scrub", "EDI-837 Claim Scrubber", "Procedure-diagnosis pair rule validator", "clean_claim_rate", "rate_in_0_100", "Waystar", _A, 0.2),
        ),
    ),
    (
        "D22",
        "Semiconductor EDA & Lithography",
        MasteryLevel.LEVEL_5_FRONTIER,
        CoreAlignment.CORE_ALPHA,
        (
            ("hpwl-cell-placer", "VLSI Analytical HPWL", "Half-perimeter netlist wirelength minimizer", "total_hpwl_um", "non_negative_wirelength", "Synopsys ICC2", _A, 0.3),
            ("highna-euv-rayleigh", "High-NA EUV Resolution", "Rayleigh k1*lambda/NA critical dimension", "min_cd_nm", "dof_and_cd_positive", "ASML Litho", _A, 0.2),
            ("boolean-sat-miter", "RTL Equivalence XOR Miter", "Truth-table XOR equivalence proof", "equivalent_outputs", "miter_output_always_zero", "Cadence Conformal", _A, 0.3),
            ("sta-static-timing", "Static Timing Slack STA", "DAG arrival vs required timing slack", "worst_slack_ps", "timing_met_slack_ge_0", "PrimeTime", _A, 0.3),
            ("noc-wormhole-router", "2D Mesh XY NoC Router", "Deadlock-free dimension-order hop latency", "mesh_hops", "minimal_manhattan_hops", "Arteris FlexNoC", _A, 0.2),
            ("sram-yield-ecc", "SECDED (72,64) SRAM Yield", "Binomial bit-repair die yield improvement", "repaired_yield_pct", "ecc_yield_ge_raw_yield", "Arm Memory Compiler", _A, 0.3),
            ("ir-drop-powergrid", "Power-Grid IR Drop", "Nodal resistive voltage drop check", "worst_ir_drop_mv", "rail_voltage_within_budget", "Ansys RedHawk", _A, 0.3),
            ("clock-tree-skew", "H-Tree Elmore Skew", "Balanced sink path delay spread", "clock_skew_ps", "skew_bounded_within_limit", "Innovus CTS", _A, 0.3),
            ("opc-mask-fracture", "OPC Polygon Shot Fracture", "Manhattan rectangle e-beam shot counter", "mask_shots", "polygon_area_preserved", "Calibre OPC", _A, 0.3),
            ("chiplet-ucie-bw", "UCIe Shoreline Bandwidth", "Die-edge bump pitch & lane Gbps total", "shoreline_gbps_mm", "thermal_density_checked", "UCIe Analyzer", _A, 0.2),
        ),
    ),
    (
        "D23",
        "Aerospace, Orbital & Laser Mesh",
        MasteryLevel.LEVEL_5_FRONTIER,
        CoreAlignment.CORE_BETA,
        (
            ("j2-nodal-precession", "J2 Sun-Sync Nodal Drift", "Earth oblateness RAAN precession solver", "raan_deg_per_day", "sun_sync_0_9856_matched", "STK Orbital", _A, 0.2),
            ("hohmann-delta-v", "Hohmann Transfer Delta-V", "Two-burn vis-viva orbital transfer solver", "total_delta_v_mps", "vis_viva_energy_conserved", "GMAT", _A, 0.2),
            ("leo-fso-laser-mesh", "LEO Optical Laser Mesh", "Vacuum c=299792km/s hop vs subsea latency", "rtt_ms", "faster_than_fiber_index", "Starlink Laser", _A, 0.3),
            ("cr3bp-jacobi-halo", "Cislunar CR3BP Jacobi", "Restricted 3-body effective potential", "jacobi_constant", "energy_integral_finite", "NASA Copernicus", _A, 0.3),
            ("tsiolkovsky-staging", "Tsiolkovsky Staging Solver", "Multi-stage ideal rocket equation delta-v", "stage_delta_v_mps", "payload_fraction_in_0_1", "RocketLab Sim", _A, 0.2),
            ("link-budget-ka", "Ka-Band RF Link Budget", "Friis FSPL + antenna gain + rain fade", "link_margin_db", "eb_n0_exceeds_threshold", "SatMaster", _A, 0.2),
            ("kalman-attitude-ekf", "Attitude Star-Tracker EKF", "Sensor noise covariance gain reduction", "attitude_sigma_arcsec", "posterior_variance_smaller", "GNC Flight Core", _A, 0.3),
            ("debris-conjunction", "Orbital Conjunction Pc", "2D B-plane Gaussian collision probability", "collision_prob", "probability_in_0_1", "LeoLabs", _A, 0.3),
            ("reentry-heatflux", "Sutton-Graves Heat Flux", "Convective stagnation heating W/cm^2", "peak_flux_w_cm2", "heatshield_limit_checked", "CBAERO", _A, 0.2),
            ("bvlos-corridor-atc", "4D BVLOS Air Corridor", "Voxel-time separation conflict checker", "conflict_free_slots", "zero_horizontal_vertical_overlap", "AirMap UTM", _A, 0.3),
        ),
    ),
    (
        "D24",
        "Fusion Plasma & Thermodynamics",
        MasteryLevel.LEVEL_5_FRONTIER,
        CoreAlignment.CORE_BETA,
        (
            ("lawson-triple-product", "Lawson Ignition Criterion", "n * T * tau_E D-T ignition threshold", "triple_product", "ignition_q_computed", "ITER PCS", _A, 0.2),
            ("tokamak-q95-safety", "Tokamak q95 Kink Guard", "Cylindrical helical field edge safety q95", "q95_value", "kink_stable_q95_ge_2", "SPARC Plasma", _A, 0.2),
            ("magnetic-beta-troyon", "Troyon Beta-N Limit", "Normalized plasma vs magnetic pressure", "beta_n", "below_troyon_limit_3_5", "JET Control", _A, 0.2),
            ("fourier-mhd-advect", "Spectral Viscous MHD", "Wave damping energy dissipation step", "kinetic_energy", "dissipative_energy_non_increasing", "M3D-C1 Light", _A, 0.4),
            ("carnot-rankine-cycle", "Carnot-Rankine Bounds", "Second-law thermal ceiling vs real cycle", "thermal_efficiency", "efficiency_le_carnot_bound", "Aspen Cycle", _A, 0.2),
            ("neutron-flux-shield", "14MeV Neutron Attenuation", "Beer-Lambert shield thickness attenuation", "transmitted_flux_pct", "dose_below_shield_limit", "OpenMC Light", _A, 0.2),
            ("cryo-sc-quench", "REBCO Magnet Quench", "Hotspot Miits energy dump integral check", "peak_hotspot_k", "below_coil_damage_temp", "CFS MagnetSim", _G, 0.3),
            ("geothermal-egc-flow", "Darcy Fracture Drawdown", "Permeability pressure-drop flow solver", "thermal_mw", "pressure_drop_positive", "Fervo GeoSim", _A, 0.3),
            ("electrolysis-lcoh", "PEM Electrolyzer LCOH", "Stack efficiency & $/kg green hydrogen", "lcoh_usd_per_kg", "energy_ge_hhv_39_4_kwh", "Nel Hydrogen", _A, 0.2),
            ("laser-icf-gain", "Inertial Fusion Gain", "Target gain Q_target & capsule coupling", "fusion_gain_q", "energy_balance_finite", "NIF Hydra Light", _A, 0.2),
        ),
    ),
    (
        "D25",
        "Quantum Simulation & QEC",
        MasteryLevel.LEVEL_5_FRONTIER,
        CoreAlignment.DUAL_CORE,
        (
            ("statevector-qsim", "Exact Qubit Statevector", "Unitary H/X/CNOT Born probability sim", "total_probability", "unitary_norm_equals_1", "IBM Qiskit", _A, 0.4),
            ("surface-code-mwpm", "Surface Code Syndrome", "d x d stabilizer check & defect pairing", "decoded_defects", "even_syndrome_parity_paired", "PyMatching", _A, 0.5),
            ("crank-nicolson-qm", "Unitary Tunneling Solver", "Crank-Nicolson norm-conserving wavepacket", "wave_norm", "unitarity_preserved_1", "QuTiP Light", _A, 0.8),
            ("vqe-hamiltonian-ev", "Ising VQE Expectation", "Variational Pauli ZZ+X energy evaluation", "ground_energy_ev", "rayleigh_ritz_bound_held", "PennyLane", _A, 0.4),
            ("qkd-bb84-qber", "BB84 QKD Error Bound", "Basis-sifted key & Shor-Preskill 11% QBER", "qber_pct", "secure_key_below_11pct_qber", "ID Quantique", _A, 0.3),
            ("shor-period-order", "Modular Order Finder", "Period r of a^x mod N & non-trivial gcd", "period_r", "pow_a_r_mod_n_eq_1", "Cirq Number", _A, 0.4),
            ("floquet-decoherence", "Lindblad T1/T2 Decay", "Amplitude/dephasing Bloch vector decay", "bloch_radius", "trace_positivity_r_le_1", "Stim / QuTiP", _A, 0.3),
            ("transmon-crosstalk", "Transmon Frequency Planner", "Lattice frequency spacing avoiding collisions", "min_detuning_mhz", "no_nearest_neighbor_collision", "Superstaq", _A, 0.3),
            ("bell-chsh-inequality", "CHSH Tsirelson Verifier", "Bell correlation S <= 2*sqrt(2) check", "chsh_s_value", "tsirelson_bound_2sqrt2_held", "BellBench", _A, 0.2),
            ("holographic-entropy", "Bekenstein & Margolus Bound", "Landauer/Bekenstein physical ops ceiling", "max_ops_per_sec", "finite_physical_bound", "Ultimate Laptop", _A, 0.2),
        ),
    ),
    # =========================================================================
    # LEVEL 6 — APEX COSMOS: TRANSCENDENT META-OS & SYNTHESIS (#251 - #300)
    # =========================================================================
    (
        "D26",
        "Cloud FinOps & Sovereign K8s",
        MasteryLevel.LEVEL_6_APEX_COSMOS,
        CoreAlignment.CORE_ALPHA,
        (
            ("ffd-pod-binpacker", "First-Fit Pod Binpacker", "Multi-resource CPU/RAM node consolidation", "nodes_used", "node_capacity_never_exceeded", "Cast AI", _A, 0.3),
            ("firecracker-cow-pool", "MicroVM Warm Pool", "CoW snapshot pool cold-start reduction", "cold_start_ms", "warm_hit_beats_cold_sla", "AWS Lambda Snap", _A, 0.2),
            ("terraform-state-merkle", "IaC Merkle Drift Diff", "Deterministic state tree drift counter", "drifted_resources", "drift_detected_accurately", "Terraform Cloud", _A, 0.3),
            ("ebpf-flow-collector", "eBPF RingBuffer Quantiles", "Streaming socket P95/P99 latency check", "ebpf_p99_us", "quantiles_monotone", "Cilium Hubble", _A, 0.3),
            ("oci-layer-dedup", "OCI Registry Deduplicator", "Digest union unique layer byte savings", "egress_saved_pct", "unique_layers_preserved", "Harbor / Dragonfly", _A, 0.2),
            ("finops-spot-arbitrage", "Spot Preemption Arbitrage", "Interruption-adjusted effective $/vCPU", "cost_savings_pct", "savings_within_risk_budget", "Spot.io", _A, 0.3),
            ("jit-capability-vault", "JIT Capability Lease", "Time-bounded TTL token & revocation", "active_leases", "expired_leases_rejected", "StrongDM", _G, 0.2),
            ("chaos-canary-judge", "Canary Auto-Rollback Judge", "Error-rate & p99 canary promotion gate", "canary_promoted", "unhealthy_canary_blocked", "Argo Rollouts", _G, 0.2),
            ("waf-zscore-anomaly", "WAF Behavioral Rate Guard", "Rolling baseline Z-score spike blocker", "anomaly_zscore", "threshold_trigger_clean", "Cloudflare WAF", _A, 0.2),
            ("secrets-rotation-dag", "Zero-Downtime Key Rotator", "Dual-valid overlap phase rotation DAG", "rotated_keys", "zero_auth_gap_overlap", "Vault Dynamic", _G, 0.3),
        ),
    ),
    (
        "D27",
        "Cosmology & Extreme Relativistic Limits",
        MasteryLevel.LEVEL_6_APEX_COSMOS,
        CoreAlignment.CORE_BETA,
        (
            ("flrw-hubble-age", "FLRW Lambda-CDM Integrator", "Simpson integral cosmic age (Gyr)", "universe_age_gyr", "age_near_13_8_gyr", "Astropy Cosmol", _A, 0.4),
            ("einstein-deflection", "Gravitational Lensing Angle", "Weak-field 4GM / (c^2 b) arcseconds", "deflection_arcsec", "positive_lensing_angle", "Lenstronomy", _A, 0.2),
            ("kerr-ergosphere-bz", "Kerr Penrose BZ Extractor", "Dimensionless spin a* < 1 energy ceiling", "bz_efficiency_pct", "penrose_limit_29pct_held", "EHT GRMHD", _A, 0.2),
            ("matrioshka-landauer", "Matrioshka Landauer Shells", "Thermal Landauer k_B T ln2 ops cascade", "shell_bits_per_s", "carnot_cascade_conserved", "Future AstroSim", _A, 0.3),
            ("relativistic-doppler", "0.2c Sail Lorentz Solver", "Special relativity gamma & Doppler shift", "lorentz_gamma", "gamma_strictly_ge_1", "Breakthrough Starshot", _A, 0.2),
            ("schwarzschild-clock", "Orbital GR/SR Clock Drift", "Combined SR time-dilation & GR blueshift", "net_drift_us_per_day", "gps_38us_benchmark_matched", "GPS Control", _A, 0.2),
            ("alcubierre-metric-tensor", "York Extrinsic Metric Check", "Shift gradient smoothness diagnostic", "peak_expansion_theta", "c_infinity_smooth_bound", "WarpField Toolkit", _A, 0.3),
            ("pulsar-timing-array", "Hellings-Downs Cross-Corr", "Angular quadrupole GW correlation curve", "hd_correlation", "value_in_minus0_5_to_0_5", "NANOGrav", _A, 0.2),
            ("dyson-insolation-flux", "Inverse-Square Irradiance", "L/(4 pi r^2) flux & radiative Teq", "flux_w_per_m2", "1au_solar_const_near_1361", "NASA Radiative", _A, 0.2),
            ("shannon-channel-capacity", "Deep-Space Shannon Link", "B log2(1 + S/N) error-free capacity bps", "capacity_bps", "monotone_with_snr", "DSN Link Planner", _A, 0.2),
        ),
    ),
    (
        "D28",
        "Autonomous Company-OS & Capital",
        MasteryLevel.LEVEL_6_APEX_COSMOS,
        CoreAlignment.CORE_ALPHA,
        (
            ("oneperson-unicorn-kpi", "Autonomous Conglomerate KPI", "ARR per human & burn multiple leverage", "arr_per_human_usd", "leverage_strictly_positive", "HoldCo Benchmark", _A, 0.3),
            ("treasury-endowment-yield", "Treasury Yield Ladder", "Duration-weighted sovereign YTM allocator", "weighted_yield_pct", "weights_sum_to_1", "BlackRock Aladdin", _G, 0.3),
            ("swiss-holding-carveout", "Holding Intercompany Router", "Royalty & arm's-length transfer allocation", "retained_parent_usd", "subsidiary_flows_balance", "SAP Group", _G, 0.3),
            ("series-a-dilution-sim", "Post-Money Dilution Model", "Founder vs investor ownership after round", "founder_post_pct", "cap_table_sums_100pct", "Pulley", _A, 0.2),
            ("patent-claim-graph", "Patent Claim Coverage DAG", "Independent-dependent claim density check", "claim_coverage_score", "acyclic_claim_tree", "PatSnap", _A, 0.3),
            ("talent-ast-ranker", "Engineering Quality Ranker", "Complexity, test ratio & doc coverage", "quality_score", "score_bounded_0_100", "LinearB", _A, 0.3),
            ("b2b-sla-credits-engine", "Enterprise SLA Credits", "Monthly downtime seconds -> tier rebate", "credit_pct", "credit_capped_at_contract_max", "PagerDuty SLA", _A, 0.2),
            ("working-cap-cashcycle", "Cash Conversion Cycle", "CCC = DIO + DSO - DPO working-cap delta", "ccc_days", "cash_cycle_identity_exact", "Kyriba WorkingCap", _A, 0.2),
            ("consolidation-ifrs-fx", "IFRS Multi-Currency P&L", "Avg-rate P&L & closing-rate BS CTA roll", "consolidated_usd", "cta_balance_reconciled", "OneStream", _A, 0.3),
            ("board-pack-compiler", "Board Variance Pack", "Budget vs actuals variance bridge rollup", "ebitda_variance_usd", "actual_minus_budget_exact", "Pigment", _A, 0.3),
        ),
    ),
    (
        "D29",
        "Meta-Compilers & Self-Evolving Code",
        MasteryLevel.LEVEL_6_APEX_COSMOS,
        CoreAlignment.DUAL_CORE,
        (
            ("mutation-test-scorer", "AST Mutation Kill-Ratio", "Killed / (total - equivalent) mutants %", "mutation_score_pct", "score_bounded_0_100", "Mutmut", _A, 0.3),
            ("deadcode-reachability", "Call-Graph Reachability", "BFS reachable modules from entrypoint set", "reachability_pct", "reachable_le_total_nodes", "Vulture", _A, 0.3),
            ("dep-diamond-solver", "SemVer Diamond Resolver", "Backtracking constraint interval satisfier", "resolved_packages", "all_constraints_satisfied", "uv / PubGrub", _A, 0.4),
            ("abi-wire-compat", "Protobuf Wire Compatibility", "Tag conservation & breaking type guard", "compatible_fields", "no_tag_reassignment", "Buf CLI", _A, 0.3),
            ("invariant-fuzz-shrink", "Delta-Debug Failure Shrink", "Binary delta minimal failing slice search", "shrunk_length", "shrunk_le_original", "Hypothesis Shrink", _A, 0.4),
            ("cyclomatic-hotspot", "McCabe Complexity Hotspot", "Decision branch count x change frequency", "hotspot_risk_score", "complexity_ge_1", "Radon / CodeClimate", _A, 0.2),
            ("type-coverage-auditor", "AST Annotation Coverage", "Typed param/return ratio over signatures", "type_coverage_pct", "ratio_bounded_0_100", "Pyright Metrics", _A, 0.3),
            ("doc-claim-verifier", "Repo Reality Claim Guard", "Matches cited symbols/paths to repo index", "verified_claims_pct", "zero_unverified_paths", "TruthGate", _A, 0.3),
            ("sbom-spdx-sealer", "SPDX SHA-256 SBOM Sealer", "Canonical dependency graph digest sealer", "components_sealed", "deterministic_sbom_digest", "Syft / Chainguard", _A, 0.3),
            ("epoch-migration-planner", "Zero-Downtime Schema DAG", "Expand-migrate-contract step ordering", "migration_steps", "expand_precedes_contract", "Atlas Migrate", _A, 0.3),
        ),
    ),
    (
        "D30",
        "Unified Cosmos Synthesis & Prompt-OS",
        MasteryLevel.LEVEL_6_APEX_COSMOS,
        CoreAlignment.DUAL_CORE,
        (
            ("cosmos-300-orchestrator", "Cosmos-300 Level Scheduler", "Topological L1->L6 30-domain run scheduler", "domains_scheduled", "all_30_domains_covered", "Manual Scripts", _A, 0.3),
            ("pending-actions-enforcer", "PendingActionsQueue Guard", "Strict >$10k Gated Operation audit gate", "gated_rules_verified", "zero_unapproved_bypass", "Legacy RBAC", _G, 0.2),
            ("blake3-omni-sealer", "300-System Terminal Sealer", "Unbroken 300-link cryptographic digest", "links_verified", "terminal_chain_intact", "Static Checksums", _A, 0.3),
            ("glossary-linter", "GLOSSARY.md Term Linter", "Validates canonical terms vs drift phrases", "canonical_terms_matched", "vocabulary_alignment_100pct", "Ad-Hoc Docs", _A, 0.2),
            ("multi-harness-compiler", "V100,000 Prompt Compiler", "Builds cross-agent XML/MD contracts", "harnesses_targeted", "prompt_contract_complete", "Single Prompts", _A, 0.3),
            ("telemetry-jsonl-compactor", "EventBus JSONL Compactor", "Validates timestamp/payload JSONL integrity", "valid_events", "zero_corrupt_jsonl_lines", "Raw Logs", _A, 0.3),
            ("federated-kpi-synthesizer", "Dual-Core KPI Synthesizer", "Fuses Core Alpha & Core Beta health metrics", "composite_index", "revenue_vs_pipeline_distinct", "Siloed BI", _A, 0.3),
            ("live-readiness-prober", "SLA Health & DB Prober", "Checks liveness, DB selectivity & latency", "probe_pass_pct", "all_probes_healthy", "Manual Checks", _A, 0.2),
            ("sovereign-audit-exporter", "InfoSec Audit Exporter", "Deterministic evidence dossier integrity", "evidence_artifacts", "hash_manifest_complete", "PDF Exports", _A, 0.3),
            ("apex-singularity-transcender", "Apex Cosmos Transcender", "Synthesizes all 299 prior projects + L1-L6", "systems_unified", "cosmos_300_complete_invariant", "All Legacy Stacks", _A, 0.5),
        ),
    ),
)

COSMOS_300_CATALOG: Tuple[Project300Spec, ...] = tuple(
    Project300Spec(
        project_id=(domain_idx * 10) + item_idx + 1,
        slug=slug,
        name=name,
        level=level,
        domain_code=domain_code,
        domain_name=domain_name,
        core_alignment=core_alignment,
        governance=governance,
        algorithm=algorithm,
        metric_name=metric_name,
        invariant_name=invariant_name,
        displaces=displaces,
        sla_ms=sla_ms,
    )
    for domain_idx, (domain_code, domain_name, level, core_alignment, items) in enumerate(
        _DOMAIN_DEFINITIONS
    )
    for item_idx, (
        slug,
        name,
        algorithm,
        metric_name,
        invariant_name,
        displaces,
        governance,
        sla_ms,
    ) in enumerate(items)
)

PROJECT_BY_ID: Dict[int, Project300Spec] = {
    spec.project_id: spec for spec in COSMOS_300_CATALOG
}
PROJECT_BY_SLUG: Dict[str, Project300Spec] = {
    spec.slug: spec for spec in COSMOS_300_CATALOG
}
DOMAIN_SUMMARIES: Tuple[Dict[str, str], ...] = tuple(
    {
        "domain_code": code,
        "domain_name": dname,
        "level": lvl.value,
        "core_alignment": align.value,
        "project_count": str(len(items)),
    }
    for code, dname, lvl, align, items in _DOMAIN_DEFINITIONS
)


def get_project_spec(project_id: int) -> Project300Spec:
    """Return canonical specification for `project_id` in 1..300 or raise KeyError."""
    if project_id not in PROJECT_BY_ID:
        raise KeyError(f"Unknown Cosmos-300 project_id={project_id!r}; expected 1..300")
    return PROJECT_BY_ID[project_id]


def list_projects(
    level: Optional[str] = None,
    domain: Optional[str] = None,
    search: Optional[str] = None,
) -> List[Project300Spec]:
    """Filter Cosmos-300 projects cleanly by mastery level, domain code, or substring."""
    results = list(COSMOS_300_CATALOG)
    if level:
        norm_level = level.strip().upper()
        results = [p for p in results if p.level.value.upper() == norm_level]
    if domain:
        norm_domain = domain.strip().upper()
        results = [p for p in results if p.domain_code.upper() == norm_domain]
    if search:
        needle = search.strip().lower()
        results = [
            p
            for p in results
            if needle in p.slug.lower()
            or needle in p.name.lower()
            or needle in p.algorithm.lower()
            or needle in p.domain_name.lower()
        ]
    return results
