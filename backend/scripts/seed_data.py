#!/usr/bin/env python3
"""
Seed data script with identifiable seed- prefix IDs.

Usage:
    cd backend
    python scripts/seed_data.py seed    # Insert seed data (idempotent)
    python scripts/seed_data.py clean   # Remove all seed data
    python scripts/seed_data.py reset   # Clean then seed

All seed data IDs start with 'seed-' for easy identification and cleanup.
Customer source='SEED_DATA', descriptions contain [SEED] marker.
"""

import asyncio
import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

from app.core.config import settings
from app.core.time import utcnow

DATABASE_URL = settings.DATABASE_URL.replace('postgresql://', 'postgresql+asyncpg://')
NOW = utcnow()


async def check_migration_version(engine):
    """Warn if alembic_version is not at head."""
    from alembic.runtime.migration import MigrationContext

    async with engine.connect() as conn:
        try:
            rev = await conn.run_sync(
                lambda sync_conn: MigrationContext.configure(sync_conn).get_current_revision()
            )
            if rev is None:
                print("[WARN] alembic_version table is empty. Run: alembic upgrade head")
            elif rev != "002":
                print(f"[WARN] DB at migration {rev}, expected 002. Run: alembic upgrade head")
        except Exception:
            print("[WARN] alembic_version table not found. Run: alembic upgrade head")


