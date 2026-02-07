"""Report generation and export.

GOAL/TRACE: GOAL-ANALYTICS-001 | VS-ANALYTICS-001
"""
import csv
import json
import io
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.services.analytics.sales_funnel import SalesFunnelAnalytics
from app.services.analytics.customer_analytics import CustomerAnalytics
from app.services.analytics.product_analytics import ProductAnalytics


class ReportService:
    """Report generation service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.sales_analytics = SalesFunnelAnalytics(db)
        self.customer_analytics = CustomerAnalytics(db)
        self.product_analytics = ProductAnalytics(db)
    
    async def generate_sales_report(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        format: str = "json"
    ) -> Dict[str, Any]:
        """Generate comprehensive sales report."""
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)
        
        # Gather data
        funnel_data = await self.sales_analytics.get_funnel_overview(start_date, end_date)
        pipeline_data = await self.sales_analytics.get_sales_pipeline()
        performance_data = await self.sales_analytics.get_sales_performance(start_date, end_date)
        
        report = {
            "report_type": "sales",
            "generated_at": datetime.utcnow().isoformat(),
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "summary": funnel_data["summary"],
            "funnel": funnel_data["funnel"],
            "pipeline": pipeline_data,
            "performance": performance_data,
        }
        
        if format == "csv":
            return await self._convert_to_csv(report, "sales")
        
        return report
    
    async def generate_customer_report(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        format: str = "json"
    ) -> Dict[str, Any]:
        """Generate customer analysis report."""
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=90)
        
        distribution = await self.customer_analytics.get_customer_distribution()
        acquisition = await self.customer_analytics.get_customer_acquisition(start_date, end_date)
        value_analysis = await self.customer_analytics.get_customer_value_analysis(start_date, end_date)
        
        report = {
            "report_type": "customer",
            "generated_at": datetime.utcnow().isoformat(),
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "distribution": distribution,
            "acquisition": acquisition,
            "value_analysis": value_analysis,
        }
        
        if format == "csv":
            return await self._convert_to_csv(report, "customer")
        
        return report
    
    async def generate_product_report(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        format: str = "json"
    ) -> Dict[str, Any]:
        """Generate product performance report."""
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)
        
        performance = await self.product_analytics.get_product_performance(start_date, end_date)
        inventory = await self.product_analytics.get_inventory_status()
        
        report = {
            "report_type": "product",
            "generated_at": datetime.utcnow().isoformat(),
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "performance": performance,
            "inventory": inventory,
        }
        
        if format == "csv":
            return await self._convert_to_csv(report, "product")
        
        return report
    
    async def export_data(
        self,
        data_type: str,  # customers, orders, quotes, products
        format: str = "csv",
        filters: Optional[Dict] = None
    ) -> io.StringIO:
        """Export raw data to CSV/JSON."""
        output = io.StringIO()
        
        if data_type == "customers":
            from app.models.customer.models import Customer
            query = select(Customer)
            if filters and "status" in filters:
                query = query.where(Customer.status == filters["status"])
            
            result = await self.db.execute(query)
            customers = result.scalars().all()
            
            if format == "csv":
                writer = csv.writer(output)
                writer.writerow(["ID", "Name", "Contact", "Phone", "Email", "Industry", "Status", "Tier", "Score"])
                for c in customers:
                    writer.writerow([
                        c.id, c.name, c.contact_name, c.phone, c.email,
                        c.industry, c.status, c.tier, c.score
                    ])
            else:
                json.dump([c.to_dict() for c in customers], output, ensure_ascii=False)
        
        elif data_type == "orders":
            from app.models.order.models import Order
            query = select(Order)
            if filters and "status" in filters:
                query = query.where(Order.status == filters["status"])
            
            result = await self.db.execute(query)
            orders = result.scalars().all()
            
            if format == "csv":
                writer = csv.writer(output)
                writer.writerow(["Order Number", "Customer", "Status", "Total", "Created At"])
                for o in orders:
                    writer.writerow([
                        o.order_number, o.customer_name, o.status,
                        o.total_amount, o.created_at.isoformat() if o.created_at else ""
                    ])
            else:
                json.dump([o.to_dict() for o in orders], output, ensure_ascii=False)
        
        elif data_type == "quotes":
            from app.models.quoting.models import Quote
            query = select(Quote)
            if filters and "status" in filters:
                query = query.where(Quote.status == filters["status"])
            
            result = await self.db.execute(query)
            quotes = result.scalars().all()
            
            if format == "csv":
                writer = csv.writer(output)
                writer.writerow(["Quote Number", "Customer", "Status", "Total", "Created At"])
                for q in quotes:
                    writer.writerow([
                        q.quote_number, q.customer_name, q.status,
                        q.total_amount, q.created_at.isoformat() if q.created_at else ""
                    ])
            else:
                json.dump([q.to_dict() for q in quotes], output, ensure_ascii=False)
        
        elif data_type == "products":
            from app.models.product.models import Product
            query = select(Product)
            
            result = await self.db.execute(query)
            products = result.scalars().all()
            
            if format == "csv":
                writer = csv.writer(output)
                writer.writerow(["Code", "Name", "Type", "Status", "Base Price"])
                for p in products:
                    writer.writerow([
                        p.code, p.name, p.product_type, p.status, p.base_price
                    ])
            else:
                json.dump([p.to_dict() for p in products], output, ensure_ascii=False)
        
        output.seek(0)
        return output
    
    async def _convert_to_csv(self, report: Dict, report_type: str) -> io.StringIO:
        """Convert report to CSV format."""
        output = io.StringIO()
        writer = csv.writer(output)
        
        if report_type == "sales":
            # Write summary
            writer.writerow(["Sales Report"])
            writer.writerow(["Period", f"{report['period']['start_date']} to {report['period']['end_date']}"])
            writer.writerow([])
            
            # Write funnel
            writer.writerow(["Sales Funnel"])
            writer.writerow(["Stage", "Count", "Conversion Rate"])
            for stage in report["funnel"]:
                writer.writerow([stage["name"], stage["count"], f"{stage['conversion_rate']:.2f}%"])
            writer.writerow([])
            
            # Write summary metrics
            summary = report["summary"]
            writer.writerow(["Summary Metrics"])
            writer.writerow(["Total Leads", summary["total_leads"]])
            writer.writerow(["Total Orders", summary["total_orders"]])
            writer.writerow(["Completed Orders", summary["completed_orders"]])
            writer.writerow(["Conversion Rate", f"{summary['overall_conversion_rate']:.2f}%"])
            writer.writerow(["Total Revenue", summary["total_revenue"]])
            writer.writerow(["Average Deal Size", summary["average_deal_size"]])
        
        elif report_type == "customer":
            writer.writerow(["Customer Report"])
            writer.writerow(["Period", f"{report['period']['start_date']} to {report['period']['end_date']}"])
            writer.writerow([])
            
            # Write top customers
            writer.writerow(["Top Customers"])
            writer.writerow(["Name", "Tier", "Order Count", "Total Value", "Avg Order Value"])
            for c in report["value_analysis"]["top_customers"][:10]:
                writer.writerow([
                    c["name"], c["tier"], c["order_count"],
                    c["total_value"], c["average_order_value"]
                ])
        
        elif report_type == "product":
            writer.writerow(["Product Report"])
            writer.writerow(["Period", f"{report['period']['start_date']} to {report['period']['end_date']}"])
            writer.writerow([])
            
            # Write top products
            writer.writerow(["Top Products"])
            writer.writerow(["Name", "Code", "Quantity Sold", "Revenue", "Order Count"])
            for p in report["performance"]["top_products"][:10]:
                writer.writerow([
                    p["name"], p["code"], p["quantity_sold"],
                    p["revenue"], p["order_count"]
                ])
        
        output.seek(0)
        return output
