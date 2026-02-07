-- Finance module tables
-- GOAL/TRACE: GOAL-FIN-001 | VS-FIN-001

-- Receivable Aging table
CREATE TABLE IF NOT EXISTS receivable_aging (
    id VARCHAR(36) PRIMARY KEY,
    order_id VARCHAR(36) NOT NULL REFERENCES orders(id),
    customer_id VARCHAR(36) NOT NULL REFERENCES customers(id),
    current_amount FLOAT DEFAULT 0.0,
    days_1_30 FLOAT DEFAULT 0.0,
    days_31_60 FLOAT DEFAULT 0.0,
    days_61_90 FLOAT DEFAULT 0.0,
    days_91_180 FLOAT DEFAULT 0.0,
    days_over_180 FLOAT DEFAULT 0.0,
    total_outstanding FLOAT DEFAULT 0.0,
    due_date TIMESTAMP,
    days_overdue INTEGER DEFAULT 0,
    risk_level VARCHAR(20) DEFAULT 'low',
    calculated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Collection Tasks table
CREATE TABLE IF NOT EXISTS collection_tasks (
    id VARCHAR(36) PRIMARY KEY,
    order_id VARCHAR(36) NOT NULL REFERENCES orders(id),
    customer_id VARCHAR(36) NOT NULL REFERENCES customers(id),
    assigned_to VARCHAR(36) NOT NULL REFERENCES users(id),
    escalated_to VARCHAR(36) REFERENCES users(id),
    amount_due FLOAT DEFAULT 0.0,
    amount_collected FLOAT DEFAULT 0.0,
    status VARCHAR(20) DEFAULT 'pending',
    priority VARCHAR(20) DEFAULT 'medium',
    due_date TIMESTAMP,
    promised_date TIMESTAMP,
    completed_at TIMESTAMP,
    next_follow_up_date TIMESTAMP,
    follow_up_count INTEGER DEFAULT 0,
    notes TEXT,
    refusal_reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Collection Reminders table
CREATE TABLE IF NOT EXISTS collection_reminders (
    id VARCHAR(36) PRIMARY KEY,
    task_id VARCHAR(36) NOT NULL REFERENCES collection_tasks(id),
    user_id VARCHAR(36) NOT NULL REFERENCES users(id),
    reminder_type VARCHAR(20),
    days_until_due INTEGER,
    message TEXT,
    is_read BOOLEAN DEFAULT FALSE,
    read_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_aging_customer ON receivable_aging(customer_id);
CREATE INDEX IF NOT EXISTS idx_aging_due_date ON receivable_aging(due_date);
CREATE INDEX IF NOT EXISTS idx_aging_risk ON receivable_aging(risk_level);

CREATE INDEX IF NOT EXISTS idx_collection_assigned ON collection_tasks(assigned_to);
CREATE INDEX IF NOT EXISTS idx_collection_status ON collection_tasks(status);
CREATE INDEX IF NOT EXISTS idx_collection_due ON collection_tasks(due_date);
CREATE INDEX IF NOT EXISTS idx_collection_next_follow ON collection_tasks(next_follow_up_date);
CREATE INDEX IF NOT EXISTS idx_collection_priority ON collection_tasks(priority);

CREATE INDEX IF NOT EXISTS idx_reminder_user ON collection_reminders(user_id);
CREATE INDEX IF NOT EXISTS idx_reminder_task ON collection_reminders(task_id);
CREATE INDEX IF NOT EXISTS idx_reminder_unread ON collection_reminders(user_id, is_read);

-- Grant permissions
GRANT ALL PRIVILEGES ON receivable_aging TO crm_user;
GRANT ALL PRIVILEGES ON collection_tasks TO crm_user;
GRANT ALL PRIVILEGES ON collection_reminders TO crm_user;
