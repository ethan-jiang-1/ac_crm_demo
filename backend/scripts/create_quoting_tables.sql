-- Create quoting tables for WS04
-- Run this script as PostgreSQL superuser or database owner

-- Quote Status Enum values: draft, pending, approved, rejected, sent, accepted, declined, expired, converted
-- Quote Item Type Enum values: product, service, custom, discount, tax
-- Approval Status Enum values: pending, approved, rejected

-- Quote Templates Table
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

-- Quotes Table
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

-- Quote Items Table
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

-- Quote Approvals Table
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

-- Insert default templates
INSERT INTO quote_templates (id, name, code, description, title_template, terms_template, default_valid_days, default_tax_rate, is_active, category) VALUES
('template-001', '标准软件报价', 'STD_SOFTWARE', '标准软件产品报价模板', '软件产品报价单 - {{customer_name}}', '付款方式：合同签订后支付50%，验收后支付50%。\n交付周期：30个工作日。', 30, 6.0, TRUE, '软件'),
('template-002', '硬件设备报价', 'STD_HARDWARE', '硬件设备报价模板', '硬件设备报价单 - {{customer_name}}', '付款方式：款到发货。\n保修期：3年质保。', 15, 13.0, TRUE, '硬件'),
('template-003', '服务咨询报价', 'STD_SERVICE', '咨询服务报价模板', '服务报价单 - {{customer_name}}', '付款方式：项目启动支付50%，中期支付30%，验收支付20%。', 30, 6.0, TRUE, '服务')
ON CONFLICT (code) DO NOTHING;
