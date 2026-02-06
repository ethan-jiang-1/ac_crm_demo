-- Create all tables for CRM system
-- Run as: docker exec -i docker-db-1 psql -U postgres -d crm_dev < backend/scripts/create_all_tables.sql

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ==========================================
-- Customer Module (WS02)
-- ==========================================

CREATE TABLE IF NOT EXISTS customers (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    contact_name VARCHAR(50),
    phone VARCHAR(20),
    email VARCHAR(100),
    industry VARCHAR(50),
    scale VARCHAR(20),
    annual_revenue VARCHAR(20),
    region VARCHAR(50),
    address TEXT,
    status VARCHAR(20) DEFAULT 'potential',
    source VARCHAR(50),
    score FLOAT DEFAULT 0.0,
    tier VARCHAR(5) DEFAULT 'C',
    rfm_recency FLOAT DEFAULT 0.0,
    rfm_frequency FLOAT DEFAULT 0.0,
    rfm_monetary FLOAT DEFAULT 0.0,
    tags TEXT,
    owner_id VARCHAR(36),
    team_id VARCHAR(36),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_contact_at TIMESTAMP
);

CREATE INDEX idx_customer_tier ON customers(tier);
CREATE INDEX idx_customer_status ON customers(status);
CREATE INDEX idx_customer_owner ON customers(owner_id);

