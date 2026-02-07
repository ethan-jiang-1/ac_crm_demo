-- Risk management tables
-- GOAL/TRACE: GOAL-RISK-001 | VS-RISK-001

-- Customer Health Score table
CREATE TABLE IF NOT EXISTS customer_health_scores (
    id VARCHAR(36) PRIMARY KEY,
    customer_id VARCHAR(36) NOT NULL REFERENCES customers(id),
    overall_score INTEGER DEFAULT 100,
    payment_score INTEGER DEFAULT 100,
    interaction_score INTEGER DEFAULT 100,
    growth_score INTEGER DEFAULT 100,
    satisfaction_score INTEGER DEFAULT 100,
    health_level VARCHAR(20) DEFAULT 'healthy',
    risk_factors JSON DEFAULT '[]',
    positive_factors JSON DEFAULT '[]',
    previous_score INTEGER,
    score_change INTEGER DEFAULT 0,
    calculated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    next_calculation TIMESTAMP
);

-- Risk Alerts table
CREATE TABLE IF NOT EXISTS risk_alerts (
    id VARCHAR(36) PRIMARY KEY,
    customer_id VARCHAR(36) NOT NULL REFERENCES customers(id),
    alert_type VARCHAR(50),
    alert_level VARCHAR(20) DEFAULT 'low',
    signal_type VARCHAR(50),
    title VARCHAR(200),
    description TEXT,
    suggested_action TEXT,
    status VARCHAR(20) DEFAULT 'active',
    assigned_to VARCHAR(36) REFERENCES users(id),
    acknowledged_at TIMESTAMP,
    resolved_at TIMESTAMP,
    related_order_id VARCHAR(36),
    related_payment_id VARCHAR(36),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(36)
);

-- Risk Rules table
CREATE TABLE IF NOT EXISTS risk_rules (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    rule_type VARCHAR(50),
    conditions JSON,
    alert_level VARCHAR(20) DEFAULT 'low',
    alert_template TEXT,
    auto_assign_to VARCHAR(36),
    auto_action VARCHAR(50),
    is_active BOOLEAN DEFAULT TRUE,
    priority INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(36)
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_health_customer ON customer_health_scores(customer_id);
CREATE INDEX IF NOT EXISTS idx_health_level ON customer_health_scores(health_level);
CREATE INDEX IF NOT EXISTS idx_health_score ON customer_health_scores(overall_score);
CREATE INDEX IF NOT EXISTS idx_health_calculated ON customer_health_scores(calculated_at);

CREATE INDEX IF NOT EXISTS idx_alert_customer ON risk_alerts(customer_id);
CREATE INDEX IF NOT EXISTS idx_alert_level ON risk_alerts(alert_level);
CREATE INDEX IF NOT EXISTS idx_alert_status ON risk_alerts(status);
CREATE INDEX IF NOT EXISTS idx_alert_assigned ON risk_alerts(assigned_to);
CREATE INDEX IF NOT EXISTS idx_alert_created ON risk_alerts(created_at);

CREATE INDEX IF NOT EXISTS idx_rule_type ON risk_rules(rule_type);
CREATE INDEX IF NOT EXISTS idx_rule_active ON risk_rules(is_active);

-- Grant permissions
GRANT ALL PRIVILEGES ON customer_health_scores TO crm_user;
GRANT ALL PRIVILEGES ON risk_alerts TO crm_user;
GRANT ALL PRIVILEGES ON risk_rules TO crm_user;
