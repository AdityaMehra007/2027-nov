-- OMEGA-OS Production PostgreSQL 16 + pgvector Initialization Schema
-- 22 Production Tables (15 Core Control Plane & 6 Engines + 7 Engine 7 OMEGA-GOALS)
-- Strict omega_readonly role (5s statement_timeout, read-only tx, secret tables revoked) + Tenant RLS

CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'omega_readonly') THEN
        CREATE ROLE omega_readonly LOGIN PASSWORD 'omega_ro_change_me'
            NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT;
    END IF;
END $$;

ALTER ROLE omega_readonly SET statement_timeout = '5000ms';
ALTER ROLE omega_readonly SET default_transaction_read_only = on;

-- Core Tenant & Identity Tables
CREATE TABLE IF NOT EXISTS tenants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slug TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('ADMIN','OPERATOR','ANALYST','VIEWER')),
    department TEXT NOT NULL DEFAULT 'general',
    is_active BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Engine 1: Company & Market Intelligence Graph (4,500+ Ready)
CREATE TABLE IF NOT EXISTS companies (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    normalized_domain TEXT,
    industry TEXT,
    sub_industry TEXT,
    city TEXT,
    country TEXT DEFAULT 'India',
    headcount_band TEXT,
    funding_stage TEXT,
    website TEXT,
    tech_stack JSONB NOT NULL DEFAULT '[]'::jsonb,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    is_seed_data BOOLEAN NOT NULL DEFAULT false,
    search_tsv TSVECTOR GENERATED ALWAYS AS (
        to_tsvector('english', coalesce(name,'') || ' ' || coalesce(industry,'') || ' ' || coalesce(city,'') || ' ' || coalesce(funding_stage,''))
    ) STORED,
    embedding VECTOR(768),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (tenant_id, normalized_domain)
);
CREATE INDEX IF NOT EXISTS idx_companies_tsv ON companies USING GIN (search_tsv);
CREATE INDEX IF NOT EXISTS idx_companies_hnsw ON companies USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64);
CREATE INDEX IF NOT EXISTS idx_companies_facets ON companies (tenant_id, industry, city, funding_stage);

-- Engine 4: Citation-Grounded Hybrid RAG (Pre-Filtered RBAC)
CREATE TABLE IF NOT EXISTS documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    department TEXT NOT NULL DEFAULT 'general',
    filename TEXT NOT NULL,
    mime_type TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    page_count INT NOT NULL DEFAULT 1,
    uploaded_by UUID REFERENCES users(id),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS document_chunks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    document_id UUID NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    department TEXT NOT NULL,
    chunk_index INT NOT NULL,
    page_number INT NOT NULL DEFAULT 1,
    content TEXT NOT NULL,
    token_count INT NOT NULL DEFAULT 0,
    injection_flagged BOOLEAN NOT NULL DEFAULT false,
    search_tsv TSVECTOR GENERATED ALWAYS AS (to_tsvector('english', content)) STORED,
    embedding VECTOR(768),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_chunks_rbac ON document_chunks (tenant_id, department);
CREATE INDEX IF NOT EXISTS idx_chunks_tsv ON document_chunks USING GIN (search_tsv);
CREATE INDEX IF NOT EXISTS idx_chunks_hnsw ON document_chunks USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64);

CREATE TABLE IF NOT EXISTS semantic_cache_entries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    cache_key TEXT NOT NULL UNIQUE,
    query_text TEXT NOT NULL,
    response_json JSONB NOT NULL,
    embedding VECTOR(768),
    expires_at TIMESTAMPTZ NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Engine 2: Durable Crash-Resumable Multi-Agent Kernel + Trace Waterfall + Hash-Chained HITL
