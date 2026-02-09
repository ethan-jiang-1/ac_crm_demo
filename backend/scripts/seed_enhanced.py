#!/usr/bin/env python3
"""
Enhanced database seed script with comprehensive business data.

This script creates rich sample data for demonstrating all features:
    - Products, Categories
    - Customers with complete profiles
    - Follow-ups, Quotes, Orders, Payments
    - Collection tasks, Receivable aging
    - Health scores, Risk alerts
    - Sales opportunities + stage history
"""

import asyncio
import json
import os
import sys
import uuid
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

from app.core.config import settings
from app.models.customer.models import Customer, FollowUpRecord, CustomerStatus, CustomerTier
from app.models.product.models import ProductCategory, Product, ProductVersion, ProductStatus, PricingModel
from app.models.quoting.models import Quote, QuoteItem, QuoteTemplate, QuoteStatus
from app.models.order.models import Order, OrderItem, Payment, OrderStatus, PaymentStatus, PaymentMethod
from app.models.finance.models import CollectionTask, CollectionReminder, CollectionStatus, CollectionPriority
from app.models.risk.models import CustomerHealthScore, RiskAlert, AlertLevel, AlertStatus, HealthLevel
from app.models.opportunity import Opportunity, OpportunityStageHistory, OpportunityStage, OpportunityStatus

DATABASE_URL = settings.DATABASE_URL.replace('postgresql://', 'postgresql+asyncpg://')


