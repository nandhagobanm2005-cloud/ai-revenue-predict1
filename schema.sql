-- ╔══════════════════════════════════════════════════════════════╗
-- ║   CODE RUSHERS — Database Schema (SQL)                      ║
-- ║   Language: SQL (PostgreSQL / SQLite compatible)            ║
-- ║   Run: psql -U postgres -d coderushers -f schema.sql        ║
-- ╚══════════════════════════════════════════════════════════════╝

-- ─── CREATE DATABASE ──────────────────────────────────────────
-- CREATE DATABASE coderushers;
-- \c coderushers

-- ─── PLANS TABLE ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS plans (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(20)  NOT NULL UNIQUE,   -- normal, medium, premium
    display_name VARCHAR(30) NOT NULL,
    price_monthly DECIMAL(10,2) NOT NULL,
    price_annual  DECIMAL(10,2),
    description TEXT,
    churn_rate  DECIMAL(5,4) DEFAULT 0.030,     -- monthly churn rate
    ltv_months  INTEGER      DEFAULT 12,
    icon        VARCHAR(10),
    active      BOOLEAN      DEFAULT TRUE,
    created_at  TIMESTAMP    DEFAULT NOW()
);

-- Seed plan data
INSERT INTO plans (name, display_name, price_monthly, price_annual, description, churn_rate, ltv_months, icon)
VALUES
    ('normal',  'Normal',  29.00,  290.00, 'Basic access, core features',         0.055, 12, '⭐'),
    ('medium',  'Medium',  79.00,  790.00, 'Pro access, advanced features',        0.025, 24, '🚀'),
    ('premium', 'Premium', 199.00, 1990.00, 'Full access, priority support',       0.010, 36, '👑')
ON CONFLICT (name) DO NOTHING;


