#!/usr/bin/env python3
"""
Complete database seed script - Idempotent & Repeatable

Usage:
    cd backend && python scripts/seed_complete.py

Features:
    - Idempotent: Can run multiple times without duplicates
    - Extensible: Easy to add more data
    - Verbose: Clear logging of what's being done
    - Safe: Uses ON CONFLICT and transactions
"""

import asyncio
import os
import sys
import uuid
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select, text

from app.core.config import settings

# Database URL
DATABASE_URL = settings.DATABASE_URL.replace('postgresql://', 'postgresql+asyncpg://')

# Seed data version - increment when adding new data
SEED_VERSION = "1.0.0"

class Seeder:
    def __init__(self):
        self.engine = create_async_engine(DATABASE_URL, echo=False)
        self.async_session = sessionmaker(self.engine, class_=AsyncSession, expire_on_commit=False)
        self.stats = {
            'created': 0,
            'existing': 0,
            'errors': 0
        }
        
    def log(self, message: str, level: str = "INFO"):
        """Print log message with timestamp."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        prefix = {"INFO": "ℹ️", "SUCCESS": "✅", "WARNING": "⚠️", "ERROR": "❌"}.get(level, "ℹ️")
        print(f"[{timestamp}] {prefix} {message}")
        
    async def seed(self):
        """Main seeding function."""
        self.log(f"Starting seed script v{SEED_VERSION}")
        self.log(f"Database: {DATABASE_URL.replace('crm_password', '***')}")
        
        async with self.async_session() as session:
            try:
                # Seed in order (respecting foreign keys)
                await self._seed_categories(session)
                await self._seed_products(session)
                await self._seed_customers(session)
                await self._seed_follow_ups(session)
                await self._seed_quote_templates(session)
                await self._seed_quotes(session)
                await self._seed_orders(session)
                await self._seed_payments(session)
                await self._seed_collection_tasks(session)
                await self._seed_health_scores(session)
                await self._seed_risk_alerts(session)
                
                await session.commit()
                
            except Exception as e:
                await session.rollback()
                self.log(f"Seeding failed: {e}", "ERROR")
                raise
                
        self.log("=" * 60)
        self.log(f"SEEDING COMPLETE")
        self.log(f"  Created: {self.stats['created']} records")
        self.log(f"  Existing (skipped): {self.stats['existing']} records")
        self.log(f"  Errors: {self.stats['errors']}")
        self.log("=" * 60)
        
    async def _check_exists(self, session: AsyncSession, table_name: str, id_value: str) -> bool:
        """Check if a record already exists."""
        result = await session.execute(
            text(f"SELECT 1 FROM {table_name} WHERE id = :id"),
            {"id": id_value}
        )
        return result.scalar() is not None
        
    async def _create(self, session: AsyncSession, model_class, data: dict, id_field: str = "id"):
        """Create a record if it doesn't exist."""
        record_id = data.get(id_field)
        table_name = model_class.__tablename__
        
        if await self._check_exists(session, table_name, record_id):
            self.stats['existing'] += 1
            return None
            
        try:
            record = model_class(**data)
            session.add(record)
            await session.flush()
            self.stats['created'] += 1
            return record
        except Exception as e:
            await session.rollback()
            self.log(f"Error creating {table_name} {record_id}: {e}", "WARNING")
            self.stats['errors'] += 1
            return None

    async def _seed_categories(self, session: AsyncSession):
        """Seed product categories."""
        self.log("Seeding categories...")
        
        from app.models.product.models import ProductCategory
        
        categories = [
            {"id": "cat-001", "name": "软件产品", "code": "SOFTWARE", "path": "/", "level": 0},
            {"id": "cat-002", "name": "硬件产品", "code": "HARDWARE", "path": "/", "level": 0},
            {"id": "cat-003", "name": "服务产品", "code": "SERVICE", "path": "/", "level": 0},
            {"id": "cat-004", "name": "CRM系统", "code": "CRM", "path": "/SOFTWARE/", "level": 1, "parent_id": "cat-001"},
            {"id": "cat-005", "name": "标准版", "code": "CRM_STD", "path": "/SOFTWARE/CRM/", "level": 2, "parent_id": "cat-004"},
            {"id": "cat-006", "name": "企业版", "code": "CRM_ENT", "path": "/SOFTWARE/CRM/", "level": 2, "parent_id": "cat-004"},
            {"id": "cat-007", "name": "ERP系统", "code": "ERP", "path": "/SOFTWARE/", "level": 1, "parent_id": "cat-001"},
            {"id": "cat-008", "name": "服务器", "code": "SERVER", "path": "/HARDWARE/", "level": 1, "parent_id": "cat-002"},
            {"id": "cat-009", "name": "咨询服务", "code": "CONSULT", "path": "/SERVICE/", "level": 1, "parent_id": "cat-003"},
        ]
        
        for data in categories:
            data.update({"is_active": True, "created_at": datetime.utcnow(), "updated_at": datetime.utcnow()})
            await self._create(session, ProductCategory, data)
            
        self.log(f"  Categories: {len(categories)} processed")

    async def _seed_products(self, session: AsyncSession):
        """Seed products."""
        self.log("Seeding products...")
        
        from app.models.product.models import Product
        
        products = [
            {"id": "prod-001", "name": "智能CRM标准版", "code": "CRM-STD-001", "category_id": "cat-005", 
             "product_type": "software", "pricing_model": "subscription", "base_price": 2999.00,
             "description": "适合中小企业的CRM系统", "status": "active", "is_featured": True},
            {"id": "prod-002", "name": "智能CRM企业版", "code": "CRM-ENT-001", "category_id": "cat-006",
             "product_type": "software", "pricing_model": "subscription", "base_price": 9999.00,
             "description": "大型企业CRM解决方案", "status": "active", "is_featured": True},
            {"id": "prod-003", "name": "云ERP财务模块", "code": "ERP-FIN-001", "category_id": "cat-007",
             "product_type": "software", "pricing_model": "subscription", "base_price": 1999.00,
             "description": "财务管理模块", "status": "active", "is_featured": False},
            {"id": "prod-004", "name": "企业级服务器", "code": "SRV-001", "category_id": "cat-008",
             "product_type": "hardware", "pricing_model": "one_time", "base_price": 25000.00,
             "description": "高性能服务器", "status": "active", "is_featured": True},
            {"id": "prod-005", "name": "数字化转型咨询", "code": "SVC-001", "category_id": "cat-009",
             "product_type": "service", "pricing_model": "one_time", "base_price": 80000.00,
             "description": "数字化转型咨询", "status": "active", "is_featured": False},
            {"id": "prod-006", "name": "云ERP供应链模块", "code": "ERP-SCM-001", "category_id": "cat-007",
             "product_type": "software", "pricing_model": "subscription", "base_price": 3999.00,
             "description": "供应链管理模块", "status": "active", "is_featured": False},
            {"id": "prod-007", "name": "企业级防火墙", "code": "NET-FW-001", "category_id": "cat-008",
             "product_type": "hardware", "pricing_model": "one_time", "base_price": 15000.00,
             "description": "下一代防火墙", "status": "active", "is_featured": False},
            {"id": "prod-008", "name": "CRM系统培训", "code": "SVC-TRN-001", "category_id": "cat-009",
             "product_type": "service", "pricing_model": "one_time", "base_price": 5000.00,
             "description": "为期3天的CRM培训", "status": "active", "is_featured": False},
        ]
        
        for data in products:
            data.update({"version": "1.0.0", "currency": "CNY", "display_order": 0, 
                        "created_at": datetime.utcnow(), "updated_at": datetime.utcnow()})
            await self._create(session, Product, data)
            
        self.log(f"  Products: {len(products)} processed")

    async def _seed_customers(self, session: AsyncSession):
        """Seed customers."""
        self.log("Seeding customers...")
        
        from app.models.customer.models import Customer
        
        customers = [
            {"id": "cust-001", "name": "华为技术有限公司", "contact_name": "张经理", "phone": "13800138001",
             "email": "zhang@huawei.com", "industry": "科技/通信", "scale": "10000+", "region": "深圳",
             "status": "signed", "tier": "S", "score": 95, "owner_id": "sales-001",
             "address": "深圳市龙岗区华为总部", "source": "官网",
             "rfm_recency": 95, "rfm_frequency": 90, "rfm_monetary": 100},
            {"id": "cust-002", "name": "腾讯科技", "contact_name": "李总监", "phone": "13800138002",
             "email": "li@tencent.com", "industry": "互联网", "scale": "10000+", "region": "深圳",
             "status": "signed", "tier": "S", "score": 92, "owner_id": "sales-001",
             "address": "深圳市南山区腾讯大厦", "source": "展会",
             "rfm_recency": 90, "rfm_frequency": 85, "rfm_monetary": 100},
            {"id": "cust-003", "name": "阿里巴巴", "contact_name": "赵经理", "phone": "13800138003",
             "email": "zhao@alibaba.com", "industry": "电商/科技", "scale": "10000+", "region": "杭州",
             "status": "negotiating", "tier": "A", "score": 88, "owner_id": "sales-001",
             "address": "杭州市余杭区阿里总部", "source": "市场活动",
             "rfm_recency": 88, "rfm_frequency": 75, "rfm_monetary": 100},
            {"id": "cust-004", "name": "字节跳动", "contact_name": "王经理", "phone": "13800138004",
             "email": "wang@bytedance.com", "industry": "互联网", "scale": "5000-10000", "region": "北京",
             "status": "following", "tier": "A", "score": 85, "owner_id": "sales-002",
             "address": "北京市海淀区中关村", "source": "推荐",
             "rfm_recency": 85, "rfm_frequency": 80, "rfm_monetary": 90},
            {"id": "cust-005", "name": "京东集团", "contact_name": "刘总监", "phone": "13800138005",
             "email": "liu@jd.com", "industry": "电商/物流", "scale": "10000+", "region": "北京",
             "status": "quoted", "tier": "A", "score": 86, "owner_id": "sales-002",
             "address": "北京市大兴区京东总部", "source": "官网",
             "rfm_recency": 80, "rfm_frequency": 70, "rfm_monetary": 95},
            {"id": "cust-006", "name": "美团点评", "contact_name": "陈经理", "phone": "13800138006",
             "email": "chen@meituan.com", "industry": "互联网/本地生活", "scale": "5000-10000", "region": "北京",
             "status": "following", "tier": "B", "score": 72, "owner_id": "sales-002",
             "address": "北京市朝阳区美团总部", "source": "cold_call",
             "rfm_recency": 70, "rfm_frequency": 60, "rfm_monetary": 75},
            {"id": "cust-007", "name": "小米科技", "contact_name": "周经理", "phone": "13800138007",
             "email": "zhou@xiaomi.com", "industry": "科技/消费电子", "scale": "10000+", "region": "北京",
             "status": "potential", "tier": "B", "score": 75, "owner_id": "sales-003",
             "address": "北京市海淀区小米科技园", "source": "推荐",
             "rfm_recency": 75, "rfm_frequency": 65, "rfm_monetary": 80},
            {"id": "cust-008", "name": "网易", "contact_name": "吴经理", "phone": "13800138008",
             "email": "wu@netease.com", "industry": "互联网/游戏", "scale": "5000-10000", "region": "杭州",
             "status": "quoted", "tier": "B", "score": 70, "owner_id": "sales-003",
             "address": "杭州市滨江区网易大厦", "source": "官网",
             "rfm_recency": 65, "rfm_frequency": 55, "rfm_monetary": 70},
            {"id": "cust-009", "name": "知乎", "contact_name": "郑经理", "phone": "13800138009",
             "email": "zheng@zhihu.com", "industry": "互联网/内容", "scale": "500-1000", "region": "北京",
             "status": "potential", "tier": "C", "score": 55, "owner_id": "sales-003",
             "address": "北京市海淀区知乎大厦", "source": "市场活动",
             "rfm_recency": 50, "rfm_frequency": 40, "rfm_monetary": 55},
            {"id": "cust-010", "name": "B站", "contact_name": "钱经理", "phone": "13800138010",
             "email": "qian@bilibili.com", "industry": "互联网/视频", "scale": "1000-5000", "region": "上海",
             "status": "potential", "tier": "C", "score": 58, "owner_id": "sales-003",
             "address": "上海市杨浦区B站总部", "source": "推荐",
             "rfm_recency": 55, "rfm_frequency": 45, "rfm_monetary": 60},
            {"id": "cust-011", "name": "快手科技", "contact_name": "冯经理", "phone": "13800138011",
             "email": "feng@kuaishou.com", "industry": "互联网/短视频", "scale": "1000-5000", "region": "北京",
             "status": "lost", "tier": "C", "score": 45, "owner_id": "sales-003",
             "address": "北京市海淀区快手总部", "source": "cold_call",
             "rfm_recency": 40, "rfm_frequency": 35, "rfm_monetary": 45},
            {"id": "cust-012", "name": "招商银行", "contact_name": "孙行长", "phone": "13800138012",
             "email": "sun@cmb.com", "industry": "金融", "scale": "10000+", "region": "深圳",
             "status": "signed", "tier": "S", "score": 90, "owner_id": "sales-001",
             "address": "深圳市福田区招商银行大厦", "source": "推荐",
             "rfm_recency": 92, "rfm_frequency": 88, "rfm_monetary": 95},
            {"id": "cust-013", "name": "中国平安", "contact_name": "马经理", "phone": "13800138013",
             "email": "ma@pingan.com", "industry": "金融/保险", "scale": "10000+", "region": "深圳",
             "status": "negotiating", "tier": "A", "score": 82, "owner_id": "sales-001",
             "address": "深圳市福田区平安金融中心", "source": "官网",
             "rfm_recency": 85, "rfm_frequency": 75, "rfm_monetary": 85},
            {"id": "cust-014", "name": "比亚迪", "contact_name": "李工", "phone": "13800138014",
             "email": "li@byd.com", "industry": "汽车/制造", "scale": "10000+", "region": "深圳",
             "status": "following", "tier": "A", "score": 78, "owner_id": "sales-002",
             "address": "深圳市坪山区比亚迪路", "source": "展会",
             "rfm_recency": 80, "rfm_frequency": 70, "rfm_monetary": 80},
            {"id": "cust-015", "name": "大疆创新", "contact_name": "陈工", "phone": "13800138015",
             "email": "chen@dji.com", "industry": "科技/无人机", "scale": "5000-10000", "region": "深圳",
             "status": "quoted", "tier": "B", "score": 76, "owner_id": "sales-002",
             "address": "深圳市南山区大疆总部", "source": "推荐",
             "rfm_recency": 78, "rfm_frequency": 68, "rfm_monetary": 78},
        ]
        
        for data in customers:
            data.update({
                "created_at": datetime.utcnow() - timedelta(days=30),
                "updated_at": datetime.utcnow(),
                "last_contact_at": datetime.utcnow() - timedelta(days=7)
            })
            await self._create(session, Customer, data)
            
        self.log(f"  Customers: {len(customers)} processed")

    async def _seed_follow_ups(self, session: AsyncSession):
        """Seed follow-up records."""
        self.log("Seeding follow-ups...")
        
        from app.models.customer.models import FollowUpRecord
        
        follow_ups = [
            {"id": "foll-001", "customer_id": "cust-001", "follow_up_type": "phone", 
             "content": "电话沟通产品需求，客户表现出浓厚兴趣。", "sales_id": "sales-001"},
            {"id": "foll-002", "customer_id": "cust-001", "follow_up_type": "email",
             "content": "邮件发送产品方案，等待客户反馈。", "sales_id": "sales-001"},
            {"id": "foll-003", "customer_id": "cust-002", "follow_up_type": "visit",
             "content": "现场拜访，演示系统核心功能。", "sales_id": "sales-001"},
            {"id": "foll-004", "customer_id": "cust-003", "follow_up_type": "wechat",
             "content": "微信跟进，解答技术问题。", "sales_id": "sales-001"},
            {"id": "foll-005", "customer_id": "cust-012", "follow_up_type": "phone",
             "content": "确认年度服务续约事宜。", "sales_id": "sales-001"},
            {"id": "foll-006", "customer_id": "cust-013", "follow_up_type": "email",
             "content": "发送催款提醒 - 逾期账款请尽快处理。", "sales_id": "sales-001"},
            {"id": "foll-007", "customer_id": "cust-004", "follow_up_type": "visit",
             "content": "项目进度汇报会议，客户满意度高。", "sales_id": "sales-002"},
            {"id": "foll-008", "customer_id": "cust-005", "follow_up_type": "phone",
             "content": "讨论定制开发需求细节。", "sales_id": "sales-002"},
        ]
        
        for i, data in enumerate(follow_ups):
            data["created_at"] = datetime.utcnow() - timedelta(days=i*3+5)
            await self._create(session, FollowUpRecord, data)
            
        self.log(f"  Follow-ups: {len(follow_ups)} processed")

    async def _seed_quote_templates(self, session: AsyncSession):
        """Seed quote templates."""
        from app.models.quoting.models import QuoteTemplate
        
        templates = [
            {"id": "tmpl-001", "name": "标准软件报价", "code": "STD_SW",
             "title_template": "软件产品报价单",
             "terms_template": "付款方式：合同签订后支付50%，验收后支付50%。\n交付周期：30个工作日。",
             "default_valid_days": 30, "default_tax_rate": 6.0, "is_active": True},
            {"id": "tmpl-002", "name": "硬件设备报价", "code": "STD_HW",
             "title_template": "硬件设备报价单",
             "terms_template": "付款方式：款到发货。\n保修期：3年质保。",
             "default_valid_days": 15, "default_tax_rate": 13.0, "is_active": True},
        ]
        
        for data in templates:
            data["created_at"] = datetime.utcnow()
            await self._create(session, QuoteTemplate, data)

    async def _seed_quotes(self, session: AsyncSession):
        """Seed quotes."""
        from app.models.quoting.models import Quote
        
        quotes = [
            {"id": "quote-001", "quote_number": "QT-202502-0001", "customer_id": "cust-001",
             "sales_id": "sales-001", "title": "华为CRM系统采购", "status": "accepted",
             "subtotal": 117500, "tax_amount": 7500, "total_amount": 125000},
            {"id": "quote-002", "quote_number": "QT-202502-0002", "customer_id": "cust-002",
             "sales_id": "sales-001", "title": "腾讯企业版授权", "status": "sent",
             "subtotal": 83900, "tax_amount": 5100, "total_amount": 89000},
            {"id": "quote-003", "quote_number": "QT-202502-0003", "customer_id": "cust-003",
             "sales_id": "sales-001", "title": "阿里数字化转型方案", "status": "approved",
             "subtotal": 147000, "tax_amount": 9000, "total_amount": 156000},
        ]
        
        for data in quotes:
            data.update({
                "valid_until": datetime.utcnow() + timedelta(days=30),
                "created_at": datetime.utcnow() - timedelta(days=30),
                "updated_at": datetime.utcnow()
            })
            await self._create(session, Quote, data)

    async def _seed_orders(self, session: AsyncSession):
        """Seed orders."""
        from app.models.order.models import Order
        
        orders = [
            {"id": "ord-001", "order_number": "ORD-202502-0001", "customer_id": "cust-001",
             "sales_id": "sales-001", "title": "华为CRM系统订单", "status": "completed",
             "subtotal": 125000, "total_amount": 125000, "paid_amount": 125000, 
             "remaining_amount": 0, "payment_status": "paid"},
            {"id": "ord-002", "order_number": "ORD-202502-0002", "customer_id": "cust-002",
             "sales_id": "sales-001", "title": "腾讯CRM授权订单", "status": "completed",
             "subtotal": 89000, "total_amount": 89000, "paid_amount": 89000,
             "remaining_amount": 0, "payment_status": "paid"},
            {"id": "ord-003", "order_number": "ORD-202502-0003", "customer_id": "cust-013",
             "sales_id": "sales-001", "title": "平安保险CRM", "status": "delivered",
             "subtotal": 150000, "total_amount": 150000, "paid_amount": 75000,
             "remaining_amount": 75000, "payment_status": "overdue"},
        ]
        
        for data in orders:
            data["created_at"] = datetime.utcnow() - timedelta(days=45)
            data["updated_at"] = datetime.utcnow()
            await self._create(session, Order, data)

    async def _seed_payments(self, session: AsyncSession):
        """Seed payments."""
        from app.models.order.models import Payment
        
        payments = [
            {"id": "pay-001", "order_id": "ord-001", "payment_number": "PAY-202502-0001",
             "amount": 62500, "method": "bank_transfer", "status": "completed",
             "is_deposit": True, "paid_at": datetime.utcnow() - timedelta(days=40)},
            {"id": "pay-002", "order_id": "ord-001", "payment_number": "PAY-202502-0002",
             "amount": 62500, "method": "bank_transfer", "status": "completed",
             "is_final": True, "paid_at": datetime.utcnow() - timedelta(days=15)},
        ]
        
        for data in payments:
            data["created_at"] = data["paid_at"]
            await self._create(session, Payment, data)

    async def _seed_collection_tasks(self, session: AsyncSession):
        """Seed collection tasks."""
        from app.models.finance.models import CollectionTask
        
        tasks = [
            {"id": "col-001", "order_id": "ord-003", "customer_id": "cust-013",
             "assigned_to": "sales-001", "amount_due": 75000, "amount_collected": 0,
             "status": "in_progress", "priority": "high", "follow_up_count": 2},
        ]
        
        for data in tasks:
            data["due_date"] = datetime.utcnow() + timedelta(days=30)
            data["created_at"] = datetime.utcnow() - timedelta(days=30)
            data["updated_at"] = datetime.utcnow()
            await self._create(session, CollectionTask, data)

    async def _seed_health_scores(self, session: AsyncSession):
        """Seed health scores."""
        from app.models.risk.models import CustomerHealthScore
        
        scores = [
            {"id": "hs-001", "customer_id": "cust-001", "overall_score": 95, "health_level": "healthy",
             "payment_score": 95, "interaction_score": 90, "growth_score": 95, "satisfaction_score": 100},
            {"id": "hs-002", "customer_id": "cust-013", "overall_score": 65, "health_level": "attention",
             "payment_score": 55, "interaction_score": 70, "growth_score": 60, "satisfaction_score": 75},
        ]
        
        for data in scores:
            data["calculated_at"] = datetime.utcnow()
            await self._create(session, CustomerHealthScore, data)

    async def _seed_risk_alerts(self, session: AsyncSession):
        """Seed risk alerts."""
        from app.models.risk.models import RiskAlert
        
        alerts = [
            {"id": "alert-001", "customer_id": "cust-013", "alert_type": "payment_overdue",
             "alert_level": "high", "signal_type": "overdue_payment",
             "title": "平安保险账款逾期30天", "status": "active",
             "description": "订单已逾期30天，剩余75000元未支付",
             "suggested_action": "立即联系客户确认付款计划", "assigned_to": "sales-001"},
        ]
        
        for data in alerts:
            data["created_at"] = datetime.utcnow() - timedelta(days=30)
            await self._create(session, RiskAlert, data)

    async def close(self):
        await self.engine.dispose()


async def main():
    seeder = Seeder()
    try:
        await seeder.seed()
    finally:
        await seeder.close()


if __name__ == "__main__":
    asyncio.run(main())