class EnhancedDataSeeder:
    """Enhanced database seeder with business scenarios."""
    
    def __init__(self):
        self.engine = create_async_engine(DATABASE_URL, echo=False)
        self.async_session = sessionmaker(self.engine, class_=AsyncSession, expire_on_commit=False)
        
        self.category_ids = {}
        self.product_ids = []
        self.product_records = []
        self.customer_ids = []
        self.customer_records = []
        self.quote_ids = []
        self.quote_records = []
        self.template_ids = []
        self.template_records = []
        self.order_ids = []
        self.order_records = []
        self.opportunity_count = 0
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
                await self._seed_opportunities(session)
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
        print(f"   🎯 Opportunities: {self.opportunity_count}")
        print("=" * 60)
        
    async def _clear_all_data(self, session: AsyncSession):
        """Clear all existing data in correct order."""
        print("🗑️  Clearing existing data...")
        
        try:
            # Delete in reverse dependency order - use try/except for each
            tables_to_clear = [
                OpportunityStageHistory, Opportunity,
                RiskAlert, CustomerHealthScore,
                CollectionReminder, CollectionTask,
                Payment, OrderItem, Order,
                QuoteItem, Quote, QuoteTemplate,
                FollowUpRecord, Customer,
                ProductVersion, Product, ProductCategory,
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
            ("客户成功管理模块", "CRM-CSM-001", "CRM_STD", PricingModel.SUBSCRIPTION.value, 1599.00, "客户成功跟进与续费管理", ProductStatus.ACTIVE.value, False),
            ("营销自动化平台", "MKT-AUTO-001", "CRM_ENT", PricingModel.SUBSCRIPTION.value, 4999.00, "线索培育与活动管理", ProductStatus.ACTIVE.value, False),
            ("移动外勤APP", "MOB-FIELD-001", "CRM_STD", PricingModel.SUBSCRIPTION.value, 899.00, "移动拜访与签到管理", ProductStatus.ACTIVE.value, False),
            ("供应链管理模块", "ERP-SCM-001", "ERP", PricingModel.SUBSCRIPTION.value, 3999.00, "供应链协同与库存优化", ProductStatus.ACTIVE.value, False),
            
            # One-time products
            ("CRM定制开发", "CRM-CUS-001", "CRM_STD", PricingModel.ONE_TIME.value, 50000.00, "定制开发服务", ProductStatus.ACTIVE.value, False),
            ("企业级服务器", "SRV-001", "SERVER", PricingModel.ONE_TIME.value, 25000.00, "高性能服务器", ProductStatus.ACTIVE.value, True),
            ("数据存储服务器", "SRV-002", "SERVER", PricingModel.ONE_TIME.value, 35000.00, "大容量存储服务器", ProductStatus.INACTIVE.value, False),
            ("安全网关设备", "SEC-GW-001", "SERVER", PricingModel.ONE_TIME.value, 18000.00, "企业边界安全网关", ProductStatus.ACTIVE.value, False),
            
            # Usage-based products
            ("商业智能分析平台", "BI-001", "CRM_STD", PricingModel.USAGE_BASED.value, 0.50, "按使用量计费的数据分析", ProductStatus.ACTIVE.value, True),
            ("AI预测引擎", "AI-PRED-001", "CRM_ENT", PricingModel.USAGE_BASED.value, 0.80, "销售预测与商机评分", ProductStatus.ACTIVE.value, True),
            
            # Service products
            ("数字化转型咨询", "SVC-001", "CONSULT", PricingModel.ONE_TIME.value, 80000.00, "数字化转型咨询", ProductStatus.ACTIVE.value, False),
            ("7x24技术支持", "SVC-002", "CONSULT", PricingModel.SUBSCRIPTION.value, 5000.00, "全年无休技术支持", ProductStatus.ACTIVE.value, False),
            ("CRM实施服务", "SVC-IMP-001", "CONSULT", PricingModel.ONE_TIME.value, 30000.00, "CRM部署与实施服务", ProductStatus.ACTIVE.value, False),
            ("数据备份服务", "SVC-BACKUP-001", "CONSULT", PricingModel.SUBSCRIPTION.value, 1200.00, "云备份与容灾服务", ProductStatus.ACTIVE.value, False),
        ]

        software_markers = ("CRM", "ERP", "BI", "MKT", "MOB", "AI")
        hardware_markers = ("SRV", "SEC", "HW")

        for name, code, cat_code, pricing, price, desc, status, featured in products:
            if any(marker in code for marker in software_markers):
                product_type = "software"
            elif any(marker in code for marker in hardware_markers):
                product_type = "hardware"
            else:
                product_type = "service"

            product = Product(
                id=str(uuid.uuid4()),
                name=name,
                code=code,
                category_id=self.category_ids.get(cat_code),
                product_type=product_type,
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
            self.product_records.append({
                "id": product.id,
                "code": code,
                "name": name,
                "base_price": price,
                "category_id": self.category_ids.get(cat_code),
                "product_type": product_type,
            })
            
        await session.flush()
        print(f"   ✓ {len(products)} products created")
        
    async def _seed_customers(self, session: AsyncSession):
        """Seed customers with diverse profiles."""
        print("👥 Seeding customers...")

        base_customers = [
            # Strategic stories
            {"name": "华为技术有限公司", "contact": "张经理", "phone": "13800138001", "email": "zhang@huawei.com",
             "industry": "科技/通信", "scale": "10000+", "region": "深圳", "status": CustomerStatus.SIGNED.value,
             "tier": CustomerTier.S.value, "score": 95, "sales_id": "sales-001", "source": "官网",
             "story": "flagship_renewal"},
            {"name": "腾讯科技", "contact": "李总监", "phone": "13800138002", "email": "li@tencent.com",
             "industry": "互联网", "scale": "10000+", "region": "深圳", "status": CustomerStatus.SIGNED.value,
             "tier": CustomerTier.S.value, "score": 92, "sales_id": "sales-001", "source": "展会",
             "story": "expansion_quote_sent"},

            # Negotiation and pipeline
            {"name": "阿里巴巴", "contact": "赵经理", "phone": "13800138003", "email": "zhao@alibaba.com",
             "industry": "电商/科技", "scale": "10000+", "region": "杭州", "status": CustomerStatus.NEGOTIATING.value,
             "tier": CustomerTier.A.value, "score": 88, "sales_id": "sales-001", "source": "推荐",
             "story": "negotiation_pending"},
            {"name": "字节跳动", "contact": "王经理", "phone": "13800138004", "email": "wang@bytedance.com",
             "industry": "互联网", "scale": "5000-10000", "region": "北京", "status": CustomerStatus.FOLLOWING.value,
             "tier": CustomerTier.A.value, "score": 85, "sales_id": "sales-002", "source": "线上投放",
             "story": "pipeline_follow"},
            {"name": "京东集团", "contact": "刘总监", "phone": "13800138005", "email": "liu@jd.com",
             "industry": "电商/物流", "scale": "10000+", "region": "北京", "status": CustomerStatus.SIGNED.value,
             "tier": CustomerTier.A.value, "score": 78, "sales_id": "sales-002", "source": "官网",
             "story": "overdue_collection"},

            # Regular accounts
            {"name": "美团点评", "contact": "陈经理", "phone": "13800138006", "email": "chen@meituan.com",
             "industry": "互联网", "scale": "5000-10000", "region": "北京", "status": CustomerStatus.FOLLOWING.value,
             "tier": CustomerTier.B.value, "score": 72, "sales_id": "sales-002", "source": "展会",
             "story": "follow_up_campaign"},
            {"name": "小米科技", "contact": "周经理", "phone": "13800138007", "email": "zhou@xiaomi.com",
             "industry": "科技/消费电子", "scale": "10000+", "region": "北京", "status": CustomerStatus.POTENTIAL.value,
             "tier": CustomerTier.B.value, "score": 75, "sales_id": "sales-003", "source": "推荐",
             "story": "lead_nurture"},
            {"name": "网易", "contact": "吴经理", "phone": "13800138008", "email": "wu@netease.com",
             "industry": "互联网/游戏", "scale": "5000-10000", "region": "杭州", "status": CustomerStatus.QUOTED.value,
             "tier": CustomerTier.B.value, "score": 68, "sales_id": "sales-003", "source": "官网",
             "story": "stagnant_quote"},

            # Small accounts
            {"name": "知乎", "contact": "郑经理", "phone": "13800138009", "email": "zheng@zhihu.com",
             "industry": "互联网/内容", "scale": "500-1000", "region": "北京", "status": CustomerStatus.POTENTIAL.value,
             "tier": CustomerTier.C.value, "score": 55, "sales_id": "sales-003", "source": "线上投放",
             "story": "light_touch"},
            {"name": "B站", "contact": "钱经理", "phone": "13800138010", "email": "qian@bilibili.com",
             "industry": "互联网/视频", "scale": "1000-5000", "region": "上海", "status": CustomerStatus.POTENTIAL.value,
             "tier": CustomerTier.C.value, "score": 58, "sales_id": "sales-003", "source": "推荐",
             "story": "trial_interest"},
            {"name": "快手科技", "contact": "冯经理", "phone": "13800138011", "email": "feng@kuaishou.com",
             "industry": "互联网/短视频", "scale": "1000-5000", "region": "北京", "status": CustomerStatus.LOST.value,
             "tier": CustomerTier.C.value, "score": 42, "sales_id": "sales-003", "source": "cold_call",
             "story": "lost_competitor"},

            # Finance-related stories
            {"name": "招商银行", "contact": "孙行长", "phone": "13800138012", "email": "sun@cmb.com",
             "industry": "金融", "scale": "10000+", "region": "深圳", "status": CustomerStatus.SIGNED.value,
             "tier": CustomerTier.S.value, "score": 90, "sales_id": "sales-001", "source": "推荐",
             "story": "strategic_upgrade"},
            {"name": "中国平安", "contact": "马经理", "phone": "13800138013", "email": "ma@pingan.com",
             "industry": "金融/保险", "scale": "10000+", "region": "深圳", "status": CustomerStatus.SIGNED.value,
             "tier": CustomerTier.A.value, "score": 62, "sales_id": "sales-001", "source": "官网",
             "story": "risk_overdue"},
            {"name": "比亚迪", "contact": "李工", "phone": "13800138014", "email": "li@byd.com",
             "industry": "汽车/制造", "scale": "10000+", "region": "深圳", "status": CustomerStatus.FOLLOWING.value,
             "tier": CustomerTier.A.value, "score": 78, "sales_id": "sales-002", "source": "展会",
             "story": "pilot_following"},
        ]

        extra_industries = ["制造", "教育", "医疗", "物流", "地产", "新能源", "零售", "媒体", "政务", "旅游"]
        extra_regions = ["北京", "上海", "深圳", "杭州", "广州", "成都", "重庆", "苏州", "南京", "武汉"]
        extra_sources = ["官网", "展会", "推荐", "线上投放", "合作伙伴", "渠道"]
        extra_scales = ["1000-5000", "5000-10000", "100-500", "500-1000", "10000+", "50-100"]
        extra_statuses = [
            CustomerStatus.POTENTIAL.value,
            CustomerStatus.FOLLOWING.value,
            CustomerStatus.QUOTED.value,
            CustomerStatus.NEGOTIATING.value,
            CustomerStatus.SIGNED.value,
            CustomerStatus.LOST.value,
        ]
        extra_tiers = [CustomerTier.S.value, CustomerTier.A.value, CustomerTier.B.value, CustomerTier.C.value]

        def score_for_tier(tier: str, idx: int) -> int:
            base = {
                CustomerTier.S.value: 92,
                CustomerTier.A.value: 82,
                CustomerTier.B.value: 68,
                CustomerTier.C.value: 52,
            }[tier]
            return max(35, min(98, base + (idx % 5) * 2 - 4))

        for i in range(1, 21):
            tier = extra_tiers[i % len(extra_tiers)]
            status = extra_statuses[i % len(extra_statuses)]
            sales_id = self.sales_users[i % len(self.sales_users)]["id"]
            base_customers.append({
                "name": f"示例客户{i:02d}有限公司",
                "contact": f"联系人{i:02d}",
                "phone": f"1390000{i:04d}",
                "email": f"demo{i:02d}@example.com",
                "industry": extra_industries[i % len(extra_industries)],
                "scale": extra_scales[i % len(extra_scales)],
                "region": extra_regions[i % len(extra_regions)],
                "status": status,
                "tier": tier,
                "score": score_for_tier(tier, i),
                "sales_id": sales_id,
                "source": extra_sources[i % len(extra_sources)],
                "story": "filler",
            })

        for idx, data in enumerate(base_customers):
            status = data["status"]
            if status == CustomerStatus.SIGNED.value:
                days_ago = 7
            elif status == CustomerStatus.NEGOTIATING.value:
                days_ago = 3
            elif status == CustomerStatus.FOLLOWING.value:
                days_ago = 14
            else:
                days_ago = 45

            team_id = "team-001" if idx % 2 == 0 else "team-002"
            story = data.get("story", "filler")
            tags = json.dumps({"story": story, "seed": "enhanced"}, separators=(",", ":"))
            customer = Customer(
                id=str(uuid.uuid4()),
                name=data["name"],
                contact_name=data["contact"],
                phone=data["phone"],
                email=data["email"],
                industry=data["industry"],
                scale=data["scale"],
                region=data["region"],
                status=status,
                tier=data["tier"],
                score=data["score"],
                source=data["source"],
                tags=tags,
                owner_id=data["sales_id"],
                team_id=team_id,
                last_contact_at=datetime.utcnow() - timedelta(days=days_ago),
                rfm_recency=max(0, 100 - days_ago * 2),
                rfm_frequency=60 + data["score"] // 5,
                rfm_monetary=data["score"],
            )
            session.add(customer)
            self.customer_ids.append(customer.id)
            self.customer_records.append({
                "id": customer.id,
                "name": data["name"],
                "contact": data["contact"],
                "phone": data["phone"],
                "email": data["email"],
                "sales_id": data["sales_id"],
                "team_id": team_id,
                "story": data.get("story", "filler"),
                "tier": data.get("tier"),
                "score": data.get("score"),
            })

        await session.flush()
        print(f"   ✓ {len(base_customers)} customers created")
        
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
        now = datetime.utcnow()
        for i, customer_id in enumerate(self.customer_ids):
            num_followups = 2 + (i % 5)  # 2-6 follow-ups per customer

            for j in range(num_followups):
                days_ago = (num_followups - j) * 4 + (i % 7)
                next_days = 7 + (j % 5)

                follow_up = FollowUpRecord(
                    id=str(uuid.uuid4()),
                    customer_id=customer_id,
                    follow_up_type=follow_up_types[j % 4],
                    content=contents[j % 5],
                    sales_id=self.sales_users[j % 3]["id"],
                    next_follow_up_at=now + timedelta(days=next_days) if j == num_followups - 1 else None,
                    next_follow_up_type=follow_up_types[(j + 1) % 4] if j == num_followups - 1 else None,
                    created_at=now - timedelta(days=days_ago),
                )
                session.add(follow_up)
                count += 1

        story_followups = {
            "flagship_renewal": ("visit", "年度续约回访，确认系统稳定性与新增需求。"),
            "expansion_quote_sent": ("email", "已发送扩容报价单，等待客户反馈确认。"),
            "negotiation_pending": ("phone", "谈判中，客户关注实施周期与付款条款。"),
            "overdue_collection": ("phone", "账款逾期提醒，确认回款计划与分期方案。"),
            "stagnant_quote": ("wechat", "报价停滞提醒，约定下周复盘需求。"),
            "lost_competitor": ("phone", "复盘丢单原因，收集竞品价格与功能差距。"),
            "strategic_upgrade": ("visit", "战略升级沟通，规划二期功能与数据治理。"),
            "risk_overdue": ("phone", "逾期风险沟通，协调对账与回款节奏。"),
            "pilot_following": ("email", "试点方案沟通，确认PoC范围与验收标准。"),
        }

        for idx, customer in enumerate(self.customer_records):
            story = customer.get("story")
            if story not in story_followups:
                continue
            follow_type, content = story_followups[story]
            follow_up = FollowUpRecord(
                id=str(uuid.uuid4()),
                customer_id=customer["id"],
                follow_up_type=follow_type,
                content=content,
                sales_id=customer["sales_id"],
                next_follow_up_at=now + timedelta(days=3 + idx % 5),
                next_follow_up_type=follow_type,
                created_at=now - timedelta(days=2 + idx % 6),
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
            {
                "name": "咨询服务报价",
                "code": "STD_CONSULT",
                "title_template": "咨询服务报价单",
                "terms": "付款方式：签约后支付30%，中期验收支付40%，交付支付30%。\n交付周期：60个工作日。",
                "tax_rate": 6.0,
            },
            {
                "name": "运维支持报价",
                "code": "STD_SUPPORT",
                "title_template": "运维支持报价单",
                "terms": "付款方式：按季度预付。\n服务期限：1年。\n支持范围：7x24服务台。",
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
            self.template_ids.append(template.id)
            self.template_records.append({"id": template.id, "code": data["code"]})
            
        await session.flush()
        print(f"   ✓ {len(templates)} quote templates created")
        
    async def _seed_quotes(self, session: AsyncSession):
        """Seed quotes with various statuses."""
        print("📄 Seeding quotes...")

        if not self.customer_records or not self.product_records:
            print("   ⚠️  Skipping quotes: missing customers or products")
            return

        now = datetime.utcnow()
        sales_name_map = {u["id"]: u["name"] for u in self.sales_users}
        products_by_code = {p["code"]: p for p in self.product_records if p.get("code")}
        templates_by_code = {t["code"]: t["id"] for t in self.template_records}
        story_customers = {
            c.get("story"): c for c in self.customer_records
            if c.get("story") and c.get("story") != "filler"
        }

        quote_seq = 1

        def build_quote(customer: dict, status: str, title: str, product_lines: list, days_ago: int,
                        template_code: str = "STD_SW", requires_approval: bool = False) -> None:
            nonlocal quote_seq

            created_at = now - timedelta(days=days_ago)
            if status in [QuoteStatus.DRAFT.value, QuoteStatus.PENDING.value, QuoteStatus.APPROVED.value, QuoteStatus.SENT.value]:
                valid_until = now + timedelta(days=30)
            else:
                valid_until = now - timedelta(days=5)

            subtotal = 0.0
            item_rows = []
            has_hardware = False
            for idx, line in enumerate(product_lines):
                product = products_by_code.get(line["code"])
                if not product:
                    continue
                qty = line.get("qty", 1)
                discount = line.get("discount", 0)
                unit_price = float(product["base_price"])
                if product["product_type"] == "hardware":
                    has_hardware = True
                item_subtotal = unit_price * qty
                item_total = item_subtotal * (1 - discount / 100)
                subtotal += item_total
                item_rows.append({
                    "id": str(uuid.uuid4()),
                    "quote_id": None,
                    "product_id": product["id"],
                    "name": product["name"],
                    "item_type": "product" if product["product_type"] != "service" else "service",
                    "quantity": qty,
                    "unit_price": unit_price,
                    "discount_percent": discount,
                    "subtotal": round(item_subtotal, 2),
                    "total": round(item_total, 2),
                    "sort_order": idx,
                    "product_snapshot": {
                        "name": product["name"],
                        "base_price": unit_price,
                        "product_type": product["product_type"],
                    },
                })

            tax_rate = 13.0 if has_hardware else 6.0
            tax_amount = round(subtotal * tax_rate / 100, 2)
            total_amount = round(subtotal + tax_amount, 2)

            story = customer.get("story", "filler")
            quote = Quote(
                id=str(uuid.uuid4()),
                quote_number=f"QT-202502-{quote_seq:04d}",
                customer_id=customer["id"],
                customer_name=customer["name"],
                customer_contact=customer["contact"],
                customer_phone=customer["phone"],
                customer_email=customer["email"],
                sales_id=customer["sales_id"],
                sales_name=sales_name_map.get(customer["sales_id"]),
                template_id=templates_by_code.get(template_code) if templates_by_code else None,
                title=title,
                description=f"[STORY:{story}] 按客户需求组合的解决方案报价",
                status=status,
                subtotal=round(subtotal, 2),
                tax_rate=tax_rate,
                tax_amount=tax_amount,
                total_amount=total_amount,
                valid_until=valid_until,
                requires_approval=requires_approval,
                approved_by="sales-001" if status == QuoteStatus.APPROVED.value else None,
                approved_at=now - timedelta(days=2) if status == QuoteStatus.APPROVED.value else None,
                customer_response_at=now - timedelta(days=1) if status in [QuoteStatus.ACCEPTED.value, QuoteStatus.DECLINED.value] else None,
                created_at=created_at,
            )
            session.add(quote)
            self.quote_ids.append(quote.id)
            self.quote_records.append({
                "id": quote.id,
                "customer_id": customer["id"],
                "status": status,
                "total_amount": total_amount,
                "sales_id": customer["sales_id"],
                "created_at": created_at,
                "story": customer.get("story", "filler"),
                "product_codes": [line["code"] for line in product_lines],
            })

            for item in item_rows:
                item["quote_id"] = quote.id
                session.add(QuoteItem(**item))

            quote_seq += 1

        story_plans = [
            {"story": "flagship_renewal", "status": QuoteStatus.ACCEPTED.value,
             "title": "华为CRM续约与数据治理升级", "days_ago": 120, "requires_approval": True, "template_code": "STD_SW",
             "products": [{"code": "CRM-ENT-001", "qty": 1}, {"code": "SVC-IMP-001", "qty": 1}, {"code": "AI-PRED-001", "qty": 1}]},
            {"story": "expansion_quote_sent", "status": QuoteStatus.SENT.value,
             "title": "腾讯CRM扩容与移动外勤升级", "days_ago": 25, "template_code": "STD_SUB",
             "products": [{"code": "CRM-ENT-001", "qty": 1}, {"code": "MOB-FIELD-001", "qty": 50}, {"code": "CRM-CSM-001", "qty": 1}]},
            {"story": "negotiation_pending", "status": QuoteStatus.PENDING.value,
             "title": "阿里巴巴ERP财务与供应链方案", "days_ago": 20, "requires_approval": True, "template_code": "STD_SW",
             "products": [{"code": "ERP-FIN-001", "qty": 1}, {"code": "ERP-SCM-001", "qty": 1}, {"code": "SVC-IMP-001", "qty": 1}]},
            {"story": "overdue_collection", "status": QuoteStatus.CONVERTED.value,
             "title": "京东CRM企业版项目", "days_ago": 80, "requires_approval": True, "template_code": "STD_SW",
             "products": [{"code": "CRM-ENT-001", "qty": 1}, {"code": "SVC-IMP-001", "qty": 1}]},
            {"story": "stagnant_quote", "status": QuoteStatus.SENT.value,
             "title": "网易CRM标准版+移动外勤试点", "days_ago": 45, "template_code": "STD_SUB",
             "products": [{"code": "CRM-STD-001", "qty": 1}, {"code": "MOB-FIELD-001", "qty": 30}]},
            {"story": "lost_competitor", "status": QuoteStatus.DECLINED.value,
             "title": "快手CRM系统替换方案", "days_ago": 60, "template_code": "STD_SW",
             "products": [{"code": "CRM-STD-001", "qty": 1}, {"code": "CRM-CUS-001", "qty": 1}]},
            {"story": "strategic_upgrade", "status": QuoteStatus.ACCEPTED.value,
             "title": "招商银行数据治理与AI预测升级", "days_ago": 70, "requires_approval": True, "template_code": "STD_SW",
             "products": [{"code": "CRM-ENT-001", "qty": 1}, {"code": "BI-001", "qty": 1}, {"code": "AI-PRED-001", "qty": 1}]},
            {"story": "risk_overdue", "status": QuoteStatus.CONVERTED.value,
             "title": "平安保险CRM续费与支持服务", "days_ago": 90, "requires_approval": True, "template_code": "STD_SUPPORT",
             "products": [{"code": "CRM-ENT-001", "qty": 1}, {"code": "SVC-002", "qty": 1}]},
            {"story": "pilot_following", "status": QuoteStatus.DRAFT.value,
             "title": "比亚迪移动外勤PoC", "days_ago": 12, "template_code": "STD_SUB",
             "products": [{"code": "MOB-FIELD-001", "qty": 50}, {"code": "CRM-STD-001", "qty": 1}]},
        ]

        for plan in story_plans:
            customer = story_customers.get(plan["story"])
            if not customer:
                continue
            build_quote(
                customer=customer,
                status=plan["status"],
                title=plan["title"],
                product_lines=plan["products"],
                days_ago=plan["days_ago"],
                template_code=plan.get("template_code", "STD_SW"),
                requires_approval=plan.get("requires_approval", False),
            )

        # Add filler quotes for remaining customers
        filler_customers = [c for c in self.customer_records if c.get("story") == "filler"]
        filler_statuses = [
            QuoteStatus.DRAFT.value,
            QuoteStatus.PENDING.value,
            QuoteStatus.APPROVED.value,
            QuoteStatus.SENT.value,
            QuoteStatus.EXPIRED.value,
        ]
        for idx, customer in enumerate(filler_customers[:8]):
            product_lines = [
                {"code": "CRM-STD-001", "qty": 1},
                {"code": "CRM-CSM-001", "qty": 1},
            ]
            build_quote(
                customer=customer,
                status=filler_statuses[idx % len(filler_statuses)],
                title=f"{customer['name']} 标准化CRM方案",
                product_lines=product_lines,
                days_ago=10 + idx * 3,
                requires_approval=idx % 4 == 0,
            )

        await session.flush()
        print(f"   ✓ {len(self.quote_ids)} quotes created")
        
    async def _seed_orders_and_payments(self, session: AsyncSession):
        """Seed orders with various payment statuses."""
        print("🛒 Seeding orders and payments...")

        if not self.customer_records or not self.product_records:
            print("   ⚠️  Skipping orders: missing customers or products")
            return

        now = datetime.utcnow()
        sales_name_map = {u["id"]: u["name"] for u in self.sales_users}
        customer_map = {c["id"]: c for c in self.customer_records}
        products_by_code = {p["code"]: p for p in self.product_records if p.get("code")}

        order_plan_by_story = {
            "flagship_renewal": {"status": OrderStatus.COMPLETED.value, "payment_status": PaymentStatus.PAID.value, "paid_ratio": 1.0, "days_ago": 60},
            "strategic_upgrade": {"status": OrderStatus.SHIPPED.value, "payment_status": PaymentStatus.PARTIAL.value, "paid_ratio": 0.4, "days_ago": 25},
            "overdue_collection": {"status": OrderStatus.DELIVERED.value, "payment_status": PaymentStatus.OVERDUE.value, "paid_ratio": 0.2, "days_ago": 35},
            "risk_overdue": {"status": OrderStatus.DELIVERED.value, "payment_status": PaymentStatus.OVERDUE.value, "paid_ratio": 0.3, "days_ago": 40},
        }

        orders_payload = []
        for quote in self.quote_records:
            if quote["status"] not in [QuoteStatus.ACCEPTED.value, QuoteStatus.CONVERTED.value]:
                continue
            customer = customer_map.get(quote["customer_id"])
            if not customer:
                continue
            plan = order_plan_by_story.get(quote.get("story"))
            if not plan:
                plan = {"status": OrderStatus.PROCESSING.value, "payment_status": PaymentStatus.PARTIAL.value, "paid_ratio": 0.5, "days_ago": 20}
            total = float(quote["total_amount"])
            paid = round(total * plan["paid_ratio"], 2)
            orders_payload.append({
                "customer": customer,
                "status": plan["status"],
                "payment_status": plan["payment_status"],
                "total": total,
                "paid": paid,
                "days_ago": plan["days_ago"],
                "quote_id": quote["id"],
                "product_codes": quote.get("product_codes", []),
                "story": quote.get("story", "filler"),
            })

        # Add extra operational orders for filler customers
        filler_customers = [c for c in self.customer_records if c.get("story") == "filler"]
        extra_statuses = [OrderStatus.DRAFT.value, OrderStatus.CONFIRMED.value, OrderStatus.PROCESSING.value]
        extra_payment_statuses = [PaymentStatus.PENDING.value, PaymentStatus.PARTIAL.value]
        for idx, customer in enumerate(filler_customers[:6]):
            total = 25000 + idx * 5000
            status = extra_statuses[idx % len(extra_statuses)]
            pay_status = extra_payment_statuses[idx % len(extra_payment_statuses)]
            paid = 0.0 if pay_status == PaymentStatus.PENDING.value else round(total * 0.3, 2)
            orders_payload.append({
                "customer": customer,
                "status": status,
                "payment_status": pay_status,
                "total": total,
                "paid": paid,
                "days_ago": 10 + idx * 3,
                "quote_id": None,
                "product_codes": ["CRM-STD-001", "SVC-IMP-001"],
                "story": customer.get("story", "filler"),
            })

        for idx, data in enumerate(orders_payload):
            customer = data["customer"]
            total = data["total"]
            paid = data["paid"]
            created_at = now - timedelta(days=data["days_ago"])

            order = Order(
                id=str(uuid.uuid4()),
                order_number=f"ORD-202502-{idx+1:04d}",
                customer_id=customer["id"],
                customer_name=customer["name"],
                customer_contact=customer["contact"],
                customer_phone=customer["phone"],
                customer_email=customer["email"],
                sales_id=customer["sales_id"],
                sales_name=sales_name_map.get(customer["sales_id"]),
                quote_id=data["quote_id"],
                title=f"{customer['name']} 采购订单",
                description=f"[STORY:{data.get('story','filler')}] 订单来源于报价/合同流程",
                status=data["status"],
                subtotal=total,
                total_amount=total,
                paid_amount=paid,
                remaining_amount=round(total - paid, 2),
                payment_status=data["payment_status"],
                expected_delivery_date=created_at + timedelta(days=30),
                created_at=created_at,
            )
            session.add(order)
            self.order_ids.append(order.id)
            self.order_records.append({
                "id": order.id,
                "customer_id": customer["id"],
                "payment_status": data["payment_status"],
                "remaining_amount": round(total - paid, 2),
                "sales_id": customer["sales_id"],
            })

            if data["quote_id"]:
                result = await session.execute(select(Quote).where(Quote.id == data["quote_id"]))
                quote_obj = result.scalar_one_or_none()
                if quote_obj:
                    quote_obj.order_id = order.id
                    quote_obj.converted_at = created_at

            product_codes = data.get("product_codes") or []
            if not product_codes:
                product_codes = ["CRM-ENT-001", "SVC-IMP-001"]

            for item_idx, code in enumerate(product_codes[:3]):
                product = products_by_code.get(code)
                if not product:
                    continue
                qty = 1
                unit_price = float(product["base_price"])
                subtotal = unit_price * qty
                item = OrderItem(
                    id=str(uuid.uuid4()),
                    order_id=order.id,
                    product_id=product["id"],
                    name=product["name"],
                    quantity=qty,
                    unit_price=unit_price,
                    subtotal=subtotal,
                    total=subtotal,
                    sort_order=item_idx,
                )
                session.add(item)

            if paid > 0:
                deposit_amount = round(min(paid, total * 0.5), 2)
                deposit = Payment(
                    id=str(uuid.uuid4()),
                    order_id=order.id,
                    payment_number=f"PAY-202502-{idx*2+1:04d}",
                    amount=deposit_amount,
                    method=PaymentMethod.BANK_TRANSFER.value,
                    status=PaymentStatus.PAID.value,
                    is_deposit=True,
                    scheduled_date=created_at + timedelta(days=10),
                    paid_at=created_at + timedelta(days=12),
                )
                session.add(deposit)

                if paid >= total:
                    final = Payment(
                        id=str(uuid.uuid4()),
                        order_id=order.id,
                        payment_number=f"PAY-202502-{idx*2+2:04d}",
                        amount=round(total - deposit_amount, 2),
                        method=PaymentMethod.BANK_TRANSFER.value,
                        status=PaymentStatus.PAID.value,
                        is_final=True,
                        scheduled_date=created_at + timedelta(days=30),
                        paid_at=created_at + timedelta(days=32),
                    )
                    session.add(final)
            else:
                scheduled = Payment(
                    id=str(uuid.uuid4()),
                    order_id=order.id,
                    payment_number=f"PAY-202502-{idx*2+1:04d}",
                    amount=round(total * 0.5, 2),
                    method=PaymentMethod.BANK_TRANSFER.value,
                    status=PaymentStatus.PENDING.value,
                    is_deposit=True,
                    scheduled_date=created_at + timedelta(days=15),
                )
                session.add(scheduled)

        await session.flush()
        print(f"   ✓ {len(self.order_ids)} orders created")

    async def _seed_opportunities(self, session: AsyncSession):
        """Seed sales opportunities with stage history."""
        print("🎯 Seeding opportunities...")

        if not self.customer_records:
            print("   ⚠️  Skipping opportunities: missing customers")
            return

        now = datetime.utcnow()
        stage_sequences = {
            OpportunityStage.LEAD.value: [OpportunityStage.LEAD.value],
            OpportunityStage.NEEDS.value: [OpportunityStage.LEAD.value, OpportunityStage.NEEDS.value],
            OpportunityStage.PROPOSAL.value: [OpportunityStage.LEAD.value, OpportunityStage.NEEDS.value, OpportunityStage.PROPOSAL.value],
            OpportunityStage.QUOTE.value: [OpportunityStage.LEAD.value, OpportunityStage.NEEDS.value, OpportunityStage.PROPOSAL.value, OpportunityStage.QUOTE.value],
            OpportunityStage.NEGOTIATION.value: [OpportunityStage.LEAD.value, OpportunityStage.NEEDS.value, OpportunityStage.PROPOSAL.value, OpportunityStage.QUOTE.value, OpportunityStage.NEGOTIATION.value],
            OpportunityStage.WON.value: [OpportunityStage.LEAD.value, OpportunityStage.NEEDS.value, OpportunityStage.PROPOSAL.value, OpportunityStage.QUOTE.value, OpportunityStage.NEGOTIATION.value, OpportunityStage.WON.value],
            OpportunityStage.LOST.value: [OpportunityStage.LEAD.value, OpportunityStage.NEEDS.value, OpportunityStage.PROPOSAL.value, OpportunityStage.QUOTE.value, OpportunityStage.LOST.value],
        }
        probability_map = {
            OpportunityStage.LEAD.value: 10,
            OpportunityStage.NEEDS.value: 25,
            OpportunityStage.PROPOSAL.value: 45,
            OpportunityStage.QUOTE.value: 60,
            OpportunityStage.NEGOTIATION.value: 75,
            OpportunityStage.WON.value: 100,
            OpportunityStage.LOST.value: 0,
        }

        quote_total_by_customer = {}
        for quote in self.quote_records:
            quote_total_by_customer[quote["customer_id"]] = quote["total_amount"]

        story_opps = [
            {"story": "flagship_renewal", "stage": OpportunityStage.WON.value, "days_ago": 150},
            {"story": "expansion_quote_sent", "stage": OpportunityStage.QUOTE.value, "days_ago": 30},
            {"story": "negotiation_pending", "stage": OpportunityStage.NEGOTIATION.value, "days_ago": 40},
            {"story": "overdue_collection", "stage": OpportunityStage.NEGOTIATION.value, "days_ago": 90},
            {"story": "stagnant_quote", "stage": OpportunityStage.QUOTE.value, "days_ago": 55},
            {"story": "lost_competitor", "stage": OpportunityStage.LOST.value, "days_ago": 75},
            {"story": "strategic_upgrade", "stage": OpportunityStage.PROPOSAL.value, "days_ago": 35},
            {"story": "risk_overdue", "stage": OpportunityStage.NEGOTIATION.value, "days_ago": 85},
            {"story": "pilot_following", "stage": OpportunityStage.LEAD.value, "days_ago": 14},
        ]

        story_customers = {
            c.get("story"): c for c in self.customer_records
            if c.get("story") and c.get("story") != "filler"
        }

        created = 0
        seq = 1

        def add_history(opp_id: str, stages: list, owner_id: str, start_at: datetime, end_at: datetime) -> None:
            if not stages:
                return
            total_steps = max(1, len(stages) - 1)
            step_days = max(2, int((end_at - start_at).days / total_steps))
            last_stage = None
            for idx, stage in enumerate(stages):
                changed_at = start_at + timedelta(days=step_days * idx)
                if idx == len(stages) - 1:
                    changed_at = end_at
                history = OpportunityStageHistory(
                    id=str(uuid.uuid4()),
                    opportunity_id=opp_id,
                    from_stage=last_stage,
                    to_stage=stage,
                    changed_by=owner_id,
                    changed_at=changed_at,
                    notes="阶段推进" if idx > 0 else "商机创建",
                )
                session.add(history)
                last_stage = stage

        for plan in story_opps:
            customer = story_customers.get(plan["story"])
            if not customer:
                continue
            stage = plan["stage"]
            status = (
                OpportunityStatus.WON.value if stage == OpportunityStage.WON.value
                else OpportunityStatus.LOST.value if stage == OpportunityStage.LOST.value
                else OpportunityStatus.OPEN.value
            )
            created_at = now - timedelta(days=plan["days_ago"])
            stage_entered_at = created_at + timedelta(days=20)

            owner_id = customer["sales_id"]
            owner_name = next((u["name"] for u in self.sales_users if u["id"] == owner_id), "销售")

            expected_amount = float(quote_total_by_customer.get(customer["id"], 80000))
            probability = probability_map.get(stage, 30)
            expected_close_date = created_at + timedelta(days=60)

            if plan["story"] == "pilot_following":
                last_follow_up_at = now - timedelta(days=1)
                next_follow_up_at = now
            elif plan["story"] == "stagnant_quote":
                last_follow_up_at = now - timedelta(days=20)
                next_follow_up_at = now + timedelta(days=5)
                stage_entered_at = now - timedelta(days=25)
            elif plan["story"] in ["overdue_collection", "risk_overdue"]:
                last_follow_up_at = now - timedelta(days=12)
                next_follow_up_at = now + timedelta(days=2)
            else:
                last_follow_up_at = now - timedelta(days=4)
                next_follow_up_at = now + timedelta(days=6)

            story = customer.get("story", "filler")
            opp = Opportunity(
                id=str(uuid.uuid4()),
                opportunity_number=f"OPP-202502-{seq:04d}",
                customer_id=customer["id"],
                customer_name=customer["name"],
                customer_contact=customer["contact"],
                customer_phone=customer["phone"],
                owner_id=owner_id,
                owner_name=owner_name,
                team_id=customer.get("team_id") or "team-001",
                title=f"{customer['name']} 数字化升级商机",
                description=f"[STORY:{story}] 客户希望提升销售与运营效率",
                requirements="需要CRM集成与流程自动化支持",
                source="推荐" if seq % 2 == 0 else "官网",
                stage=stage,
                status=status,
                stage_entered_at=stage_entered_at,
                expected_amount=expected_amount,
                probability=probability,
                expected_close_date=expected_close_date,
                actual_amount=expected_amount if status == OpportunityStatus.WON.value else 0.0,
                last_follow_up_at=last_follow_up_at,
                next_follow_up_at=next_follow_up_at,
                last_activity_at=last_follow_up_at,
                lost_reason="价格" if status == OpportunityStatus.LOST.value else None,
                competitor_name="竞品A" if status == OpportunityStatus.LOST.value else None,
                improvement_suggestion="加强价值呈现" if status == OpportunityStatus.LOST.value else None,
                closed_at=now - timedelta(days=10) if status in [OpportunityStatus.WON.value, OpportunityStatus.LOST.value] else None,
                created_at=created_at,
                updated_at=now,
                created_by=owner_id,
                updated_by=owner_id,
            )
            session.add(opp)
            add_history(opp.id, stage_sequences.get(stage, [stage]), owner_id, created_at, stage_entered_at)
            created += 1
            seq += 1

        filler_customers = [c for c in self.customer_records if c.get("story") == "filler"]
        filler_stages = [OpportunityStage.LEAD.value, OpportunityStage.NEEDS.value, OpportunityStage.PROPOSAL.value]
        for idx, customer in enumerate(filler_customers[:8]):
            stage = filler_stages[idx % len(filler_stages)]
            created_at = now - timedelta(days=12 + idx * 3)
            stage_entered_at = created_at + timedelta(days=6)
            opp = Opportunity(
                id=str(uuid.uuid4()),
                opportunity_number=f"OPP-202502-{seq:04d}",
                customer_id=customer["id"],
                customer_name=customer["name"],
                customer_contact=customer["contact"],
                customer_phone=customer["phone"],
                owner_id=customer["sales_id"],
                owner_name=next((u["name"] for u in self.sales_users if u["id"] == customer["sales_id"]), "销售"),
                team_id=customer.get("team_id") or "team-001",
                title=f"{customer['name']} 试点商机",
                description=f"[STORY:{customer.get('story','filler')}] 需求评估阶段",
                requirements="基础CRM与移动端支持",
                source="展会",
                stage=stage,
                status=OpportunityStatus.OPEN.value,
                stage_entered_at=stage_entered_at,
                expected_amount=60000 + idx * 5000,
                probability=probability_map.get(stage, 30),
                expected_close_date=created_at + timedelta(days=45),
                last_follow_up_at=now - timedelta(days=3),
                next_follow_up_at=now + timedelta(days=4),
                last_activity_at=now - timedelta(days=3),
                created_at=created_at,
                updated_at=now,
                created_by=customer["sales_id"],
                updated_by=customer["sales_id"],
            )
            session.add(opp)
            add_history(opp.id, stage_sequences.get(stage, [stage]), customer["sales_id"], created_at, stage_entered_at)
            created += 1
            seq += 1

        self.opportunity_count = created
        print(f"   ✓ {created} opportunities created")
        
    async def _seed_collection_tasks(self, session: AsyncSession):
        """Seed collection tasks for overdue payments."""
        print("💰 Seeding collection tasks...")
        story_by_customer = {
            c["id"]: c.get("story", "filler") for c in self.customer_records
        }
        
        # Get orders with pending/overdue payments
        result = await session.execute(
            select(Order).where(
                Order.payment_status.in_([PaymentStatus.PENDING.value, PaymentStatus.OVERDUE.value])
            )
        )
        overdue_orders = result.scalars().all()
        
        created_tasks = []
        for idx, order in enumerate(overdue_orders):
            priority = (
                CollectionPriority.HIGH.value
                if order.payment_status == PaymentStatus.OVERDUE.value
                else CollectionPriority.MEDIUM.value
            )
            status = CollectionStatus.PENDING.value if idx % 3 == 0 else CollectionStatus.IN_PROGRESS.value
            story = story_by_customer.get(order.customer_id, "filler")
            task = CollectionTask(
                id=str(uuid.uuid4()),
                order_id=order.id,
                customer_id=order.customer_id,
                assigned_to=order.sales_id or "dev-user-001",
                amount_due=order.remaining_amount,
                amount_collected=0,
                status=status,
                priority=priority,
                due_date=datetime.utcnow() + timedelta(days=30 - (idx % 5) * 3),
                next_follow_up_date=datetime.utcnow() + timedelta(days=5 + idx % 4),
                follow_up_count=idx % 3,
                notes=f"[STORY:{story}] 系统自动生成的催收任务",
                created_at=datetime.utcnow() - timedelta(days=idx * 4),
            )
            session.add(task)
            created_tasks.append(task)

        # Seed a few reminders for dashboard visibility
        for idx, task in enumerate(created_tasks[:5]):
            reminder = CollectionReminder(
                id=str(uuid.uuid4()),
                task_id=task.id,
                user_id=task.assigned_to,
                reminder_type="due_soon" if idx % 2 == 0 else "overdue",
                days_until_due=7 - idx,
                message=f"催收任务提醒：客户{task.customer_id}，金额¥{task.amount_due}",
                created_at=datetime.utcnow() - timedelta(days=idx),
            )
            session.add(reminder)

        print(f"   ✓ {len(created_tasks)} collection tasks created")
        
    async def _seed_health_scores(self, session: AsyncSession):
        """Seed customer health scores."""
        print("❤️  Seeding health scores...")

        def clamp(value: int) -> int:
            return max(0, min(100, value))

        order_map: dict[str, list] = {}
        for order in self.order_records:
            order_map.setdefault(order["customer_id"], []).append(order)

        for idx, customer in enumerate(self.customer_records):
            customer_id = customer["id"]
            story = customer.get("story", "filler")
            base_score = int(customer.get("score") or 70)

            risk_factors = []
            positive_factors = []

            orders = order_map.get(customer_id, [])
            has_overdue = any(o["payment_status"] == PaymentStatus.OVERDUE.value for o in orders)
            has_pending = any(o["payment_status"] == PaymentStatus.PENDING.value for o in orders)

            if story in ["flagship_renewal", "strategic_upgrade"]:
                level = HealthLevel.HEALTHY.value
                base_score = max(base_score, 88)
                positive_factors = ["付款及时", "续约稳定", "增长迅速"]
            elif story in ["overdue_collection", "risk_overdue"] or has_overdue:
                level = HealthLevel.RISK.value
                base_score = min(base_score, 55)
                risk_factors = ["付款逾期", "回款压力"]
            elif story in ["lost_competitor"]:
                level = HealthLevel.HIGH_RISK.value
                base_score = min(base_score, 40)
                risk_factors = ["竞争压力", "长期失联"]
            elif story in ["stagnant_quote"]:
                level = HealthLevel.ATTENTION.value
                base_score = min(max(base_score, 58), 68)
                risk_factors = ["报价停滞", "互动减少"]
            elif has_pending:
                level = HealthLevel.ATTENTION.value
                base_score = min(max(base_score, 60), 72)
                risk_factors = ["回款未完成"]
            else:
                if base_score >= 80:
                    level = HealthLevel.HEALTHY.value
                    positive_factors = ["互动频繁", "需求明确"]
                elif base_score >= 60:
                    level = HealthLevel.ATTENTION.value
                    risk_factors = ["互动减少"]
                else:
                    level = HealthLevel.RISK.value
                    risk_factors = ["成交周期长"]

            score = CustomerHealthScore(
                id=str(uuid.uuid4()),
                customer_id=customer_id,
                overall_score=clamp(base_score),
                payment_score=clamp(base_score + (5 if not has_overdue else -10)),
                interaction_score=clamp(base_score + (8 if story in ["flagship_renewal", "expansion_quote_sent"] else -5)),
                growth_score=clamp(base_score + (5 if story in ["strategic_upgrade", "pilot_following"] else -3)),
                satisfaction_score=clamp(base_score - (5 if has_overdue else 0)),
                health_level=level,
                positive_factors=positive_factors,
                risk_factors=risk_factors,
                calculated_at=datetime.utcnow() - timedelta(days=idx % 7),
            )
            session.add(score)

        print(f"   ✓ {len(self.customer_records)} health scores created")
        
    async def _seed_risk_alerts(self, session: AsyncSession):
        """Seed risk alerts."""
        print("⚠️  Seeding risk alerts...")

        story_customers = {
            c.get("story"): c for c in self.customer_records
            if c.get("story") and c.get("story") != "filler"
        }

        alerts = [
            ("overdue_collection", AlertLevel.HIGH.value, "payment_overdue", "账款逾期预警", 25),
            ("risk_overdue", AlertLevel.MEDIUM.value, "payment_overdue", "回款延期预警", 15),
            ("stagnant_quote", AlertLevel.LOW.value, "no_interaction", "报价停滞提醒", 30),
            ("lost_competitor", AlertLevel.LOW.value, "order_decline", "竞争对手影响提示", 40),
            ("follow_up_campaign", AlertLevel.MEDIUM.value, "no_interaction", "互动频次下降", 18),
        ]

        created = 0
        for story, level, alert_type, title, days_ago in alerts:
            customer = story_customers.get(story)
            if not customer:
                continue

            alert = RiskAlert(
                id=str(uuid.uuid4()),
                customer_id=customer["id"],
                alert_type=alert_type,
                alert_level=level,
                signal_type=alert_type,
                title=f"{customer['name']}{title}",
                description=f"[STORY:{story}] 系统检测到{customer['name']}存在{title}，建议及时跟进处理。",
                suggested_action="联系客户了解具体情况，制定解决方案。",
                status=AlertStatus.ACTIVE.value,
                assigned_to=customer["sales_id"],
                created_at=datetime.utcnow() - timedelta(days=days_ago),
            )
            session.add(alert)
            created += 1

        # Add alerts based on overdue/pending orders
        result = await session.execute(
            select(Order).where(
                Order.payment_status.in_([PaymentStatus.OVERDUE.value, PaymentStatus.PENDING.value])
            )
        )
        risky_orders = result.scalars().all()
        story_by_customer = {c["id"]: c.get("story", "filler") for c in self.customer_records}
        for idx, order in enumerate(risky_orders[:8]):
            level = AlertLevel.HIGH.value if order.payment_status == PaymentStatus.OVERDUE.value else AlertLevel.MEDIUM.value
            title = f"{order.customer_name or '客户'}账款异常"
            story = story_by_customer.get(order.customer_id, "filler")
            alert = RiskAlert(
                id=str(uuid.uuid4()),
                customer_id=order.customer_id,
                alert_type="payment_overdue" if order.payment_status == PaymentStatus.OVERDUE.value else "payment_pending",
                alert_level=level,
                signal_type="overdue_payment" if order.payment_status == PaymentStatus.OVERDUE.value else "payment_pending",
                title=title,
                description=f"[STORY:{story}] 系统检测到账款风险，请尽快跟进。",
                suggested_action="联系客户确认回款计划。",
                status=AlertStatus.ACTIVE.value,
                assigned_to=order.sales_id,
                related_order_id=order.id,
                created_at=datetime.utcnow() - timedelta(days=10 + idx),
            )
            session.add(alert)
            created += 1

        print(f"   ✓ {created} risk alerts created")
        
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