CREATE TABLE IF NOT EXISTS agent_runs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    trace_id TEXT NOT NULL,
    mission_type TEXT NOT NULL,
    goal TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('QUEUED','RUNNING','WAITING_APPROVAL','COMPLETED','FAILED','CANCELLED','BUDGET_EXCEEDED')),
    current_node TEXT,
    step_count INT NOT NULL DEFAULT 0,
    max_steps INT NOT NULL DEFAULT 15,
    total_tokens INT NOT NULL DEFAULT 0,
    total_cost_usd NUMERIC(10,6) NOT NULL DEFAULT 0,
    max_cost_usd NUMERIC(10,6) NOT NULL DEFAULT 0.25,
    state_snapshot JSONB NOT NULL DEFAULT '{}'::jsonb,
    final_output JSONB,
    error_message TEXT,
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_runs_status ON agent_runs (tenant_id, status, created_at DESC);

CREATE TABLE IF NOT EXISTS agent_steps (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    run_id UUID NOT NULL REFERENCES agent_runs(id) ON DELETE CASCADE,
    parent_step_id UUID REFERENCES agent_steps(id),
    step_index INT NOT NULL,
    node_name TEXT NOT NULL,
    agent_role TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('STARTED','SUCCEEDED','FAILED','PAUSED')),
    idempotency_key TEXT NOT NULL UNIQUE,
    input_payload JSONB NOT NULL DEFAULT '{}'::jsonb,
    output_payload JSONB NOT NULL DEFAULT '{}'::jsonb,
    prompt_version TEXT,
    model_id TEXT,
    prompt_tokens INT NOT NULL DEFAULT 0,
    completion_tokens INT NOT NULL DEFAULT 0,
    cost_usd NUMERIC(10,6) NOT NULL DEFAULT 0,
    latency_ms INT NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (run_id, step_index)
);

