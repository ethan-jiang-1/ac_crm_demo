#!/usr/bin/env python3
"""
CRM 系统自动诊断脚本
检测常见问题并输出诊断报告
"""

import asyncio
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import func, select
from app.core.database import AsyncSessionLocal
from app.core.config import settings
from app.models.customer.models import Customer, FollowUpRecord
from app.models.product.models import ProductCategory, Product
from app.models.quoting.models import Quote
from app.models.order.models import Order

class SystemDiagnostics:
    def __init__(self):
        self.issues = []
        self.warnings = []
        self.ok = []
        
    def log(self, message: str, status: str = "INFO"):
        icon = {"OK": "✅", "WARN": "⚠️", "ERROR": "❌", "INFO": "ℹ️"}.get(status, "ℹ️")
        print(f"{icon} {message}")
        
        if status == "OK":
            self.ok.append(message)
        elif status == "WARN":
            self.warnings.append(message)
        elif status == "ERROR":
            self.issues.append(message)
            
    async def check_database(self):
        """检查数据库连接和表"""
        self.log("检查数据库连接...", "INFO")
        
        try:
            async with AsyncSessionLocal() as session:
                # 测试连接
                result = await session.execute(select(1))
                self.log("数据库连接正常", "OK")
                
                # 检查关键表
                models = [
                    ('customers', Customer),
                    ('products', Product),
                    ('orders', Order),
                    ('quotes', Quote),
                    ('product_categories', ProductCategory),
                    ('follow_up_records', FollowUpRecord),
                ]

                for table_name, model_cls in models:
                    try:
                        result = await session.execute(
                            select(func.count()).select_from(model_cls)
                        )
                        count = result.scalar()
                        self.log(f"表 {table_name}: {count} 条记录", "OK")
                    except Exception as e:
                        self.log(f"表 {table_name} 不存在或无法访问: {e}", "ERROR")
                        
        except Exception as e:
            self.log(f"数据库连接失败: {e}", "ERROR")
            
    async def check_customer_data(self):
        """检查客户数据"""
        self.log("\n检查客户数据...", "INFO")
        
        try:
            async with AsyncSessionLocal() as session:
                # 检查客户状态分布
                result = await session.execute(
                    select(Customer.status, func.count(Customer.id))
                    .group_by(Customer.status)
                )
                rows = result.fetchall()
                
                if not rows:
                    self.log("客户表为空！请运行种子脚本", "ERROR")
                    return
                    
                self.log(f"找到 {sum(r[1] for r in rows)} 家客户", "OK")
                
                # 检查状态值
                valid_status = ['lead', 'following', 'quoted', 'negotiating', 'signed', 'lost']
                for status, count in rows:
                    if status in valid_status:
                        self.log(f"  状态 '{status}': {count} 家", "OK")
                    else:
                        self.log(f"  未知状态 '{status}': {count} 家", "WARN")
                        
                # 检查前端映射问题
                frontend_status = ['potential', 'following', 'quoted', 'negotiating', 'signed', 'lost']
                db_status = [r[0] for r in rows]
                
                if 'lead' in db_status and 'potential' not in db_status:
                    self.log("状态映射警告: 后端用 'lead'，前端期望 'potential'", "WARN")
                    
        except Exception as e:
            self.log(f"检查客户数据失败: {e}", "ERROR")
            
    async def check_api_endpoints(self):
        """检查 API 端点（需要服务运行）"""
        self.log("\n检查 API 端点...", "INFO")
        
        import aiohttp
        
        base_url = "http://localhost:8000"
        endpoints = [
            ("/health", "健康检查"),
            ("/api/v1/customers", "客户列表（需要认证）"),
        ]
        
        async with aiohttp.ClientSession() as session:
            for endpoint, desc in endpoints:
                try:
                    async with session.get(f"{base_url}{endpoint}", timeout=5) as resp:
                        if resp.status == 200:
                            self.log(f"{desc}: OK (200)", "OK")
                        elif resp.status == 401:
                            self.log(f"{desc}: 需要认证 (401)", "WARN")
                        else:
                            self.log(f"{desc}: 状态 {resp.status}", "WARN")
                except Exception as e:
                    self.log(f"{desc}: 无法连接 - {e}", "ERROR")
                    
    def print_summary(self):
        """打印诊断摘要"""
        print("\n" + "="*60)
        print("诊断摘要")
        print("="*60)
        print(f"✅ 正常: {len(self.ok)} 项")
        print(f"⚠️  警告: {len(self.warnings)} 项")
        print(f"❌ 错误: {len(self.issues)} 项")
        
        if self.issues:
            print("\n需要修复的问题:")
            for i, issue in enumerate(self.issues, 1):
                print(f"  {i}. {issue}")
                
        if self.warnings:
            print("\n建议优化:")
            for i, warning in enumerate(self.warnings, 1):
                print(f"  {i}. {warning}")
                
        print("\n" + "="*60)
        
async def main():
    diag = SystemDiagnostics()
    
    print("="*60)
    print("CRM 系统诊断")
    print("="*60)
    
    await diag.check_database()
    await diag.check_customer_data()
    await diag.check_api_endpoints()
    
    diag.print_summary()
    
    return len(diag.issues) == 0

if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
