#!/usr/bin/env python3
"""
Enhanced database seed script with comprehensive business data.

This script creates rich sample data for demonstrating all features:
    - Products, Categories
    - Customers with complete profiles
    - Follow-ups, Quotes, Orders, Payments
    - Collection tasks, Receivable aging
    - Health scores, Risk alerts
"""

import asyncio
import os
import sys
import uuid
import json
from datetime import datetime, timedelta
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select, func

from app.core.config import settings
from app.models.customer.models import Customer, FollowUpRecord, CustomerStatus, CustomerTier
from app.models.product.models import ProductCategory, Product, ProductVersion, ProductStatus, PricingModel
from app.models.quoting.models import Quote, QuoteItem, QuoteTemplate, QuoteStatus
from app.models.order.models import Order, OrderItem, Payment, OrderStatus, PaymentStatus, PaymentMethod
from app.models.finance.models import CollectionTask, CollectionStatus, CollectionPriority
from app.models.risk.models import CustomerHealthScore, RiskAlert, AlertLevel, AlertStatus, HealthLevel

DATABASE_URL = settings.DATABASE_URL.replace('postgresql://', 'postgresql+asyncpg://')


class EnhancedDataSeeder:
    """Enhanced database seeder with business scenarios."""
    
    def __init__(self):
        self.engine = create_async_engine(DATABASE_URL, echo=False)
        self.async_session = sessionmaker(self.engine, class_=AsyncSession, expire_on_commit=False)
        
        self.category_ids = {}
        self.product_ids = []
        self.customer_ids = []
        self.quote_ids = []
        self.order_ids = []
        self.sales_users = [
            {"id": "sales-001", "name": "张三", "role": "sales_manager"},
            {"id": "sales-002", "name": "李四", "role": "sales_rep"},
            {"id": "sales-003", "name": "王五", "role": "sales_rep"},
        ]
        
    async def seed(self):
        """Run all seeders."""
        print("🌱 Starting enhanced database seeding...")
        print("=" * 60)
        
        async with self.async_session() as session:
            async with session.begin():
                # Clear existing data first
                await self._clear_all_data(session)
                
                # Seed in order (respecting foreign keys)
                await self._seed_categories(session)
                await self._seed_products(session)
                await self._seed_customers(session)
                await self._seed_follow_ups(session)
                await self._seed_quote_templates(session)
                await self._seed_quotes(session)
                await self._seed_orders_and_payments(session)
                await self._seed_collection_tasks(session)
                await self._seed_health_scores(session)
                await self._seed_risk_alerts(session)
                
        print("=" * 60)
        print("✅ Enhanced database seeding completed!")
        print(f"   📦 Categories: {len(self.category_ids)}")
        print(f"   🎁 Products: {len(self.product_ids)}")
        print(f"   👥 Customers: {len(self.customer_ids)}")
        print(f"   📄 Quotes: {len(self.quote_ids)}")
        print(f"   🛒 Orders: {len(self.order_ids)}")
        print("=" * 60)
        
    async def _clear_all_data(self, session: AsyncSession):
        """Clear all existing data in correct order."""
        print("🗑️  Clearing existing data...")
        
        try:
            # Delete in reverse dependency order - use try/except for each
            tables_to_clear = [
                RiskAlert, CustomerHealthScore, CollectionTask, CollectionReminder,
                Payment, OrderItem, Order, QuoteItem, Quote, QuoteTemplate,
                FollowUpRecord, Customer, ProductVersion, Product, ProductCategory
            ]
            
            for table in tables_to_clear:
                try:
                    await session.execute(table.__table__.delete())
                except Exception as e:
                    print(f"   ⚠️  Could not clear {table.__name__}: {e}")
                    
            print("   ✓ Data cleared")
        except Exception as e:
            print(f"   ⚠️  Error clearing data: {e}")
        
    async def _seed_categories(self, session: AsyncSession):
        """Seed product categories."""
        print("📁 Seeding categories...")
        
        categories = [
            ("软件产品", "SOFTWARE", "/", 0, None),
            ("CRM系统", "CRM", "/SOFTWARE/", 1, "SOFTWARE"),
            ("标准版", "CRM_STD", "/SOFTWARE/CRM/", 2, "CRM"),
            ("企业版", "CRM_ENT", "/SOFTWARE/CRM/", 2, "CRM"),
            ("ERP系统", "ERP", "/SOFTWARE/", 1, "SOFTWARE"),
            ("硬件产品", "HARDWARE", "/", 0, None),
            ("服务器", "SERVER", "/HARDWARE/", 1, "HARDWARE"),
            ("服务产品", "SERVICE", "/", 0, None),
            ("咨询服务", "CONSULT", "/SERVICE/", 1, "SERVICE"),
        ]
        
        for name, code, path, level, parent_code in categories:
            parent_id = self.category_ids.get(parent_code) if parent_code else None
            cat_id = str(uuid.uuid4())
            category = ProductCategory(
                id=cat_id,
                name=name,
                code=code,
                path=path,
                level=level,
                parent_id=parent_id,
                is_active=True,
            )
            session.add(category)
            self.category_ids[code] = cat_id
            
        await session.flush()
        print(f"   ✓ {len(categories)} categories created")
        
    async def _seed_products(self, session: AsyncSession):
        """Seed products with various pricing models."""
        print("🎁 Seeding products...")
        
        products = [
            # SaaS Subscription products
            ("智能CRM标准版", "CRM-STD-001", "CRM_STD", PricingModel.SUBSCRIPTION.value, 2999.00, "适合中小企业的CRM系统", ProductStatus.ACTIVE.value, True),
            ("智能CRM企业版", "CRM-ENT-001", "CRM_ENT", PricingModel.SUBSCRIPTION.value, 9999.00, "大型企业CRM解决方案", ProductStatus.ACTIVE.value, True),
            ("云ERP财务模块", "ERP-FIN-001", "ERP", PricingModel.SUBSCRIPTION.value, 1999.00, "财务管理模块", ProductStatus.ACTIVE.value, False),
            
            # One-time products
            ("CRM定制开发", "CRM-CUS-001", "CRM_STD", PricingModel.ONE_TIME.value, 50000.00, "定制开发服务", ProductStatus.ACTIVE.value, False),
            ("企业级服务器", "SRV-001", "SERVER", PricingModel.ONE_TIME.value, 25000.00, "高性能服务器", ProductStatus.ACTIVE.value, True),
            ("数据存储服务器", "SRV-002", "SERVER", PricingModel.ONE_TIME.value, 35000.00, "大容量存储服务器", ProductStatus.INACTIVE.value, False),
            
            # Usage-based products
            ("商业智能分析平台", "BI-001", "CRM_STD", PricingModel.USAGE_BASED.value, 0.50, "按使用量计费的数据分析", ProductStatus.ACTIVE.value, True),
            
            # Service products
            ("数字化转型咨询", "SVC-001", "CONSULT", PricingModel.ONE_TIME.value, 80000.00, "数字化转型咨询", ProductStatus.ACTIVE.value, False),
            ("7x24技术支持", "SVC-002", "CONSULT", PricingModel.SUBSCRIPTION.value, 5000.00, "全年无休技术支持", ProductStatus.ACTIVE.value, False),
        ]
        
        for name, code, cat_code, pricing, price, desc, status, featured in products:
            product = Product(
                id=str(uuid.uuid4()),
                name=name,
                code=code,
                category_id=self.category_ids.get(cat_code),
                product_type="software" if "CRM" in code or "ERP" in code or "BI" in code else "hardware" if "SRV" in code else "service",
                pricing_model=pricing,
                base_price=price,
                description=desc,
                status=status,
                is_featured=featured,
                version="1.0.0",
                currency="CNY",
            )
            session.add(product)
            self.product_ids.append(product.id)
            
        await session.flush()
        print(f"   ✓ {len(products)} products created")
        
    async def _seed_customers(self, session: AsyncSession):
        """Seed customers with diverse profiles."""
        print("👥 Seeding customers...")
        
        customers = [
            # S-tier: Strategic accounts
            ("华为技术有限公司", "张经理", "13800138001", "zhang@huawei.com", 
             "科技/通信", "10000+", "深圳", CustomerStatus.SIGNED.value, CustomerTier.S.value, 95, "sales-001"),
            ("腾讯科技", "李总监", "13800138002", "li@tencent.com",
             "互联网", "10000+", "深圳", CustomerStatus.SIGNED.value, CustomerTier.S.value, 92, "sales-001"),
             
            # A-tier: Key accounts
            ("阿里巴巴", "赵经理", "13800138003", "zhao@alibaba.com",
             "电商/科技", "10000+", "杭州", CustomerStatus.NEGOTIATING.value, CustomerTier.A.value, 88, "sales-001"),
            ("字节跳动", "王经理", "13800138004", "wang@bytedance.com",
             "互联网", "5000-10000", "北京", CustomerStatus.FOLLOWING.value, CustomerTier.A.value, 85, "sales-002"),
            ("京东集团", "刘总监", "13800138005", "liu@jd.com",
             "电商/物流", "10000+", "北京", CustomerStatus.QUOTED.value, CustomerTier.A.value, 86, "sales-002"),
             
            # B-tier: Regular accounts
            ("美团点评", "陈经理", "13800138006", "chen@meituan.com",
             "互联网", "5000-10000", "北京", CustomerStatus.FOLLOWING.value, CustomerTier.B.value, 72, "sales-002"),
            ("小米科技", "周经理", "13800138007", "zhou@xiaomi.com",
             "科技/消费电子", "10000+", "北京", CustomerStatus.POTENTIAL.value, CustomerTier.B.value, 75, "sales-003"),
            ("网易", "吴经理", "13800138008", "wu@netease.com",
             "互联网/游戏", "5000-10000", "杭州", CustomerStatus.QUOTED.value, CustomerTier.B.value, 70, "sales-003"),
             
            # C-tier: Small accounts
            ("知乎", "郑经理", "13800138009", "zheng@zhihu.com",
             "互联网/内容", "500-1000", "北京", CustomerStatus.POTENTIAL.value, CustomerTier.C.value, 55, "sales-003"),
            ("B站", "钱经理", "13800138010", "qian@bilibili.com",
             "互联网/视频", "1000-5000", "上海", CustomerStatus.POTENTIAL.value, CustomerTier.C.value, 58, "sales-003"),
            ("快手科技", "冯经理", "13800138011", "feng@kuaishou.com",
             "互联网/短视频", "1000-5000", "北京", CustomerStatus.LOST.value, CustomerTier.C.value, 45, "sales-003"),
             
            # More diverse customers
            ("招商银行", "孙行长", "13800138012", "sun@cmb.com",
             "金融", "10000+", "深圳", CustomerStatus.SIGNED.value, CustomerTier.S.value, 90, "sales-001"),
            ("中国平安", "马经理", "13800138013", "ma@pingan.com",
             "金融/保险", "10000+", "深圳", CustomerStatus.NEGOTIATING.value, CustomerTier.A.value, 82, "sales-001"),
            ("比亚迪", "李工", "13800138014", "li@byd.com",
             "汽车/制造", "10000+", "深圳", CustomerStatus.FOLLOWING.value, CustomerTier.A.value, 78, "sales-002"),
        ]
        
        for name, contact, phone, email, industry, scale, region, status, tier, score, sales_id in customers:
            # Calculate last contact based on status
            if status == CustomerStatus.SIGNED.value:
                days_ago = 7
            elif status == CustomerStatus.NEGOTIATING.value:
                days_ago = 3
            elif status == CustomerStatus.FOLLOWING.value:
                days_ago = 14
            else:
                days_ago = 45
                
            customer = Customer(
                id=str(uuid.uuid4()),
                name=name,
                contact_name=contact,
                phone=phone,
                email=email,
                industry=industry,
                company_scale=scale,
                region=region,
                status=status,
                tier=tier,
                score=score,
                owner_id=sales_id,
                last_contact_at=datetime.utcnow() - timedelta(days=days_ago),
                rfm_recency=max(0, 100 - days_ago * 2),
                rfm_frequency=60 + score // 5,
                rfm_monetary=score,
            )
            session.add(customer)
            self.customer_ids.append(customer.id)
            
        await session.flush()
        print(f"   ✓ {len(customers)} customers created")
        
    async def _seed_follow_ups(self, session: AsyncSession):
        """Seed follow-up records."""
        print("📞 Seeding follow-up records...")
        
        follow_up_types = ["phone", "visit", "email", "wechat"]
        contents = [
            "电话沟通产品需求，客户对CRM系统表现出浓厚兴趣，希望能安排产品演示。",
            "邮件发送产品方案和报价单，等待客户反馈。",
            "现场拜访，演示系统核心功能，客户对销售漏斗模块特别满意。",
            "微信跟进，解答客户关于数据安全的疑问。",
            "电话回访，确认合同条款细节，预计下周签约。",
        ]
        
        count = 0
        for i, customer_id in enumerate(self.customer_ids):
            num_followups = 2 + (i % 6)  # 2-7 follow-ups per customer
            
            for j in range(num_followups):
                days_ago = (num_followups - j) * 5 + (i * 2)
                
                follow_up = FollowUpRecord(
                    id=str(uuid.uuid4()),
                    customer_id=customer_id,
                    follow_up_type=follow_up_types[j % 4],
                    content=contents[j % 5],
                    sales_id=self.sales_users[j % 3]["id"],
                    created_at=datetime.utcnow() - timedelta(days=days_ago),
                )
                session.add(follow_up)
                count += 1
                
        await session.flush()
        print(f"   ✓ {count} follow-up records created")
        
    async def _seed_quote_templates(self, session: AsyncSession):
        """Seed quote templates."""
        print("📋 Seeding quote templates...")
        
        templates = [
            {
                "name": "标准软件报价",
                "code": "STD_SW",
                "title_template": "软件产品报价单",
                "terms": "付款方式：合同签订后支付50%，验收后支付50%。\n交付周期：30个工作日。\n质保期：1年免费技术支持。",
                "tax_rate": 6.0,
            },
            {
                "name": "硬件设备报价",
                "code": "STD_HW",
                "title_template": "硬件设备报价单",
                "terms": "付款方式：款到发货。\n保修期：3年质保，终身维护。\n送货：免费送货上门。",
                "tax_rate": 13.0,
            },
            {
                "name": "订阅服务报价",
                "code": "STD_SUB",
                "title_template": "SaaS订阅服务报价单",
                "terms": "付款方式：按年预付。\n服务期限：1年，到期可续约。\nSLA：99.9%可用性保证。",
                "tax_rate": 6.0,
            },
        ]
        
        for data in templates:
            template = QuoteTemplate(
                id=str(uuid.uuid4()),
                name=data["name"],
                code=data["code"],
                description=f"{data['name']}模板",
                title_template=data["title_template"],
                terms_template=data["terms"],
                default_valid_days=30,
                default_tax_rate=data["tax_rate"],
                is_active=True,
            )
            session.add(template)
            
        await session.flush()
        print(f"   ✓ {len(templates)} quote templates created")
        
    async def _seed_quotes(self, session: AsyncSession):
        """Seed quotes with various statuses."""
        print("📄 Seeding quotes...")
        
        quote_scenarios = [
            # (customer_idx, status, days_ago, total_amount)
            (0, QuoteStatus.ACCEPTED.value, 60, 125000),   # Huawei - accepted
            (1, QuoteStatus.SENT.value, 30, 89000),        # Tencent - sent
            (2, QuoteStatus.APPROVED.value, 15, 156000),   # Alibaba - approved
            (3, QuoteStatus.DRAFT.value, 5, 45000),        # ByteDance - draft
            (4, QuoteStatus.PENDING_APPROVAL.value, 7, 78000),  # JD - pending approval
            (5, QuoteStatus.DECLINED.value, 45, 23000),    # Meituan - declined
            (6, QuoteStatus.EXPIRED.value, 90, 34000),     # Xiaomi - expired
            (10, QuoteStatus.SENT.value, 10, 120000),      # CMB - sent
            (11, QuoteStatus.NEGOTIATING.value, 20, 200000),  # PingAn - negotiating
        ]
        
        for idx, (cust_idx, status, days_ago, total) in enumerate(quote_scenarios):
            if cust_idx >= len(self.customer_ids):
                continue
                
            customer_id = self.customer_ids[cust_idx]
            
            quote = Quote(
                id=str(uuid.uuid4()),
                quote_number=f"QT-202502-{idx+1:04d}",
                customer_id=customer_id,
                sales_id=self.sales_users[idx % 3]["id"],
                title=f"企业数字化转型解决方案报价",
                status=status,
                subtotal=total * 0.94,
                tax_amount=total * 0.06,
                total_amount=total,
                valid_until=datetime.utcnow() + timedelta(days=30) if status in [QuoteStatus.DRAFT.value, QuoteStatus.SENT.value] else datetime.utcnow() - timedelta(days=10),
                created_at=datetime.utcnow() - timedelta(days=days_ago),
            )
            session.add(quote)
            self.quote_ids.append(quote.id)
            
            # Add quote items
            items = [
                ("智能CRM企业版", 1, 9999, 0),
                ("实施服务费", 1, total * 0.3, 10),
                ("定制开发", 1, total * 0.5, 0),
                ("技术支持(年)", 1, 5000, 0),
            ]
            
            for item_idx, (name, qty, price, discount) in enumerate(items[:2]):
                if price > 0:
                    item = QuoteItem(
                        id=str(uuid.uuid4()),
                        quote_id=quote.id,
                        name=name,
                        item_type="product",
                        quantity=qty,
                        unit_price=price,
                        discount_percent=discount,
                        sort_order=item_idx,
                    )
                    session.add(item)
                    
        await session.flush()
        print(f"   ✓ {len(self.quote_ids)} quotes created")
        
    async def _seed_orders_and_payments(self, session: AsyncSession):
        """Seed orders with various payment statuses."""
        print("🛒 Seeding orders and payments...")
        
        # Create orders for accepted quotes and some new ones
        order_scenarios = [
            # (customer_idx, status, payment_status, total, paid, days_ago)
            (0, OrderStatus.COMPLETED.value, PaymentStatus.PAID.value, 125000, 125000, 45),      # Huawei - completed
            (1, OrderStatus.PROCESSING.value, PaymentStatus.PARTIAL.value, 89000, 44500, 20),    # Tencent - partial
            (2, OrderStatus.CONFIRMED.value, PaymentStatus.PENDING.value, 156000, 0, 10),        # Alibaba - pending
            (10, OrderStatus.SHIPPED.value, PaymentStatus.OVERDUE.value, 200000, 100000, 40),    # CMB - overdue
            (11, OrderStatus.DELIVERED.value, PaymentStatus.PARTIAL.value, 150000, 75000, 35),   # PingAn - partial
            (5, OrderStatus.CONFIRMED.value, PaymentStatus.PENDING.value, 45000, 0, 5),          # Meituan - pending
            (6, OrderStatus.PROCESSING.value, PaymentStatus.PENDING.value, 67000, 0, 15),        # Xiaomi - pending
            (0, OrderStatus.DRAFT.value, PaymentStatus.PENDING.value, 80000, 0, 2),              # Huawei new - draft
        ]
        
        for idx, (cust_idx, status, pay_status, total, paid, days_ago) in enumerate(order_scenarios):
            if cust_idx >= len(self.customer_ids):
                continue
                
            customer_id = self.customer_ids[cust_idx]
            
            order = Order(
                id=str(uuid.uuid4()),
                order_number=f"ORD-202502-{idx+1:04d}",
                customer_id=customer_id,
                sales_id=self.sales_users[idx % 3]["id"],
                title=f"企业软件采购订单",
                status=status,
                subtotal=total,
                total_amount=total,
                paid_amount=paid,
                remaining_amount=total - paid,
                payment_status=pay_status,
                created_at=datetime.utcnow() - timedelta(days=days_ago),
            )
            session.add(order)
            self.order_ids.append(order.id)
            
            # Add order items
            for item_idx in range(2):
                item = OrderItem(
                    id=str(uuid.uuid4()),
                    order_id=order.id,
                    name=f"软件产品{item_idx+1}",
                    quantity=1,
                    unit_price=total / 2,
                    total=total / 2,
                    sort_order=item_idx,
                )
                session.add(item)
                
            # Add payments for paid/partial orders
            if paid > 0:
                # Deposit payment
                deposit = Payment(
                    id=str(uuid.uuid4()),
                    order_id=order.id,
                    payment_number=f"PAY-202502-{idx*2+1:04d}",
                    amount=min(paid, total * 0.5),
                    method=PaymentMethod.BANK_TRANSFER.value,
                    status="completed",
                    is_deposit=True,
                    paid_at=datetime.utcnow() - timedelta(days=days_ago - 5),
                )
                session.add(deposit)
                
                # Final payment if fully paid
                if paid >= total:
                    final = Payment(
                        id=str(uuid.uuid4()),
                        order_id=order.id,
                        payment_number=f"PAY-202502-{idx*2+2:04d}",
                        amount=total - deposit.amount,
                        method=PaymentMethod.BANK_TRANSFER.value,
                        status="completed",
                        is_final=True,
                        paid_at=datetime.utcnow() - timedelta(days=5),
                    )
                    session.add(final)
                    
        await session.flush()
        print(f"   ✓ {len(self.order_ids)} orders created")
        
    async def _seed_collection_tasks(self, session: AsyncSession):
        """Seed collection tasks for overdue payments."""
        print("💰 Seeding collection tasks...")
        
        # Get orders with pending/overdue payments
        result = await session.execute(
            select(Order).where(
                Order.payment_status.in_([PaymentStatus.PENDING.value, PaymentStatus.OVERDUE.value])
            )
        )
        overdue_orders = result.scalars().all()
        
        for idx, order in enumerate(overdue_orders):
            # Create collection task
            task = CollectionTask(
                id=str(uuid.uuid4()),
                order_id=order.id,
                customer_id=order.customer_id,
                assigned_to=order.sales_id,
                amount_due=order.remaining_amount,
                amount_collected=0,
                status=CollectionStatus.PENDING.value if idx < 2 else CollectionStatus.IN_PROGRESS.value,
                priority=CollectionPriority.HIGH.value if order.payment_status == PaymentStatus.OVERDUE.value else CollectionPriority.MEDIUM.value,
                due_date=datetime.utcnow() + timedelta(days=30),
                follow_up_count=idx % 3,
                created_at=datetime.utcnow() - timedelta(days=idx * 5),
            )
            session.add(task)
            
        print(f"   ✓ {len(overdue_orders)} collection tasks created")
        
    async def _seed_health_scores(self, session: AsyncSession):
        """Seed customer health scores."""
        print("❤️  Seeding health scores...")
        
        for idx, customer_id in enumerate(self.customer_ids):
            # Vary scores for demonstration
            base_score = 95 - (idx * 5) % 60  # Range from 35-95
            
            if base_score >= 80:
                level = HealthLevel.HEALTHY.value
                factors = ["付款及时", "互动频繁"] if idx % 2 == 0 else ["增长迅速"]
            elif base_score >= 60:
                level = HealthLevel.ATTENTION.value
                factors = ["近期互动减少"] if idx % 2 == 0 else ["订单量下降"]
            elif base_score >= 40:
                level = HealthLevel.RISK.value
                factors = ["付款逾期", "多次投诉"]
            else:
                level = HealthLevel.HIGH_RISK.value
                factors = ["长期失联", "严重逾期"]
                
            score = CustomerHealthScore(
                id=str(uuid.uuid4()),
                customer_id=customer_id,
                overall_score=base_score,
                payment_score=base_score + (5 if idx % 2 == 0 else -10),
                interaction_score=base_score + (10 if idx % 3 == 0 else -5),
                growth_score=base_score + (idx % 15),
                satisfaction_score=base_score - (idx % 10),
                health_level=level,
                positive_factors=[f for f in factors if f in ["付款及时", "互动频繁", "增长迅速"]],
                risk_factors=[f for f in factors if f not in ["付款及时", "互动频繁", "增长迅速"]],
                calculated_at=datetime.utcnow() - timedelta(days=idx),
            )
            session.add(score)
            
        print(f"   ✓ {len(self.customer_ids)} health scores created")
        
    async def _seed_risk_alerts(self, session: AsyncSession):
        """Seed risk alerts."""
        print("⚠️  Seeding risk alerts...")
        
        alerts = [
            # (customer_idx, level, type, title, days_ago)
            (10, AlertLevel.HIGH.value, "payment_overdue", "招商银行账款逾期30天", 30),
            (11, AlertLevel.MEDIUM.value, "payment_overdue", "平安保险账款逾期15天", 15),
            (8, AlertLevel.LOW.value, "no_interaction", "网易45天无互动记录", 45),
            (9, AlertLevel.LOW.value, "no_interaction", "知乎60天无互动记录", 60),
            (5, AlertLevel.MEDIUM.value, "order_decline", "美团近期订单量下降50%", 20),
        ]
        
        for cust_idx, level, alert_type, title, days_ago in alerts:
            if cust_idx >= len(self.customer_ids):
                continue
                
            alert = RiskAlert(
                id=str(uuid.uuid4()),
                customer_id=self.customer_ids[cust_idx],
                alert_type=alert_type,
                alert_level=level,
                signal_type=alert_type,
                title=title,
                description=f"系统检测到{title}，建议及时跟进处理。",
                suggested_action="联系客户了解具体情况，制定解决方案。",
                status=AlertStatus.ACTIVE.value,
                assigned_to=self.sales_users[cust_idx % 3]["id"],
                created_at=datetime.utcnow() - timedelta(days=days_ago),
            )
            session.add(alert)
            
        print(f"   ✓ {len(alerts)} risk alerts created")
        
    async def close(self):
        """Close database connection."""
        await self.engine.dispose()


async def main():
    """Main entry point."""
    seeder = EnhancedDataSeeder()
    try:
        await seeder.seed()
    finally:
        await seeder.close()


if __name__ == "__main__":
    asyncio.run(main())