CREATE TABLE IF NOT EXISTS trace_spans (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    run_id UUID NOT NULL REFERENCES agent_runs(id) ON DELETE CASCADE,
    trace_id TEXT NOT NULL,
    span_id TEXT NOT NULL,
    parent_span_id TEXT,
    operation TEXT NOT NULL,
    start_ms INT NOT NULL,
    duration_ms INT NOT NULL,
    attributes JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS approval_requests (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    run_id UUID NOT NULL REFERENCES agent_runs(id) ON DELETE CASCADE,
    step_id UUID NOT NULL REFERENCES agent_steps(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    action_type TEXT NOT NULL,
    risk_level TEXT NOT NULL CHECK (risk_level IN ('LOW','MEDIUM','HIGH','CRITICAL')),
    proposed_payload JSONB NOT NULL,
    edited_payload JSONB,
    rationale TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING','APPROVED','REJECTED','EXPIRED')),
    decided_by UUID REFERENCES users(id),
    decision_note TEXT,
    prev_audit_hash TEXT,
    audit_hash TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    decided_at TIMESTAMPTZ
);

-- Engine 3: n8n Gateway & Dead-Letter Queue
CREATE TABLE IF NOT EXISTS n8n_workflows (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    slug TEXT NOT NULL,
    display_name TEXT NOT NULL,
    target_webhook_url TEXT NOT NULL,
    risk_level TEXT NOT NULL DEFAULT 'MEDIUM',
    node_catalog JSONB NOT NULL DEFAULT '[]'::jsonb,
    consecutive_failures INT NOT NULL DEFAULT 0,
    circuit_state TEXT NOT NULL DEFAULT 'CLOSED' CHECK (circuit_state IN ('CLOSED','OPEN','HALF_OPEN')),
    circuit_opened_at TIMESTAMPTZ,
    is_enabled BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (tenant_id, slug)
);

CREATE TABLE IF NOT EXISTS webhook_deliveries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workflow_id UUID NOT NULL REFERENCES n8n_workflows(id) ON DELETE CASCADE,
    idempotency_key TEXT NOT NULL UNIQUE,
    payload JSONB NOT NULL,
    http_status INT,
    response_body TEXT,
    attempt_count INT NOT NULL DEFAULT 1,
    status TEXT NOT NULL CHECK (status IN ('DELIVERED','FAILED','DLQ','REPLAYED')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Engine 5: BrandOps & Enterprise Dispatch Vertical
CREATE TABLE IF NOT EXISTS campaigns (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    brand_name TEXT NOT NULL,
    campaign_name TEXT NOT NULL,
    city TEXT NOT NULL,
    launch_date DATE NOT NULL,
    budget_inr NUMERIC(14,2) NOT NULL,
    spent_inr NUMERIC(14,2) NOT NULL DEFAULT 0,
    sla_tier TEXT NOT NULL DEFAULT 'P1',
    status TEXT NOT NULL DEFAULT 'ACTIVE',
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    is_seed_data BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS vendors (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    campaign_id UUID NOT NULL REFERENCES campaigns(id) ON DELETE CASCADE,
    vendor_name TEXT NOT NULL,
    category TEXT NOT NULL,
    quoted_inr NUMERIC(14,2) NOT NULL,
    actual_inr NUMERIC(14,2) NOT NULL DEFAULT 0,
    due_date DATE NOT NULL,
    deliverable_status TEXT NOT NULL DEFAULT 'IN_PROGRESS',
    contact_email TEXT,
    is_seed_data BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS sla_incidents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    campaign_id UUID NOT NULL REFERENCES campaigns(id) ON DELETE CASCADE,
    vendor_id UUID REFERENCES vendors(id),
    severity TEXT NOT NULL CHECK (severity IN ('SEV1','SEV2','SEV3')),
    summary TEXT NOT NULL,
    root_cause TEXT,
    resolved BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Engine 6: Golden Eval & OWASP Red-Team Telemetry
CREATE TABLE IF NOT EXISTS eval_runs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    git_commit TEXT NOT NULL,
    mode TEXT NOT NULL CHECK (mode IN ('deterministic','live')),
    model_id TEXT NOT NULL,
    summary_metrics JSONB NOT NULL,
    redteam_metrics JSONB NOT NULL,
    raw_report JSONB NOT NULL,
    passed_all_safety_gates BOOLEAN NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Engine 7: OMEGA-GOALS (Personal Career, Job Scout, Skill Matrix, Net Worth & Coach OS)
CREATE TABLE IF NOT EXISTS goal_horizons (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    horizon_code TEXT NOT NULL CHECK (horizon_code IN ('30D','90D','1Y','3Y','5Y','10Y','30Y')),
    pillar TEXT NOT NULL CHECK (pillar IN ('CAREER','TECHNICAL','ACADEMIC','FOUNDER','WEALTH','HEALTH_NETWORK')),
    title TEXT NOT NULL,
    metric_name TEXT NOT NULL,
    target_value NUMERIC(14,2) NOT NULL,
    current_value NUMERIC(14,2) NOT NULL DEFAULT 0,
    unit TEXT NOT NULL,
    deadline DATE NOT NULL,
    status TEXT NOT NULL DEFAULT 'IN_PROGRESS',
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS weekly_kpis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    week_start DATE NOT NULL,
    unaided_code_hours NUMERIC(6,2) NOT NULL DEFAULT 0,
    sql_dsa_solved INT NOT NULL DEFAULT 0,
    github_commits INT NOT NULL DEFAULT 0,
    precision_outreach_sent INT NOT NULL DEFAULT 0,
    interviews_completed INT NOT NULL DEFAULT 0,
    study_gpa_score NUMERIC(4,2) NOT NULL DEFAULT 0,
    savings_rate_pct NUMERIC(5,2) NOT NULL DEFAULT 0,
    notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS job_opportunities (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    company TEXT NOT NULL,
    role_title TEXT NOT NULL,
    source_platform TEXT NOT NULL,
    official_url TEXT UNIQUE NOT NULL,
    location TEXT NOT NULL,
    published_salary TEXT NOT NULL DEFAULT 'Not published',
    posted_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    fit_score INT NOT NULL CHECK (fit_score BETWEEN 0 AND 100),
    skill_gaps JSONB NOT NULL DEFAULT '[]'::jsonb,
    recommended_cv TEXT NOT NULL CHECK (recommended_cv IN ('CV-A','CV-B','CV-C')),
    stage TEXT NOT NULL DEFAULT 'DISCOVERED' CHECK (stage IN ('DISCOVERED','OUTREACH_DRAFTED','APPLIED','SCREENING','TECHNICAL','FINAL','OFFER','REJECTED','ARCHIVED')),
    custom_loom_url TEXT,
    referral_contact TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS interview_debriefs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    opportunity_id UUID NOT NULL REFERENCES job_opportunities(id) ON DELETE CASCADE,
    round_type TEXT NOT NULL,
    questions_asked JSONB NOT NULL DEFAULT '[]'::jsonb,
    self_score INT NOT NULL CHECK (self_score BETWEEN 1 AND 10),
    weakness_exposed TEXT NOT NULL,
    remediation_task TEXT NOT NULL,
    remediation_due_hours INT NOT NULL DEFAULT 48,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS skill_matrix (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    domain TEXT NOT NULL,
    subskill TEXT NOT NULL,
    stage_number INT NOT NULL CHECK (stage_number BETWEEN 1 AND 4),
    current_level NUMERIC(4,2) NOT NULL,
    target_level NUMERIC(4,2) NOT NULL,
    hours_logged NUMERIC(8,2) NOT NULL DEFAULT 0,
    target_hours NUMERIC(8,2) NOT NULL DEFAULT 40,
    proof_repo_url TEXT
);

CREATE TABLE IF NOT EXISTS net_worth_snapshots (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    snapshot_month DATE UNIQUE NOT NULL,
    gross_monthly_inr NUMERIC(14,2) NOT NULL DEFAULT 0,
    net_monthly_inr NUMERIC(14,2) NOT NULL DEFAULT 0,
    emergency_fund_inr NUMERIC(14,2) NOT NULL DEFAULT 0,
    liquid_investments_inr NUMERIC(14,2) NOT NULL DEFAULT 0,
    illiquid_esop_note TEXT NOT NULL DEFAULT 'Valued strictly at INR 0 until realized liquidity event',
    total_debt_inr NUMERIC(14,2) NOT NULL DEFAULT 0,
    savings_rate_pct NUMERIC(5,2) NOT NULL DEFAULT 0,
    disclaimer TEXT NOT NULL DEFAULT 'Illustrative personal discipline ledger; zero guaranteed investment returns.'
);

CREATE TABLE IF NOT EXISTS weekly_coach_reviews (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    week_start DATE NOT NULL,
    adherence_score INT NOT NULL CHECK (adherence_score BETWEEN 0 AND 100),
    brutal_critique TEXT NOT NULL,
    slippage_alerts JSONB NOT NULL DEFAULT '[]'::jsonb,
    next_week_actions JSONB NOT NULL DEFAULT '[]'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Strict Read-Only Privileges + Explicit Revocation of Sensitive Tables
GRANT USAGE ON SCHEMA public TO omega_readonly;
GRANT SELECT ON companies, campaigns, vendors, sla_incidents, agent_runs, eval_runs TO omega_readonly;
REVOKE ALL ON users, approval_requests, n8n_workflows, webhook_deliveries FROM omega_readonly;

-- PostgreSQL Row-Level Security (RLS) on Multi-Tenant Core Tables
ALTER TABLE companies ENABLE ROW LEVEL SECURITY;
ALTER TABLE document_chunks ENABLE ROW LEVEL SECURITY;
ALTER TABLE agent_runs ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS tenant_isolation_companies ON companies;
CREATE POLICY tenant_isolation_companies ON companies
    USING (tenant_id::text = current_setting('app.current_tenant_id', true));

DROP POLICY IF EXISTS tenant_isolation_chunks ON document_chunks;
CREATE POLICY tenant_isolation_chunks ON document_chunks
    USING (tenant_id::text = current_setting('app.current_tenant_id', true));

DROP POLICY IF EXISTS tenant_isolation_runs ON agent_runs;
CREATE POLICY tenant_isolation_runs ON agent_runs
    USING (tenant_id::text = current_setting('app.current_tenant_id', true));
