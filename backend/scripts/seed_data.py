#!/usr/bin/env python3
"""
Database seed script for development environment.

Usage:
    cd backend && python scripts/seed_data.py

This script creates sample data for testing:
    - Product categories (tree structure)
    - Products (various types and pricing models)
    - Customers (different tiers and statuses)
    - Follow-up records
"""

import asyncio
import os
import sys
import uuid
import json
from datetime import datetime, timedelta
from decimal import Decimal

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

from app.core.config import settings
from app.models.customer.models import Customer, FollowUpRecord, CustomerStatus, CustomerTier
from app.models.product.models import ProductCategory, Product, ProductVersion, ProductStatus, PricingModel
from app.models.quoting.models import Quote, QuoteItem, QuoteTemplate, QuoteStatus, QuoteItemType


# Database URL for async
DATABASE_URL = settings.DATABASE_URL.replace('postgresql://', 'postgresql+asyncpg://')


class DataSeeder:
    """Database seeder for development data."""
    
    def __init__(self):
        self.engine = create_async_engine(DATABASE_URL, echo=False)
        self.async_session = sessionmaker(self.engine, class_=AsyncSession, expire_on_commit=False)
        
        # Store created IDs for relationships
        self.category_ids = {}
        self.product_ids = []
        self.customer_ids = []
        
    async def seed(self):
        """Run all seeders."""
        print("🌱 Starting database seeding...")
        
        async with self.async_session() as session:
            async with session.begin():
                await self._seed_categories(session)
                await self._seed_products(session)
                await self._seed_customers(session)
                await self._seed_follow_ups(session)
                await self._seed_quote_templates(session)
                
        print("✅ Database seeding completed!")
        print(f"   - Categories: {len(self.category_ids)}")
        print(f"   - Products: {len(self.product_ids)}")
        print(f"   - Customers: {len(self.customer_ids)}")
        
    async def _clear_existing_data(self, session: AsyncSession):
        """Clear existing data."""
        print("   Clearing existing data...")
        
        async with session.begin():
            # Delete in order (respect foreign keys)
            await session.execute(FollowUpRecord.__table__.delete())
            await session.execute(ProductVersion.__table__.delete())
            await session.execute(Product.__table__.delete())
            await session.execute(ProductCategory.__table__.delete())
            await session.execute(Customer.__table__.delete())
        
    async def _seed_categories(self, session: AsyncSession):
        """Seed product categories with tree structure."""
        print("   Seeding product categories...")
        
        categories_data = [
            # Level 0 - Root categories
            {"id": str(uuid.uuid4()), "name": "软件产品", "code": "SOFTWARE", "path": "/", "level": 0, "sort_order": 1},
            {"id": str(uuid.uuid4()), "name": "硬件产品", "code": "HARDWARE", "path": "/", "level": 0, "sort_order": 2},
            {"id": str(uuid.uuid4()), "name": "服务产品", "code": "SERVICE", "path": "/", "level": 0, "sort_order": 3},
            
            # Level 1 - Software subcategories
            {"id": str(uuid.uuid4()), "name": "CRM系统", "code": "CRM", "path": None, "level": 1, "parent_code": "SOFTWARE"},
            {"id": str(uuid.uuid4()), "name": "ERP系统", "code": "ERP", "path": None, "level": 1, "parent_code": "SOFTWARE"},
            {"id": str(uuid.uuid4()), "name": "数据分析", "code": "ANALYTICS", "path": None, "level": 1, "parent_code": "SOFTWARE"},
            
            # Level 1 - Hardware subcategories
            {"id": str(uuid.uuid4()), "name": "服务器", "code": "SERVER", "path": None, "level": 1, "parent_code": "HARDWARE"},
            {"id": str(uuid.uuid4()), "name": "网络设备", "code": "NETWORK", "path": None, "level": 1, "parent_code": "HARDWARE"},
            
            # Level 1 - Service subcategories
            {"id": str(uuid.uuid4()), "name": "咨询服务", "code": "CONSULTING", "path": None, "level": 1, "parent_code": "SERVICE"},
            {"id": str(uuid.uuid4()), "name": "技术支持", "code": "SUPPORT", "path": None, "level": 1, "parent_code": "SERVICE"},
            {"id": str(uuid.uuid4()), "name": "培训服务", "code": "TRAINING", "path": None, "level": 1, "parent_code": "SERVICE"},
            
            # Level 2 - CRM subcategories
            {"id": str(uuid.uuid4()), "name": "标准版", "code": "CRM_STD", "path": None, "level": 2, "parent_code": "CRM"},
            {"id": str(uuid.uuid4()), "name": "企业版", "code": "CRM_ENT", "path": None, "level": 2, "parent_code": "CRM"},
            {"id": str(uuid.uuid4()), "name": "定制开发", "code": "CRM_CUSTOM", "path": None, "level": 2, "parent_code": "CRM"},
        ]
        
        # First pass: create root categories
        for data in categories_data:
            if data["level"] == 0:
                category = ProductCategory(
                    id=data["id"],
                    name=data["name"],
                    code=data["code"],
                    path=data["path"],
                    level=data["level"],
                    sort_order=data["sort_order"],
                    is_active=True,
                )
                session.add(category)
                self.category_ids[data["code"]] = data["id"]
        
        await session.flush()
        
        # Second pass: create subcategories with correct paths
        for data in categories_data:
            if data["level"] > 0:
                parent_id = self.category_ids.get(data["parent_code"])
                if parent_id:
                    # Get parent path
                    parent = await session.get(ProductCategory, parent_id)
                    path = parent.get_full_path() if parent else "/"
                    
                    category = ProductCategory(
                        id=data["id"],
                        name=data["name"],
                        code=data["code"],
                        path=path,
                        level=data["level"],
                        parent_id=parent_id,
                        sort_order=data.get("sort_order", 0),
                        is_active=True,
                    )
                    session.add(category)
                    self.category_ids[data["code"]] = data["id"]
        
        await session.flush()
        
    async def _seed_products(self, session: AsyncSession):
        """Seed products."""
        print("   Seeding products...")
        
        products_data = [
            # CRM Products
            {
                "name": "智能CRM标准版",
                "code": "CRM-STD-001",
                "category_code": "CRM_STD",
                "product_type": "software",
                "pricing_model": PricingModel.SUBSCRIPTION.value,
                "base_price": 2999.00,
                "description": "适合中小企业的客户关系管理系统，包含客户管理、跟进记录、销售漏斗等核心功能。",
                "status": ProductStatus.ACTIVE.value,
                "is_featured": True,
            },
            {
                "name": "智能CRM企业版",
                "code": "CRM-ENT-001",
                "category_code": "CRM_ENT",
                "product_type": "software",
                "pricing_model": PricingModel.SUBSCRIPTION.value,
                "base_price": 9999.00,
                "description": "大型企业级CRM解决方案，支持多团队、复杂权限、API集成等高级功能。",
                "status": ProductStatus.ACTIVE.value,
                "is_featured": True,
            },
            {
                "name": "CRM定制开发服务",
                "code": "CRM-CUS-001",
                "category_code": "CRM_CUSTOM",
                "product_type": "service",
                "pricing_model": PricingModel.ONE_TIME.value,
                "base_price": 50000.00,
                "description": "根据企业需求进行CRM系统定制开发，包含需求分析、系统设计、开发实施、培训上线全流程。",
                "status": ProductStatus.ACTIVE.value,
            },
            
            # ERP Products
            {
                "name": "云ERP财务模块",
                "code": "ERP-FIN-001",
                "category_code": "ERP",
                "product_type": "software",
                "pricing_model": PricingModel.SUBSCRIPTION.value,
                "base_price": 1999.00,
                "description": "财务管理模块，支持总账、应收应付、财务报表等功能。",
                "status": ProductStatus.ACTIVE.value,
            },
            {
                "name": "云ERP供应链模块",
                "code": "ERP-SCM-001",
                "category_code": "ERP",
                "product_type": "software",
                "pricing_model": PricingModel.SUBSCRIPTION.value,
                "base_price": 3999.00,
                "description": "供应链管理模块，支持采购、库存、销售、物流等全流程管理。",
                "status": ProductStatus.ACTIVE.value,
            },
            
            # Analytics Products
            {
                "name": "商业智能分析平台",
                "code": "BI-001",
                "category_code": "ANALYTICS",
                "product_type": "software",
                "pricing_model": PricingModel.USAGE_BASED.value,
                "base_price": 0.50,
                "description": "基于使用量的数据分析平台，支持多数据源接入、可视化报表、AI预测分析。",
                "status": ProductStatus.ACTIVE.value,
                "is_featured": True,
            },
            
            # Hardware Products
            {
                "name": "企业级应用服务器",
                "code": "SRV-001",
                "category_code": "SERVER",
                "product_type": "hardware",
                "pricing_model": PricingModel.ONE_TIME.value,
                "base_price": 25000.00,
                "description": "高性能企业级服务器，64核128G内存，适合大型应用部署。",
                "status": ProductStatus.ACTIVE.value,
            },
            {
                "name": "数据存储服务器",
                "code": "SRV-002",
                "category_code": "SERVER",
                "product_type": "hardware",
                "pricing_model": PricingModel.ONE_TIME.value,
                "base_price": 35000.00,
                "description": "大容量存储服务器，支持RAID10，10TB可用存储空间。",
                "status": ProductStatus.INACTIVE.value,  # 缺货
            },
            
            # Network Products
            {
                "name": "企业级防火墙",
                "code": "NET-FW-001",
                "category_code": "NETWORK",
                "product_type": "hardware",
                "pricing_model": PricingModel.ONE_TIME.value,
                "base_price": 15000.00,
                "description": "下一代防火墙，支持深度包检测、入侵防御、VPN等功能。",
                "status": ProductStatus.ACTIVE.value,
            },
            
            # Service Products
            {
                "name": "数字化转型咨询",
                "code": "SVC-CON-001",
                "category_code": "CONSULTING",
                "product_type": "service",
                "pricing_model": PricingModel.ONE_TIME.value,
                "base_price": 80000.00,
                "description": "为企业提供数字化转型战略规划、流程优化、系统选型等咨询服务。",
                "status": ProductStatus.ACTIVE.value,
            },
            {
                "name": "7x24技术支持服务",
                "code": "SVC-SUP-001",
                "category_code": "SUPPORT",
                "product_type": "service",
                "pricing_model": PricingModel.SUBSCRIPTION.value,
                "base_price": 5000.00,
                "description": "全年无休技术支持服务，15分钟响应，4小时现场到达。",
                "status": ProductStatus.ACTIVE.value,
            },
            {
                "name": "CRM系统培训",
                "code": "SVC-TRN-001",
                "category_code": "TRAINING",
                "product_type": "service",
                "pricing_model": PricingModel.ONE_TIME.value,
                "base_price": 5000.00,
                "description": "为期3天的CRM系统使用培训，包含系统操作、最佳实践、常见问题处理。",
                "status": ProductStatus.ACTIVE.value,
            },
        ]
        
        for data in products_data:
            category_id = self.category_ids.get(data.pop("category_code"))
            
            product = Product(
                id=str(uuid.uuid4()),
                category_id=category_id,
                version="1.0.0",
                currency="CNY",
                display_order=0,
                **data
            )
            session.add(product)
            self.product_ids.append(product.id)
            
        await session.flush()
        
    async def _seed_customers(self, session: AsyncSession):
        """Seed customers."""
        print("   Seeding customers...")
        
        customers_data = [
            # S-tier customers (Strategic)
            {
                "name": "华为技术有限公司",
                "contact_name": "张经理",
                "phone": "13800138001",
                "email": "zhang@huawei.com",
                "industry": "科技/通信",
                "scale": "10000+",
                "annual_revenue": "100亿+",
                "region": "深圳",
                "address": "深圳市龙岗区华为总部",
                "status": CustomerStatus.SIGNED.value,
                "source": "官网",
                "score": 95.0,
                "tier": CustomerTier.S.value,
                "rfm_recency": 95.0,
                "rfm_frequency": 90.0,
                "rfm_monetary": 100.0,
            },
            {
                "name": "腾讯科技（深圳）有限公司",
                "contact_name": "李总监",
                "phone": "13800138002",
                "email": "li@tencent.com",
                "industry": "互联网",
                "scale": "10000+",
                "annual_revenue": "500亿+",
                "region": "深圳",
                "address": "深圳市南山区腾讯大厦",
                "status": CustomerStatus.NEGOTIATING.value,
                "source": "展会",
                "score": 92.0,
                "tier": CustomerTier.S.value,
                "rfm_recency": 90.0,
                "rfm_frequency": 85.0,
                "rfm_monetary": 100.0,
            },
            
            # A-tier customers (Key accounts)
            {
                "name": "字节跳动有限公司",
                "contact_name": "王经理",
                "phone": "13800138003",
                "email": "wang@bytedance.com",
                "industry": "互联网",
                "scale": "5000-10000",
                "annual_revenue": "100亿+",
                "region": "北京",
                "address": "北京市海淀区中关村",
                "status": CustomerStatus.FOLLOWING.value,
                "source": "推荐",
                "score": 85.0,
                "tier": CustomerTier.A.value,
                "rfm_recency": 85.0,
                "rfm_frequency": 80.0,
                "rfm_monetary": 90.0,
            },
            {
                "name": "阿里巴巴（中国）有限公司",
                "contact_name": "赵经理",
                "phone": "13800138004",
                "email": "zhao@alibaba.com",
                "industry": "电商/科技",
                "scale": "10000+",
                "annual_revenue": "500亿+",
                "region": "杭州",
                "address": "杭州市余杭区阿里总部",
                "status": CustomerStatus.QUOTED.value,
                "source": "市场活动",
                "score": 88.0,
                "tier": CustomerTier.A.value,
                "rfm_recency": 88.0,
                "rfm_frequency": 75.0,
                "rfm_monetary": 100.0,
            },
            {
                "name": "京东集团",
                "contact_name": "刘总监",
                "phone": "13800138005",
                "email": "liu@jd.com",
                "industry": "电商/物流",
                "scale": "10000+",
                "annual_revenue": "1000亿+",
                "region": "北京",
                "address": "北京市大兴区京东总部",
                "status": CustomerStatus.NEGOTIATING.value,
                "source": "官网",
                "score": 86.0,
                "tier": CustomerTier.A.value,
            },
            
            # B-tier customers (Regular)
            {
                "name": "美团点评",
                "contact_name": "陈经理",
                "phone": "13800138006",
                "email": "chen@meituan.com",
                "industry": "互联网/本地生活",
                "scale": "5000-10000",
                "annual_revenue": "100亿+",
                "region": "北京",
                "address": "北京市朝阳区美团总部",
                "status": CustomerStatus.FOLLOWING.value,
                "source": " cold call",
                "score": 72.0,
                "tier": CustomerTier.B.value,
            },
            {
                "name": "滴滴出行科技有限公司",
                "contact_name": "孙经理",
                "phone": "13800138007",
                "email": "sun@didiglobal.com",
                "industry": "互联网/出行",
                "scale": "5000-10000",
                "annual_revenue": "50亿+",
                "region": "北京",
                "address": "北京市海淀区滴滴大厦",
                "status": CustomerStatus.POTENTIAL.value,
                "source": "展会",
                "score": 68.0,
                "tier": CustomerTier.B.value,
            },
            {
                "name": "小米科技有限公司",
                "contact_name": "周经理",
                "phone": "13800138008",
                "email": "zhou@xiaomi.com",
                "industry": "科技/消费电子",
                "scale": "10000+",
                "annual_revenue": "200亿+",
                "region": "北京",
                "address": "北京市海淀区小米科技园",
                "status": CustomerStatus.FOLLOWING.value,
                "source": "推荐",
                "score": 75.0,
                "tier": CustomerTier.B.value,
            },
            {
                "name": "网易（杭州）网络有限公司",
                "contact_name": "吴经理",
                "phone": "13800138009",
                "email": "wu@corp.netease.com",
                "industry": "互联网/游戏",
                "scale": "5000-10000",
                "annual_revenue": "80亿+",
                "region": "杭州",
                "address": "杭州市滨江区网易大厦",
                "status": CustomerStatus.QUOTED.value,
                "source": "官网",
                "score": 70.0,
                "tier": CustomerTier.B.value,
            },
            
            # C-tier customers (Small)
            {
                "name": "知乎",
                "contact_name": "郑经理",
                "phone": "13800138010",
                "email": "zheng@zhihu.com",
                "industry": "互联网/内容",
                "scale": "500-1000",
                "annual_revenue": "10亿+",
                "region": "北京",
                "address": "北京市海淀区知乎大厦",
                "status": CustomerStatus.POTENTIAL.value,
                "source": "市场活动",
                "score": 55.0,
                "tier": CustomerTier.C.value,
            },
            {
                "name": "B站（哔哩哔哩）",
                "contact_name": "钱经理",
                "phone": "13800138011",
                "email": "qian@bilibili.com",
                "industry": "互联网/视频",
                "scale": "1000-5000",
                "annual_revenue": "20亿+",
                "region": "上海",
                "address": "上海市杨浦区B站总部",
                "status": CustomerStatus.POTENTIAL.value,
                "source": "推荐",
                "score": 58.0,
                "tier": CustomerTier.C.value,
            },
            {
                "name": "快手科技",
                "contact_name": "冯经理",
                "phone": "13800138012",
                "email": "feng@kuaishou.com",
                "industry": "互联网/短视频",
                "scale": "1000-5000",
                "annual_revenue": "30亿+",
                "region": "北京",
                "address": "北京市海淀区快手总部",
                "status": CustomerStatus.LOST.value,
                "source": " cold call",
                "score": 45.0,
                "tier": CustomerTier.C.value,
            },
            {
                "name": "携程旅行网",
                "contact_name": "许经理",
                "phone": "13800138013",
                "email": "xu@ctrip.com",
                "industry": "互联网/旅游",
                "scale": "1000-5000",
                "annual_revenue": "40亿+",
                "region": "上海",
                "address": "上海市长宁区携程总部",
                "status": CustomerStatus.POTENTIAL.value,
                "source": "展会",
                "score": 52.0,
                "tier": CustomerTier.C.value,
            },
            {
                "name": "拼多多",
                "contact_name": "何经理",
                "phone": "13800138014",
                "email": "he@pinduoduo.com",
                "industry": "电商",
                "scale": "5000-10000",
                "annual_revenue": "100亿+",
                "region": "上海",
                "address": "上海市长宁区拼多多总部",
                "status": CustomerStatus.FOLLOWING.value,
                "source": "官网",
                "score": 65.0,
                "tier": CustomerTier.C.value,
            },
        ]
        
        for data in customers_data:
            # Set owner_id for some customers
            if data["score"] >= 80:
                data["owner_id"] = "sales-001"  # S/A tier assigned to senior sales
            elif data["score"] >= 60:
                data["owner_id"] = "sales-002"  # B tier
            else:
                data["owner_id"] = "sales-003"  # C tier
                
            customer = Customer(
                id=str(uuid.uuid4()),
                last_contact_at=datetime.utcnow() - timedelta(days=int(100 - data.get("rfm_recency", 50))),
                **data
            )
            session.add(customer)
            self.customer_ids.append(customer.id)
            
        await session.flush()
        
    async def _seed_follow_ups(self, session: AsyncSession):
        """Seed follow-up records."""
        print("   Seeding follow-up records...")
        
        follow_up_types = ["phone", "visit", "email", "wechat"]
        
        # Add follow-ups for customers
        for i, customer_id in enumerate(self.customer_ids[:10]):  # Only for first 10 customers
            num_follow_ups = 3 + (i % 5)  # 3-7 follow-ups per customer
            
            for j in range(num_follow_ups):
                days_ago = (num_follow_ups - j) * 7  # Spread over time
                
                follow_up = FollowUpRecord(
                    id=str(uuid.uuid4()),
                    customer_id=customer_id,
                    follow_up_type=follow_up_types[j % 4],
                    content=f"第{j+1}次跟进：{'电话沟通产品需求，客户表现出浓厚兴趣。' if j % 4 == 0 else '邮件发送产品方案，等待客户反馈。' if j % 4 == 1 else '现场拜访，演示系统功能。' if j % 4 == 2 else '微信跟进，解答客户疑问。'}",
                    sales_id=f"sales-00{1 + (i % 3)}",
                    created_at=datetime.utcnow() - timedelta(days=days_ago),
                )
                session.add(follow_up)
                
        await session.flush()
        
    async def _seed_quote_templates(self, session: AsyncSession):
        """Seed quote templates."""
        print("   Seeding quote templates...")
        
        templates_data = [
            {
                "name": "标准软件报价",
                "code": "STD_SOFTWARE",
                "description": "标准软件产品报价模板",
                "title_template": "软件产品报价单",
                "terms_template": "付款方式：合同签订后支付50%，验收后支付50%。\n交付周期：30个工作日。",
                "default_valid_days": 30,
                "default_tax_rate": 6.0,
                "category": "软件",
                "items_template": [
                    {"name": "软件许可费", "quantity": 1, "unit_price": 10000},
                    {"name": "实施服务费", "quantity": 1, "unit_price": 5000},
                ],
            },
            {
                "name": "硬件设备报价",
                "code": "STD_HARDWARE",
                "description": "硬件设备报价模板",
                "title_template": "硬件设备报价单",
                "terms_template": "付款方式：款到发货。\n保修期：3年质保。",
                "default_valid_days": 15,
                "default_tax_rate": 13.0,
                "category": "硬件",
            },
            {
                "name": "服务咨询报价",
                "code": "STD_SERVICE",
                "description": "咨询服务报价模板",
                "title_template": "服务报价单",
                "terms_template": "付款方式：项目启动支付50%，中期支付30%，验收支付20%。",
                "default_valid_days": 30,
                "default_tax_rate": 6.0,
                "category": "服务",
            },
        ]
        
        for data in templates_data:
            template = QuoteTemplate(
                id=str(uuid.uuid4()),
                is_active=True,
                **data
            )
            session.add(template)
            
        await session.flush()
        
    async def close(self):
        """Close database connection."""
        await self.engine.dispose()


async def main():
    """Main entry point."""
    seeder = DataSeeder()
    try:
        await seeder.seed()
    finally:
        await seeder.close()


if __name__ == "__main__":
    asyncio.run(main())
