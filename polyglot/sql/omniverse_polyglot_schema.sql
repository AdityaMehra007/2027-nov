CREATE TABLE IF NOT EXISTS ledger_cash_events (
    event_id TEXT PRIMARY KEY,
    reconciled_collected_revenue_inr BIGINT NOT NULL CHECK (reconciled_collected_revenue_inr >= 0),
    currency TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS pipeline_opportunities (
    opp_id TEXT PRIMARY KEY,
    pipeline_value_inr BIGINT NOT NULL CHECK (pipeline_value_inr >= 0)
);

CREATE TABLE IF NOT EXISTS pending_actions_queue (
    action_id TEXT PRIMARY KEY,
    proposed_payout_usd BIGINT NOT NULL CHECK (proposed_payout_usd >= 0),
    hitl_threshold_usd BIGINT NOT NULL CHECK (hitl_threshold_usd > 0),
    hitl_approved INTEGER NOT NULL CHECK (hitl_approved IN (0, 1))
);

DELETE FROM ledger_cash_events;
DELETE FROM pipeline_opportunities;
DELETE FROM pending_actions_queue;

INSERT INTO ledger_cash_events (event_id, reconciled_collected_revenue_inr, currency) VALUES
    ('evt_existing', 75000, 'INR'),
    ('evt_cleared', 25000, 'INR');

INSERT INTO pipeline_opportunities (opp_id, pipeline_value_inr) VALUES
    ('opp_enterprise_01', 280000);

INSERT INTO pending_actions_queue (action_id, proposed_payout_usd, hitl_threshold_usd, hitl_approved) VALUES
    ('act_payout_01', 12000, 2500, 0);

DROP VIEW IF EXISTS v_settled_vs_pipeline;
CREATE VIEW v_settled_vs_pipeline AS
SELECT
    (SELECT COALESCE(SUM(reconciled_collected_revenue_inr), 0) FROM ledger_cash_events) AS settled_cash_inr,
    (SELECT COALESCE(SUM(pipeline_value_inr), 0) FROM pipeline_opportunities) AS pipeline_value_inr,
    CASE WHEN a.proposed_payout_usd > a.hitl_threshold_usd THEN 1 ELSE 0 END AS hitl_required,
    CASE WHEN (a.proposed_payout_usd <= a.hitl_threshold_usd) OR (a.hitl_approved = 1) THEN 1 ELSE 0 END AS transfer_allowed
FROM pending_actions_queue a;