-- ─── SUBSCRIBERS TABLE ────────────────────────────────────────
CREATE TABLE IF NOT EXISTS subscribers (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(255) NOT NULL UNIQUE,
    plan_name   VARCHAR(20)  NOT NULL REFERENCES plans(name),
    join_date   DATE         NOT NULL DEFAULT CURRENT_DATE,
    status      VARCHAR(20)  DEFAULT 'active',     -- active, churned, paused
    churn_date  DATE,
    notes       TEXT,
    created_at  TIMESTAMP    DEFAULT NOW(),
    updated_at  TIMESTAMP    DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_subscribers_plan    ON subscribers(plan_name);
CREATE INDEX IF NOT EXISTS idx_subscribers_status  ON subscribers(status);
CREATE INDEX IF NOT EXISTS idx_subscribers_email   ON subscribers(email);
CREATE INDEX IF NOT EXISTS idx_subscribers_join    ON subscribers(join_date);

-- Seed subscriber data
INSERT INTO subscribers (name, email, plan_name, join_date) VALUES
    ('Alice Chen',   'alice@techcorp.com',   'premium', '2024-01-01'),
    ('Bob Martinez', 'bob@startup.io',       'medium',  '2024-02-01'),
    ('Carol Singh',  'carol@designco.com',   'normal',  '2024-03-01'),
    ('David Park',   'david@analytics.ai',   'premium', '2024-03-01'),
    ('Eva Brown',    'eva@freelance.net',     'normal',  '2024-04-01'),
    ('Frank Liu',    'frank@enterprise.com', 'medium',  '2024-05-01'),
    ('Grace Kim',    'grace@devstudio.com',  'medium',  '2024-06-01'),
    ('Henry Ford',   'henry@bigco.com',       'premium', '2024-07-01')
ON CONFLICT (email) DO NOTHING;


-- ─── REVENUE SNAPSHOTS TABLE ──────────────────────────────────
CREATE TABLE IF NOT EXISTS revenue_snapshots (
    id              SERIAL PRIMARY KEY,
    snapshot_date   DATE     NOT NULL DEFAULT CURRENT_DATE,
    total_mrr       DECIMAL(12,2) NOT NULL,
    total_arr       DECIMAL(12,2) NOT NULL,
    total_subs      INTEGER  NOT NULL,
    normal_subs     INTEGER  DEFAULT 0,
    medium_subs     INTEGER  DEFAULT 0,
    premium_subs    INTEGER  DEFAULT 0,
    normal_mrr      DECIMAL(12,2) DEFAULT 0,
    medium_mrr      DECIMAL(12,2) DEFAULT 0,
    premium_mrr     DECIMAL(12,2) DEFAULT 0,
    new_subs        INTEGER  DEFAULT 0,
    churned_subs    INTEGER  DEFAULT 0,
    net_growth      INTEGER  DEFAULT 0,
    churn_rate      DECIMAL(5,4) DEFAULT 0,
    arpu            DECIMAL(10,2) DEFAULT 0,
    created_at      TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_snapshots_date ON revenue_snapshots(snapshot_date);


-- ─── FORECASTS TABLE ──────────────────────────────────────────
CREATE TABLE IF NOT EXISTS forecasts (
    id              SERIAL PRIMARY KEY,
    forecast_date   DATE     NOT NULL DEFAULT CURRENT_DATE,
    target_month    VARCHAR(20) NOT NULL,          -- e.g. "Mar 2025"
    months_ahead    INTEGER  NOT NULL,
    scenario        VARCHAR(10) NOT NULL,           -- base, best, worst
    base_mrr        DECIMAL(12,2),
    best_mrr        DECIMAL(12,2),
    worst_mrr       DECIMAL(12,2),
    normal_users    INTEGER  DEFAULT 0,
    medium_users    INTEGER  DEFAULT 0,
    premium_users   INTEGER  DEFAULT 0,
    normal_mrr      DECIMAL(12,2) DEFAULT 0,
    medium_mrr      DECIMAL(12,2) DEFAULT 0,
    premium_mrr     DECIMAL(12,2) DEFAULT 0,
    confidence      DECIMAL(5,2) DEFAULT 80.0,
    created_by      VARCHAR(100),
    created_at      TIMESTAMP DEFAULT NOW()
);


-- ─── CHURN RISK SCORES TABLE ──────────────────────────────────
CREATE TABLE IF NOT EXISTS churn_scores (
    id              SERIAL PRIMARY KEY,
    subscriber_id   INTEGER  NOT NULL REFERENCES subscribers(id),
    scored_at       TIMESTAMP DEFAULT NOW(),
    churn_score     INTEGER  NOT NULL,              -- 0-100
    risk_level      VARCHAR(10) NOT NULL,           -- HIGH, MEDIUM, LOW
    risk_reasons    TEXT[],                         -- Array of reason strings
    recommendation  TEXT,
    months_active   INTEGER,
    UNIQUE (subscriber_id, scored_at::DATE)
);

CREATE INDEX IF NOT EXISTS idx_churn_sub ON churn_scores(subscriber_id);
CREATE INDEX IF NOT EXISTS idx_churn_risk ON churn_scores(risk_level);


-- ─── AI INSIGHTS TABLE ────────────────────────────────────────
CREATE TABLE IF NOT EXISTS ai_insights (
    id              SERIAL PRIMARY KEY,
    generated_at    TIMESTAMP DEFAULT NOW(),
    health_score    INTEGER,
    risk_level      VARCHAR(10),
    executive_summary TEXT,
    insight_1       TEXT,
    insight_2       TEXT,
    insight_3       TEXT,
    recommendation_1 TEXT,
    recommendation_2 TEXT,
    recommendation_3 TEXT,
    forecast_12m    VARCHAR(50),
    churn_prediction VARCHAR(20),
    growth_rate     VARCHAR(20),
    model_version   VARCHAR(20) DEFAULT '1.0'
);


-- ─── USEFUL VIEWS ─────────────────────────────────────────────

-- Current revenue by plan
CREATE OR REPLACE VIEW v_current_revenue AS
SELECT
    s.plan_name                          AS plan,
    p.price_monthly                      AS price,
    COUNT(s.id)                          AS subscriber_count,
    COUNT(s.id) * p.price_monthly        AS monthly_revenue,
    COUNT(s.id) * p.price_monthly * 12   AS annual_revenue,
    ROUND(
        COUNT(s.id) * p.price_monthly * 100.0 /
        NULLIF(SUM(COUNT(s.id) * p.price_monthly) OVER (), 0),
        1
    )                                    AS pct_of_total_mrr
FROM subscribers s
JOIN plans p ON s.plan_name = p.name
WHERE s.status = 'active'
GROUP BY s.plan_name, p.price_monthly;


-- Subscriber growth over time
CREATE OR REPLACE VIEW v_monthly_growth AS
SELECT
    DATE_TRUNC('month', join_date)::DATE AS month,
    COUNT(*)                             AS new_subscribers,
    SUM(p.price_monthly)                 AS new_mrr
FROM subscribers s
JOIN plans p ON s.plan_name = p.name
GROUP BY DATE_TRUNC('month', join_date)
ORDER BY month;


-- High risk subscribers
CREATE OR REPLACE VIEW v_high_risk_subscribers AS
SELECT
    s.id, s.name, s.email, s.plan_name,
    cs.churn_score, cs.risk_level,
    cs.recommendation, cs.scored_at
FROM subscribers s
JOIN churn_scores cs ON s.id = cs.subscriber_id
WHERE cs.risk_level = 'HIGH'
  AND cs.scored_at = (
      SELECT MAX(scored_at) FROM churn_scores WHERE subscriber_id = s.id
  )
ORDER BY cs.churn_score DESC;


-- ─── STORED PROCEDURES ────────────────────────────────────────

-- Take revenue snapshot (call monthly)
CREATE OR REPLACE FUNCTION take_revenue_snapshot()
RETURNS void AS $$
DECLARE
    v_total_mrr   DECIMAL(12,2);
    v_total_subs  INTEGER;
    v_normal_subs INTEGER;
    v_medium_subs INTEGER;
    v_premium_subs INTEGER;
BEGIN
    SELECT
        SUM(p.price_monthly),
        COUNT(*),
        COUNT(CASE WHEN s.plan_name = 'normal'  THEN 1 END),
        COUNT(CASE WHEN s.plan_name = 'medium'  THEN 1 END),
        COUNT(CASE WHEN s.plan_name = 'premium' THEN 1 END)
    INTO v_total_mrr, v_total_subs, v_normal_subs, v_medium_subs, v_premium_subs
    FROM subscribers s
    JOIN plans p ON s.plan_name = p.name
    WHERE s.status = 'active';

    INSERT INTO revenue_snapshots (
        total_mrr, total_arr, total_subs,
        normal_subs, medium_subs, premium_subs,
        normal_mrr, medium_mrr, premium_mrr,
        arpu
    ) VALUES (
        v_total_mrr,
        v_total_mrr * 12,
        v_total_subs,
        v_normal_subs, v_medium_subs, v_premium_subs,
        v_normal_subs * 29, v_medium_subs * 79, v_premium_subs * 199,
        CASE WHEN v_total_subs > 0 THEN v_total_mrr / v_total_subs ELSE 0 END
    );
END;
$$ LANGUAGE plpgsql;


-- ─── SAMPLE QUERIES ───────────────────────────────────────────

-- Get current MRR
-- SELECT SUM(p.price_monthly) AS current_mrr
-- FROM subscribers s JOIN plans p ON s.plan_name = p.name
-- WHERE s.status = 'active';

-- Get plan breakdown
-- SELECT * FROM v_current_revenue;

-- Get monthly growth
-- SELECT * FROM v_monthly_growth ORDER BY month DESC LIMIT 12;

-- Get high-risk subscribers
-- SELECT * FROM v_high_risk_subscribers;

-- Get subscriber with churn score
-- SELECT s.name, s.plan_name, cs.churn_score, cs.risk_level
-- FROM subscribers s
-- JOIN churn_scores cs ON s.id = cs.subscriber_id
-- ORDER BY cs.churn_score DESC;