CREATE TABLE IF NOT EXISTS follow_up_records (
    id VARCHAR(36) PRIMARY KEY,
    customer_id VARCHAR(36) NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
    follow_up_type VARCHAR(20),
    content TEXT,
    next_follow_up_at TIMESTAMP,
    next_follow_up_type VARCHAR(20),
    sales_id VARCHAR(36),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_follow_up_customer ON follow_up_records(customer_id);

-- ==========================================
-- Product Module (WS03)
-- ==========================================

CREATE TABLE IF NOT EXISTS product_categories (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) UNIQUE NOT NULL,
    path VARCHAR(500) NOT NULL,
    level INTEGER DEFAULT 0,
    parent_id VARCHAR(36) REFERENCES product_categories(id),
    sort_order INTEGER DEFAULT 0,
    icon VARCHAR(200),
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_category_path ON product_categories(path);
CREATE INDEX idx_category_level ON product_categories(level);

CREATE TABLE IF NOT EXISTS products (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    code VARCHAR(50) UNIQUE,
    description TEXT,
    short_description VARCHAR(500),
    category_id VARCHAR(36) REFERENCES product_categories(id),
    product_type VARCHAR(50),
    pricing_model VARCHAR(20) DEFAULT 'one_time',
    base_price FLOAT DEFAULT 0.0,
    currency VARCHAR(3) DEFAULT 'CNY',
    attributes TEXT,
    version VARCHAR(20) DEFAULT '1.0.0',
    status VARCHAR(20) DEFAULT 'draft',
    is_featured BOOLEAN DEFAULT FALSE,
    display_order INTEGER DEFAULT 0,
    image_url VARCHAR(500),
    documentation_url VARCHAR(500),
    created_by VARCHAR(36),
    updated_by VARCHAR(36),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_product_status ON products(status);
CREATE INDEX idx_product_category ON products(category_id);
CREATE INDEX idx_product_type ON products(product_type);

CREATE TABLE IF NOT EXISTS product_versions (
    id VARCHAR(36) PRIMARY KEY,
    product_id VARCHAR(36) NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    version VARCHAR(20) NOT NULL,
    change_log TEXT,
    snapshot TEXT,
    is_current BOOLEAN DEFAULT FALSE,
    created_by VARCHAR(36),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- Quoting Module (WS04)
-- ==========================================

CREATE TABLE IF NOT EXISTS quote_templates (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) UNIQUE,
    description TEXT,
    title_template VARCHAR(200),
    description_template TEXT,
    terms_template TEXT,
    default_valid_days INTEGER DEFAULT 30,
    default_tax_rate FLOAT DEFAULT 6.0,
    items_template JSONB,
    is_active BOOLEAN DEFAULT TRUE,
    category VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(36)
);

CREATE INDEX idx_template_category ON quote_templates(category);
CREATE INDEX idx_template_active ON quote_templates(is_active);

CREATE TABLE IF NOT EXISTS quotes (
    id VARCHAR(36) PRIMARY KEY,
    quote_number VARCHAR(50) UNIQUE NOT NULL,
    version INTEGER DEFAULT 1,
    customer_id VARCHAR(36) NOT NULL REFERENCES customers(id),
    customer_name VARCHAR(100),
    customer_contact VARCHAR(50),
    customer_phone VARCHAR(20),
    customer_email VARCHAR(100),
    sales_id VARCHAR(36),
    sales_name VARCHAR(50),
    template_id VARCHAR(36) REFERENCES quote_templates(id),
    title VARCHAR(200),
    description TEXT,
    terms TEXT,
    valid_until TIMESTAMP,
    subtotal FLOAT DEFAULT 0.0,
    discount_amount FLOAT DEFAULT 0.0,
    tax_rate FLOAT DEFAULT 0.0,
    tax_amount FLOAT DEFAULT 0.0,
    total_amount FLOAT DEFAULT 0.0,
    currency VARCHAR(3) DEFAULT 'CNY',
    status VARCHAR(20) DEFAULT 'draft',
    requires_approval BOOLEAN DEFAULT FALSE,
    approved_by VARCHAR(36),
    approved_at TIMESTAMP,
    approval_notes TEXT,
    customer_response_at TIMESTAMP,
    customer_notes TEXT,
    order_id VARCHAR(36),
    converted_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(36),
    updated_by VARCHAR(36)
);

CREATE INDEX idx_quote_status ON quotes(status);
CREATE INDEX idx_quote_sales ON quotes(sales_id);
CREATE INDEX idx_quote_customer ON quotes(customer_id);
CREATE INDEX idx_quote_valid ON quotes(valid_until);

CREATE TABLE IF NOT EXISTS quote_items (
    id VARCHAR(36) PRIMARY KEY,
    quote_id VARCHAR(36) NOT NULL REFERENCES quotes(id) ON DELETE CASCADE,
    product_id VARCHAR(36) REFERENCES products(id),
    item_type VARCHAR(20) DEFAULT 'product',
    name VARCHAR(200) NOT NULL,
    description TEXT,
    quantity FLOAT DEFAULT 1.0,
    unit VARCHAR(20) DEFAULT '个',
    unit_price FLOAT DEFAULT 0.0,
    discount_percent FLOAT DEFAULT 0.0,
    discount_amount FLOAT DEFAULT 0.0,
    subtotal FLOAT DEFAULT 0.0,
    total FLOAT DEFAULT 0.0,
    sort_order INTEGER DEFAULT 0,
    product_snapshot JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_quote_items_quote ON quote_items(quote_id);

CREATE TABLE IF NOT EXISTS quote_approvals (
    id VARCHAR(36) PRIMARY KEY,
    quote_id VARCHAR(36) NOT NULL REFERENCES quotes(id) ON DELETE CASCADE,
    approver_id VARCHAR(36) NOT NULL,
    approver_name VARCHAR(50),
    approver_role VARCHAR(50),
    status VARCHAR(20) DEFAULT 'pending',
    comments TEXT,
    requested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    responded_at TIMESTAMP,
    sequence INTEGER DEFAULT 0
);

CREATE INDEX idx_approval_status ON quote_approvals(status);
CREATE INDEX idx_approval_approver ON quote_approvals(approver_id);
CREATE INDEX idx_approval_quote ON quote_approvals(quote_id);

-- ==========================================
-- Insert default data
-- ==========================================

-- Default quote templates
INSERT INTO quote_templates (id, name, code, description, title_template, terms_template, default_valid_days, default_tax_rate, is_active, category) VALUES
('template-001', '标准软件报价', 'STD_SOFTWARE', '标准软件产品报价模板', '软件产品报价单', '付款方式：合同签订后支付50%，验收后支付50%。\n交付周期：30个工作日。', 30, 6.0, TRUE, '软件'),
('template-002', '硬件设备报价', 'STD_HARDWARE', '硬件设备报价模板', '硬件设备报价单', '付款方式：款到发货。\n保修期：3年质保。', 15, 13.0, TRUE, '硬件'),
('template-003', '服务咨询报价', 'STD_SERVICE', '咨询服务报价模板', '服务报价单', '付款方式：项目启动支付50%，中期支付30%，验收支付20%。', 30, 6.0, TRUE, '服务')
ON CONFLICT (code) DO NOTHING;

-- ==========================================
-- Order Module (WS05)
-- ==========================================

CREATE TABLE IF NOT EXISTS orders (
    id VARCHAR(36) PRIMARY KEY,
    order_number VARCHAR(50) UNIQUE NOT NULL,
    customer_id VARCHAR(36) NOT NULL REFERENCES customers(id),
    customer_name VARCHAR(100),
    customer_contact VARCHAR(50),
    customer_phone VARCHAR(20),
    customer_email VARCHAR(100),
    sales_id VARCHAR(36),
    sales_name VARCHAR(50),
    quote_id VARCHAR(36) REFERENCES quotes(id),
    title VARCHAR(200),
    description TEXT,
    terms TEXT,
    delivery_address TEXT,
    expected_delivery_date TIMESTAMP,
    subtotal FLOAT DEFAULT 0.0,
    discount_amount FLOAT DEFAULT 0.0,
    tax_rate FLOAT DEFAULT 0.0,
    tax_amount FLOAT DEFAULT 0.0,
    shipping_amount FLOAT DEFAULT 0.0,
    total_amount FLOAT DEFAULT 0.0,
    currency VARCHAR(3) DEFAULT 'CNY',
    payment_status VARCHAR(20) DEFAULT 'pending',
    paid_amount FLOAT DEFAULT 0.0,
    remaining_amount FLOAT DEFAULT 0.0,
    status VARCHAR(20) DEFAULT 'draft',
    contract_number VARCHAR(50),
    contract_signed_at TIMESTAMP,
    contract_file_url VARCHAR(500),
    shipped_at TIMESTAMP,
    delivered_at TIMESTAMP,
    tracking_number VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(36),
    updated_by VARCHAR(36)
);

CREATE INDEX idx_order_status ON orders(status);
CREATE INDEX idx_order_sales ON orders(sales_id);
CREATE INDEX idx_order_customer ON orders(customer_id);
CREATE INDEX idx_order_payment_status ON orders(payment_status);
CREATE INDEX idx_order_created ON orders(created_at);

CREATE TABLE IF NOT EXISTS order_items (
    id VARCHAR(36) PRIMARY KEY,
    order_id VARCHAR(36) NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    product_id VARCHAR(36) REFERENCES products(id),
    name VARCHAR(200) NOT NULL,
    description TEXT,
    quantity FLOAT DEFAULT 1.0,
    unit VARCHAR(20) DEFAULT '个',
    unit_price FLOAT DEFAULT 0.0,
    discount_percent FLOAT DEFAULT 0.0,
    discount_amount FLOAT DEFAULT 0.0,
    subtotal FLOAT DEFAULT 0.0,
    total FLOAT DEFAULT 0.0,
    delivered_quantity FLOAT DEFAULT 0.0,
    sort_order INTEGER DEFAULT 0,
    product_snapshot TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_order_items_order ON order_items(order_id);

CREATE TABLE IF NOT EXISTS payments (
    id VARCHAR(36) PRIMARY KEY,
    order_id VARCHAR(36) NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    payment_number VARCHAR(50) UNIQUE,
    amount FLOAT DEFAULT 0.0,
    method VARCHAR(20),
    status VARCHAR(20) DEFAULT 'pending',
    is_deposit BOOLEAN DEFAULT FALSE,
    is_final BOOLEAN DEFAULT FALSE,
    scheduled_date TIMESTAMP,
    paid_at TIMESTAMP,
    transaction_id VARCHAR(100),
    bank_account VARCHAR(100),
    bank_name VARCHAR(100),
    payer_name VARCHAR(100),
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(36)
);

CREATE INDEX idx_payment_status ON payments(status);
CREATE INDEX idx_payment_order ON payments(order_id);
CREATE INDEX idx_payment_scheduled ON payments(scheduled_date);

-- Grant permissions
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO crm_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO crm_user;