class Seeder:
    def __init__(self):
        self.engine = create_async_engine(DATABASE_URL, echo=False)
        self.async_session = sessionmaker(
            self.engine, class_=AsyncSession, expire_on_commit=False
        )
        self.stats = {'created': 0, 'skipped': 0, 'errors': 0}

    def log(self, msg, level="INFO"):
        ts = datetime.now().strftime("%H:%M:%S")
        pfx = {"OK": "+", "WARN": "!", "ERR": "X"}.get(level, " ")
        print(f"[{ts}] [{pfx}] {msg}")

    async def _exists(self, session, model_cls, rid):
        obj = await session.get(model_cls, rid)
        return obj is not None

    async def _add(self, session, model_cls, data):
        rid = data.get("id")
        tbl = model_cls.__tablename__
        if await self._exists(session, model_cls, rid):
            self.stats['skipped'] += 1
            return None
        try:
            obj = model_cls(**data)
            session.add(obj)
            await session.flush()
            self.stats['created'] += 1
            return obj
        except Exception as e:
            self.log(f"Error {tbl} {rid}: {e}", "ERR")
            self.stats['errors'] += 1
            return None

    # ── Categories ──────────────────────────────────────────────
    async def _seed_categories(self, session):
        from app.models.product.models import ProductCategory
        self.log("Seeding categories...")
        cats = [
            {"id": "seed-cat-001", "name": "软件产品", "code": "SEED_SOFTWARE", "path": "/", "level": 0, "sort_order": 1},
            {"id": "seed-cat-002", "name": "硬件产品", "code": "SEED_HARDWARE", "path": "/", "level": 0, "sort_order": 2},
            {"id": "seed-cat-003", "name": "服务产品", "code": "SEED_SERVICE", "path": "/", "level": 0, "sort_order": 3},
            {"id": "seed-cat-004", "name": "CRM系统", "code": "SEED_CRM", "path": "/SEED_SOFTWARE/", "level": 1, "parent_id": "seed-cat-001", "sort_order": 1},
            {"id": "seed-cat-005", "name": "ERP系统", "code": "SEED_ERP", "path": "/SEED_SOFTWARE/", "level": 1, "parent_id": "seed-cat-001", "sort_order": 2},
            {"id": "seed-cat-006", "name": "服务器设备", "code": "SEED_SERVER", "path": "/SEED_HARDWARE/", "level": 1, "parent_id": "seed-cat-002", "sort_order": 1},
        ]
        for c in cats:
            c.update({"is_active": True, "created_at": NOW, "updated_at": NOW})
            await self._add(session, ProductCategory, c)

    # ── Products ────────────────────────────────────────────────
    async def _seed_products(self, session):
        from app.models.product.models import Product
        self.log("Seeding products...")
        prods = [
            {"id": "seed-prod-001", "name": "智能CRM标准版", "code": "SEED-CRM-STD", "category_id": "seed-cat-004",
             "product_type": "software", "pricing_model": "subscription", "base_price": 2999.0,
             "description": "[SEED] 适合中小企业的CRM系统", "status": "active", "is_featured": True},
            {"id": "seed-prod-002", "name": "智能CRM企业版", "code": "SEED-CRM-ENT", "category_id": "seed-cat-004",
             "product_type": "software", "pricing_model": "subscription", "base_price": 9999.0,
             "description": "[SEED] 大型企业级CRM解决方案", "status": "active", "is_featured": True},
            {"id": "seed-prod-003", "name": "云ERP财务模块", "code": "SEED-ERP-FIN", "category_id": "seed-cat-005",
             "product_type": "software", "pricing_model": "subscription", "base_price": 1999.0,
             "description": "[SEED] 财务管理模块", "status": "active"},
            {"id": "seed-prod-004", "name": "云ERP供应链模块", "code": "SEED-ERP-SCM", "category_id": "seed-cat-005",
             "product_type": "software", "pricing_model": "subscription", "base_price": 3999.0,
             "description": "[SEED] 供应链管理模块", "status": "active"},
            {"id": "seed-prod-005", "name": "企业级应用服务器", "code": "SEED-SRV-001", "category_id": "seed-cat-006",
             "product_type": "hardware", "pricing_model": "one_time", "base_price": 25000.0,
             "description": "[SEED] 高性能企业级服务器", "status": "active"},
            {"id": "seed-prod-006", "name": "数据存储服务器", "code": "SEED-SRV-002", "category_id": "seed-cat-006",
             "product_type": "hardware", "pricing_model": "one_time", "base_price": 35000.0,
             "description": "[SEED] 大容量存储服务器", "status": "active"},
            {"id": "seed-prod-007", "name": "数字化转型咨询", "code": "SEED-SVC-CON", "category_id": "seed-cat-003",
             "product_type": "service", "pricing_model": "one_time", "base_price": 80000.0,
             "description": "[SEED] 数字化转型战略咨询服务", "status": "active"},
            {"id": "seed-prod-008", "name": "7x24技术支持", "code": "SEED-SVC-SUP", "category_id": "seed-cat-003",
             "product_type": "service", "pricing_model": "subscription", "base_price": 5000.0,
             "description": "[SEED] 全年无休技术支持服务", "status": "draft"},
        ]
        for p in prods:
            p.update({"version": "1.0.0", "currency": "CNY", "created_at": NOW, "updated_at": NOW})
            await self._add(session, Product, p)

    # ── Customers ───────────────────────────────────────────────
    async def _seed_customers(self, session):
        from app.models.customer.models import Customer
        self.log("Seeding customers...")
        custs = [
            {"id": "seed-cust-001", "name": "华为技术有限公司", "contact_name": "张经理", "phone": "13800000001",
             "email": "zhang@example.com", "industry": "科技/通信", "region": "深圳", "status": "signed",
             "tier": "S", "score": 95.0, "source": "SEED_DATA"},
            {"id": "seed-cust-002", "name": "腾讯科技有限公司", "contact_name": "李总监", "phone": "13800000002",
             "email": "li@example.com", "industry": "互联网", "region": "深圳", "status": "negotiating",
             "tier": "S", "score": 92.0, "source": "SEED_DATA"},
            {"id": "seed-cust-003", "name": "字节跳动有限公司", "contact_name": "王经理", "phone": "13800000003",
             "email": "wang@example.com", "industry": "互联网", "region": "北京", "status": "following",
             "tier": "A", "score": 85.0, "source": "SEED_DATA"},
            {"id": "seed-cust-004", "name": "阿里巴巴集团", "contact_name": "赵经理", "phone": "13800000004",
             "email": "zhao@example.com", "industry": "电商/科技", "region": "杭州", "status": "quoted",
             "tier": "A", "score": 88.0, "source": "SEED_DATA"},
            {"id": "seed-cust-005", "name": "京东集团", "contact_name": "刘总监", "phone": "13800000005",
             "email": "liu@example.com", "industry": "电商/物流", "region": "北京", "status": "negotiating",
             "tier": "A", "score": 86.0, "source": "SEED_DATA"},
            {"id": "seed-cust-006", "name": "美团点评", "contact_name": "陈经理", "phone": "13800000006",
             "email": "chen@example.com", "industry": "互联网/本地生活", "region": "北京", "status": "following",
             "tier": "B", "score": 72.0, "source": "SEED_DATA"},
            {"id": "seed-cust-007", "name": "小米科技有限公司", "contact_name": "周经理", "phone": "13800000007",
             "email": "zhou@example.com", "industry": "科技/消费电子", "region": "北京", "status": "following",
             "tier": "B", "score": 75.0, "source": "SEED_DATA"},
            {"id": "seed-cust-008", "name": "网易有限公司", "contact_name": "吴经理", "phone": "13800000008",
             "email": "wu@example.com", "industry": "互联网/游戏", "region": "杭州", "status": "quoted",
             "tier": "B", "score": 70.0, "source": "SEED_DATA"},
            {"id": "seed-cust-009", "name": "知乎", "contact_name": "郑经理", "phone": "13800000009",
             "email": "zheng@example.com", "industry": "互联网/内容", "region": "北京", "status": "potential",
             "tier": "C", "score": 55.0, "source": "SEED_DATA"},
            {"id": "seed-cust-010", "name": "B站（哔哩哔哩）", "contact_name": "钱经理", "phone": "13800000010",
             "email": "qian@example.com", "industry": "互联网/视频", "region": "上海", "status": "potential",
             "tier": "C", "score": 58.0, "source": "SEED_DATA"},
        ]
        for c in custs:
            c.update({"created_at": NOW, "updated_at": NOW, "last_contact_at": NOW - timedelta(days=5)})
            await self._add(session, Customer, c)

    # ── Follow-ups ──────────────────────────────────────────────
    async def _seed_follow_ups(self, session):
        from app.models.customer.models import FollowUpRecord
        self.log("Seeding follow-ups...")
        types = ["phone", "visit", "email", "wechat"]
        contents = [
            "电话沟通产品需求，客户表现出浓厚兴趣",
            "现场拜访，演示系统功能，客户反馈积极",
            "邮件发送产品方案和报价，等待客户反馈",
            "微信跟进，解答客户技术疑问",
            "电话确认合作意向，准备签约事宜",
        ]
        idx = 1
        for cid_num in range(1, 8):  # first 7 customers get follow-ups
            cid = f"seed-cust-{cid_num:03d}"
            for j in range(3):
                fid = f"seed-foll-{idx:03d}"
                await self._add(session, FollowUpRecord, {
                    "id": fid, "customer_id": cid,
                    "follow_up_type": types[j % 4],
                    "content": f"[SEED] {contents[j % 5]}",
                    "sales_id": f"sales-00{1 + (cid_num % 3)}",
                    "created_at": NOW - timedelta(days=(3 - j) * 7),
                })
                idx += 1

    # ── Quote Templates ─────────────────────────────────────────
    async def _seed_quote_templates(self, session):
        from app.models.quoting.models import QuoteTemplate
        self.log("Seeding quote templates...")
        tmpls = [
            {"id": "seed-qt-001", "name": "标准软件报价", "code": "SEED_STD_SW",
             "description": "[SEED] 标准软件产品报价模板", "title_template": "软件产品报价单",
             "terms_template": "付款方式：合同签订后支付50%，验收后支付50%。\n交付周期：30个工作日。",
             "default_valid_days": 30, "default_tax_rate": 6.0, "category": "软件", "is_active": True},
            {"id": "seed-qt-002", "name": "硬件设备报价", "code": "SEED_STD_HW",
             "description": "[SEED] 硬件设备报价模板", "title_template": "硬件设备报价单",
             "terms_template": "付款方式：款到发货。\n保修期：3年质保。",
             "default_valid_days": 15, "default_tax_rate": 13.0, "category": "硬件", "is_active": True},
        ]
        for t in tmpls:
            await self._add(session, QuoteTemplate, t)

    # ── Quotes + Items ──────────────────────────────────────────
    async def _seed_quotes(self, session):
        from app.models.quoting.models import Quote, QuoteItem
        self.log("Seeding quotes...")
        quotes = [
            {"id": "seed-quote-001", "quote_number": "SEED-Q-2025-001", "customer_id": "seed-cust-001",
             "customer_name": "华为技术有限公司", "customer_contact": "张经理", "customer_phone": "13800000001",
             "title": "CRM企业版采购", "description": "[SEED] CRM企业版年度订阅",
             "template_id": "seed-qt-001", "status": "accepted",
             "subtotal": 119988.0, "tax_rate": 6.0, "tax_amount": 7199.28, "total_amount": 127187.28,
             "valid_until": NOW + timedelta(days=30), "sales_id": "sales-001", "sales_name": "张销售"},
            {"id": "seed-quote-002", "quote_number": "SEED-Q-2025-002", "customer_id": "seed-cust-002",
             "customer_name": "腾讯科技有限公司", "customer_contact": "李总监", "customer_phone": "13800000002",
             "title": "CRM+ERP整体方案", "description": "[SEED] CRM企业版+ERP财务模块",
             "template_id": "seed-qt-001", "status": "sent",
             "subtotal": 143976.0, "tax_rate": 6.0, "tax_amount": 8638.56, "total_amount": 152614.56,
             "valid_until": NOW + timedelta(days=30), "sales_id": "sales-001", "sales_name": "张销售"},
            {"id": "seed-quote-003", "quote_number": "SEED-Q-2025-003", "customer_id": "seed-cust-004",
             "customer_name": "阿里巴巴集团", "customer_contact": "赵经理", "customer_phone": "13800000004",
             "title": "服务器采购", "description": "[SEED] 企业级服务器采购",
             "template_id": "seed-qt-002", "status": "draft",
             "subtotal": 75000.0, "tax_rate": 13.0, "tax_amount": 9750.0, "total_amount": 84750.0,
             "valid_until": NOW + timedelta(days=15), "sales_id": "sales-002", "sales_name": "李销售"},
            {"id": "seed-quote-004", "quote_number": "SEED-Q-2025-004", "customer_id": "seed-cust-005",
             "customer_name": "京东集团", "customer_contact": "刘总监", "customer_phone": "13800000005",
             "title": "数字化转型咨询", "description": "[SEED] 数字化转型咨询服务",
             "template_id": "seed-qt-001", "status": "sent",
             "subtotal": 80000.0, "tax_rate": 6.0, "tax_amount": 4800.0, "total_amount": 84800.0,
             "valid_until": NOW + timedelta(days=30), "sales_id": "sales-001", "sales_name": "张销售"},
            {"id": "seed-quote-005", "quote_number": "SEED-Q-2025-005", "customer_id": "seed-cust-003",
             "customer_name": "字节跳动有限公司", "customer_contact": "王经理", "customer_phone": "13800000003",
             "title": "CRM标准版试用", "description": "[SEED] CRM标准版半年订阅",
             "template_id": "seed-qt-001", "status": "expired",
             "subtotal": 17994.0, "tax_rate": 6.0, "tax_amount": 1079.64, "total_amount": 19073.64,
             "valid_until": NOW - timedelta(days=10), "sales_id": "sales-002", "sales_name": "李销售"},
        ]
        for q in quotes:
            q.update({"currency": "CNY", "version": 1, "created_at": NOW - timedelta(days=20), "updated_at": NOW})
            await self._add(session, Quote, q)

        # Quote items
        items = [
            {"id": "seed-qi-001", "quote_id": "seed-quote-001", "product_id": "seed-prod-002",
             "name": "智能CRM企业版(年)", "quantity": 12.0, "unit": "月", "unit_price": 9999.0,
             "subtotal": 119988.0, "total": 119988.0, "sort_order": 1},
            {"id": "seed-qi-002", "quote_id": "seed-quote-002", "product_id": "seed-prod-002",
             "name": "智能CRM企业版(年)", "quantity": 12.0, "unit": "月", "unit_price": 9999.0,
             "subtotal": 119988.0, "total": 119988.0, "sort_order": 1},
            {"id": "seed-qi-003", "quote_id": "seed-quote-002", "product_id": "seed-prod-003",
             "name": "云ERP财务模块(年)", "quantity": 12.0, "unit": "月", "unit_price": 1999.0,
             "subtotal": 23988.0, "total": 23988.0, "sort_order": 2},
            {"id": "seed-qi-004", "quote_id": "seed-quote-003", "product_id": "seed-prod-005",
             "name": "企业级应用服务器", "quantity": 2.0, "unit": "台", "unit_price": 25000.0,
             "subtotal": 50000.0, "total": 50000.0, "sort_order": 1},
            {"id": "seed-qi-005", "quote_id": "seed-quote-003", "product_id": "seed-prod-006",
             "name": "数据存储服务器", "quantity": 1.0, "unit": "台", "unit_price": 25000.0,
             "subtotal": 25000.0, "total": 25000.0, "sort_order": 2},
            {"id": "seed-qi-006", "quote_id": "seed-quote-004", "product_id": "seed-prod-007",
             "name": "数字化转型咨询", "quantity": 1.0, "unit": "项", "unit_price": 80000.0,
             "subtotal": 80000.0, "total": 80000.0, "sort_order": 1},
            {"id": "seed-qi-007", "quote_id": "seed-quote-005", "product_id": "seed-prod-001",
             "name": "智能CRM标准版(半年)", "quantity": 6.0, "unit": "月", "unit_price": 2999.0,
             "subtotal": 17994.0, "total": 17994.0, "sort_order": 1},
        ]
        for it in items:
            it.update({"item_type": "product", "created_at": NOW - timedelta(days=20)})
            await self._add(session, QuoteItem, it)

    # ── Orders + Items ──────────────────────────────────────────
    async def _seed_orders(self, session):
        from app.models.order.models import Order, OrderItem
        self.log("Seeding orders...")
        orders = [
            {"id": "seed-ord-001", "order_number": "SEED-O-2025-001", "customer_id": "seed-cust-001",
             "customer_name": "华为技术有限公司", "customer_contact": "张经理", "customer_phone": "13800000001",
             "quote_id": "seed-quote-001", "title": "CRM企业版采购", "description": "[SEED] CRM企业版年度订阅",
             "status": "completed", "payment_status": "paid",
             "subtotal": 119988.0, "tax_rate": 6.0, "tax_amount": 7199.28, "total_amount": 127187.28,
             "paid_amount": 127187.28, "remaining_amount": 0.0,
             "sales_id": "sales-001", "sales_name": "张销售"},
            {"id": "seed-ord-002", "order_number": "SEED-O-2025-002", "customer_id": "seed-cust-002",
             "customer_name": "腾讯科技有限公司", "customer_contact": "李总监", "customer_phone": "13800000002",
             "title": "CRM标准版采购", "description": "[SEED] CRM标准版年度订阅",
             "status": "processing", "payment_status": "partial",
             "subtotal": 35988.0, "tax_rate": 6.0, "tax_amount": 2159.28, "total_amount": 38147.28,
             "paid_amount": 19000.0, "remaining_amount": 19147.28,
             "sales_id": "sales-001", "sales_name": "张销售"},
            {"id": "seed-ord-003", "order_number": "SEED-O-2025-003", "customer_id": "seed-cust-004",
             "customer_name": "阿里巴巴集团", "customer_contact": "赵经理", "customer_phone": "13800000004",
             "title": "服务器采购", "description": "[SEED] 企业级服务器采购",
             "status": "confirmed", "payment_status": "pending",
             "subtotal": 50000.0, "tax_rate": 13.0, "tax_amount": 6500.0, "total_amount": 56500.0,
             "paid_amount": 0.0, "remaining_amount": 56500.0,
             "sales_id": "sales-002", "sales_name": "李销售"},
            {"id": "seed-ord-004", "order_number": "SEED-O-2025-004", "customer_id": "seed-cust-005",
             "customer_name": "京东集团", "customer_contact": "刘总监", "customer_phone": "13800000005",
             "title": "技术支持服务", "description": "[SEED] 7x24技术支持年度服务",
             "status": "delivered", "payment_status": "paid",
             "subtotal": 60000.0, "tax_rate": 6.0, "tax_amount": 3600.0, "total_amount": 63600.0,
             "paid_amount": 63600.0, "remaining_amount": 0.0,
             "sales_id": "sales-001", "sales_name": "张销售"},
        ]
        for o in orders:
            o.update({"currency": "CNY", "created_at": NOW - timedelta(days=15), "updated_at": NOW})
            await self._add(session, Order, o)

        # Order items
        oitems = [
            {"id": "seed-oi-001", "order_id": "seed-ord-001", "product_id": "seed-prod-002",
             "name": "智能CRM企业版(年)", "quantity": 12.0, "unit": "月", "unit_price": 9999.0,
             "subtotal": 119988.0, "total": 119988.0, "delivered_quantity": 12.0, "sort_order": 1},
            {"id": "seed-oi-002", "order_id": "seed-ord-002", "product_id": "seed-prod-001",
             "name": "智能CRM标准版(年)", "quantity": 12.0, "unit": "月", "unit_price": 2999.0,
             "subtotal": 35988.0, "total": 35988.0, "delivered_quantity": 6.0, "sort_order": 1},
            {"id": "seed-oi-003", "order_id": "seed-ord-003", "product_id": "seed-prod-005",
             "name": "企业级应用服务器", "quantity": 2.0, "unit": "台", "unit_price": 25000.0,
             "subtotal": 50000.0, "total": 50000.0, "delivered_quantity": 0.0, "sort_order": 1},
            {"id": "seed-oi-004", "order_id": "seed-ord-004", "product_id": "seed-prod-008",
             "name": "7x24技术支持(年)", "quantity": 12.0, "unit": "月", "unit_price": 5000.0,
             "subtotal": 60000.0, "total": 60000.0, "delivered_quantity": 12.0, "sort_order": 1},
        ]
        for oi in oitems:
            oi.update({"created_at": NOW - timedelta(days=15)})
            await self._add(session, OrderItem, oi)

    # ── Payments ────────────────────────────────────────────────
    async def _seed_payments(self, session):
        from app.models.order.models import Payment
        self.log("Seeding payments...")
        pays = [
            {"id": "seed-pay-001", "order_id": "seed-ord-001", "amount": 63593.64,
             "method": "bank_transfer", "status": "completed",
             "paid_at": NOW - timedelta(days=14), "payment_number": "SEED-PAY-001",
             "notes": "[SEED] 首期付款50%"},
            {"id": "seed-pay-002", "order_id": "seed-ord-001", "amount": 63593.64,
             "method": "bank_transfer", "status": "completed",
             "paid_at": NOW - timedelta(days=3), "payment_number": "SEED-PAY-002",
             "notes": "[SEED] 尾款50%"},
            {"id": "seed-pay-003", "order_id": "seed-ord-002", "amount": 19000.0,
             "method": "bank_transfer", "status": "completed",
             "paid_at": NOW - timedelta(days=10), "payment_number": "SEED-PAY-003",
             "notes": "[SEED] 首期付款"},
        ]
        for p in pays:
            p.update({"created_at": p.get("paid_at", NOW)})
            await self._add(session, Payment, p)

    # ── Main operations ─────────────────────────────────────────
    async def seed(self):
        await check_migration_version(self.engine)
        self.log("=" * 50)
        self.log("SEED DATA - Inserting seed- prefixed records")
        self.log("=" * 50)
        async with self.async_session() as session:
            try:
                await self._seed_categories(session)
                await self._seed_products(session)
                await self._seed_customers(session)
                await self._seed_follow_ups(session)
                await self._seed_quote_templates(session)
                await self._seed_quotes(session)
                await self._seed_orders(session)
                await self._seed_payments(session)
                await session.commit()
            except Exception as e:
                await session.rollback()
                self.log(f"SEED FAILED: {e}", "ERR")
                raise
        self.log("-" * 50)
        self.log(f"Created: {self.stats['created']}, Skipped: {self.stats['skipped']}, Errors: {self.stats['errors']}")
        self.log("SEED COMPLETE", "OK")

    async def clean(self):
        self.log("=" * 50)
        self.log("CLEAN - Removing all seed- prefixed records")
        self.log("=" * 50)

        from app.models.order.models import Payment, OrderItem, Order
        from app.models.quoting.models import QuoteItem, QuoteApproval, Quote, QuoteTemplate
        from app.models.customer.models import FollowUpRecord, Customer
        from app.models.product.models import Product, ProductCategory

        # Delete in reverse FK order
        model_list = [
            Payment, OrderItem, Order,
            QuoteItem, QuoteApproval, Quote, QuoteTemplate,
            FollowUpRecord,
            Customer,
            Product, ProductCategory,
        ]
        async with self.async_session() as session:
            try:
                for model_cls in model_list:
                    tbl = model_cls.__tablename__
                    try:
                        stmt = select(model_cls).where(model_cls.id.like('seed-%'))
                        result = await session.execute(stmt)
                        rows = result.scalars().all()
                        for row in rows:
                            await session.delete(row)
                        if rows:
                            self.log(f"  {tbl}: deleted {len(rows)} rows")
                    except Exception:
                        pass  # table may not exist
                await session.commit()
            except Exception as e:
                await session.rollback()
                self.log(f"CLEAN FAILED: {e}", "ERR")
                raise
        self.log("CLEAN COMPLETE", "OK")

    async def reset(self):
        await self.clean()
        self.stats = {'created': 0, 'skipped': 0, 'errors': 0}
        await self.seed()

    async def close(self):
        await self.engine.dispose()


async def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "seed"
    seeder = Seeder()
    try:
        if cmd == "seed":
            await seeder.seed()
        elif cmd == "clean":
            await seeder.clean()
        elif cmd == "reset":
            await seeder.reset()
        else:
            print(f"Unknown command: {cmd}")
            print("Usage: python seed_data.py [seed|clean|reset]")
            sys.exit(1)
    finally:
        await seeder.close()


if __name__ == "__main__":
    asyncio.run(main())
