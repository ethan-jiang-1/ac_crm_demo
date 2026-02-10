"""Analytics API endpoints.

GOAL/TRACE: GOAL-ANALYTICS-001 | VS-ANALYTICS-001
"""
from datetime import datetime, timedelta
from typing import Optional

from fastapi import APIRouter, Depends, Query, Response, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.time import utcnow
from app.auth.dependencies import get_current_user, require_role
from app.auth.models import UserRole
from app.services.analytics.sales_funnel import SalesFunnelAnalytics
from app.services.analytics.customer_analytics import CustomerAnalytics
from app.services.analytics.product_analytics import ProductAnalytics
from app.services.analytics.reports import ReportService
from app.services.analytics.executive_insights import ExecutiveInsightService

router = APIRouter(prefix="/api/v1/analytics", tags=["数据分析"])


# ============ Sales Funnel Analytics ============

@router.get(
    "/sales/funnel",
    summary="销售漏斗",
    description="获取销售漏斗数据分析"
)
async def get_sales_funnel(
    start_date: Optional[str] = Query(None, description="开始日期 (ISO格式)"),
    end_date: Optional[str] = Query(None, description="结束日期 (ISO格式)"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get sales funnel analytics."""
    service = SalesFunnelAnalytics(db)
    
    # Parse dates
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    # Filter by sales if not admin/manager
    sales_id = None
    if user.get("role") == UserRole.SALES_REP.value:
        sales_id = user.get("sub")
    
    data = await service.get_funnel_overview(start, end, sales_id)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/sales/pipeline",
    summary="销售管道",
    description="获取当前销售管道状态"
)
async def get_sales_pipeline(
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get current sales pipeline."""
    service = SalesFunnelAnalytics(db)
    
    # Filter by sales if not admin/manager
    sales_id = None
    if user.get("role") == UserRole.SALES_REP.value:
        sales_id = user.get("sub")
    
    data = await service.get_sales_pipeline(sales_id)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/sales/performance",
    summary="销售表现",
    description="获取销售业绩时间序列数据"
)
async def get_sales_performance(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    group_by: str = Query("day", description="分组方式: day/week/month"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get sales performance over time."""
    service = SalesFunnelAnalytics(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    sales_id = None
    if user.get("role") == UserRole.SALES_REP.value:
        sales_id = user.get("sub")
    
    data = await service.get_sales_performance(start, end, group_by)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/sales/leaderboard",
    summary="销售业绩排行榜",
    description="获取销售团队业绩排名与进步榜"
)
async def get_sales_leaderboard(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get sales leaderboard."""
    service = ExecutiveInsightService(db)
    start = datetime.fromisoformat(start_date.replace("Z", "+00:00")) if start_date else None
    end = datetime.fromisoformat(end_date.replace("Z", "+00:00")) if end_date else None
    data = await service.get_sales_leaderboard(start, end)
    return {"status": "success", "data": data}


@router.get(
    "/sales/ability",
    summary="销售能力雷达",
    description="获取销售能力雷达评分"
)
async def get_sales_ability(
    sales_id: Optional[str] = Query(None, description="销售ID"),
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get sales ability radar."""
    role = user.get("role")
    target_sales_id = sales_id or user.get("sub")
    if role == UserRole.SALES_REP.value and target_sales_id != user.get("sub"):
        raise HTTPException(status_code=403, detail="无权查看其他销售能力")

    start = datetime.fromisoformat(start_date.replace("Z", "+00:00")) if start_date else None
    end = datetime.fromisoformat(end_date.replace("Z", "+00:00")) if end_date else None

    service = ExecutiveInsightService(db)
    data = await service.get_sales_ability_radar(target_sales_id, start, end)
    return {"status": "success", "data": data}


# ============ Customer Analytics ============

@router.get(
    "/customers/distribution",
    summary="客户分布",
    description="获取客户分布统计"
)
async def get_customer_distribution(
    by_tier: bool = Query(True, description="按等级"),
    by_status: bool = Query(True, description="按状态"),
    by_industry: bool = Query(True, description="按行业"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get customer distribution analysis."""
    service = CustomerAnalytics(db)
    
    data = await service.get_customer_distribution(by_tier, by_status, by_industry)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/customers/value",
    summary="客户价值分析",
    description="分析客户生命周期价值"
)
async def get_customer_value(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get customer value analysis."""
    service = CustomerAnalytics(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    data = await service.get_customer_value_analysis(start, end)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/customers/acquisition",
    summary="客户获取",
    description="分析客户获取趋势"
)
async def get_customer_acquisition(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get customer acquisition analysis."""
    service = CustomerAnalytics(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    data = await service.get_customer_acquisition(start, end)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/customers/rfm",
    summary="RFM分析",
    description="RFM客户细分分析"
)
async def get_rfm_analysis(
    limit: int = Query(100, description="返回数量"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get RFM analysis."""
    service = CustomerAnalytics(db)
    
    data = await service.get_customer_rfm_analysis(limit)
    
    return {
        "status": "success",
        "data": data
    }


# ============ Product Analytics ============

@router.get(
    "/products/performance",
    summary="产品表现",
    description="获取产品销售表现"
)
async def get_product_performance(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    limit: int = Query(20, description="返回数量"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get product performance analysis."""
    service = ProductAnalytics(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    data = await service.get_product_performance(start, end, limit)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/products/trends",
    summary="产品趋势",
    description="获取产品销售趋势"
)
async def get_product_trends(
    product_id: Optional[str] = Query(None, description="产品ID"),
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get product sales trends."""
    service = ProductAnalytics(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    data = await service.get_product_trends(product_id, start, end)
    
    return {
        "status": "success",
        "data": data
    }


@router.get(
    "/products/inventory",
    summary="库存状态",
    description="获取产品库存概览"
)
async def get_inventory_status(
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get product inventory status."""
    service = ProductAnalytics(db)
    
    data = await service.get_inventory_status()
    
    return {
        "status": "success",
        "data": data
    }


# ============ Reports & Export ============

@router.get(
    "/reports/sales",
    summary="销售报表",
    description="生成销售报表"
)
async def generate_sales_report(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    format: str = Query("json", description="格式: json/csv"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate sales report."""
    service = ReportService(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    report = await service.generate_sales_report(start, end, format)
    
    if format == "csv":
        return StreamingResponse(
            report,
            media_type="text/csv",
            headers={
                "Content-Disposition": "attachment; filename=sales_report.csv",
                "Content-Type": "text/csv"
            }
        )
    
    return {
        "status": "success",
        "data": report
    }


@router.get(
    "/reports/customers",
    summary="客户报表",
    description="生成客户分析报表"
)
async def generate_customer_report(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    format: str = Query("json", description="格式: json/csv"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate customer report."""
    service = ReportService(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    report = await service.generate_customer_report(start, end, format)
    
    if format == "csv":
        return StreamingResponse(
            report,
            media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=customer_report.csv"}
        )
    
    return {
        "status": "success",
        "data": report
    }


@router.get(
    "/reports/products",
    summary="产品报表",
    description="生成产品表现报表"
)
async def generate_product_report(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    format: str = Query("json", description="格式: json/csv"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate product report."""
    service = ReportService(db)
    
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
    if end_date:
        end = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
    
    report = await service.generate_product_report(start, end, format)
    
    if format == "csv":
        return StreamingResponse(
            report,
            media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=product_report.csv"}
        )
    
    return {
        "status": "success",
        "data": report
    }


@router.get(
    "/export/{data_type}",
    summary="数据导出",
    description="导出原始数据（CSV/JSON）"
)
async def export_data(
    data_type: str,  # customers, orders, quotes, products
    format: str = Query("csv", description="格式: csv/json"),
    status: Optional[str] = Query(None, description="状态筛选"),
    user: dict = Depends(require_role([UserRole.ADMIN, UserRole.SALES_MANAGER])),
    db: AsyncSession = Depends(get_db)
):
    """Export data."""
    service = ReportService(db)
    
    filters = {}
    if status:
        filters["status"] = status
    
    data = await service.export_data(data_type, format, filters)
    
    media_type = "text/csv" if format == "csv" else "application/json"
    filename = f"{data_type}_export.{format}"
    
    return StreamingResponse(
        data,
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )


# ============ Dashboard Summary ============

@router.get(
    "/dashboard",
    summary="仪表盘汇总",
    description="获取仪表盘关键指标汇总"
)
async def get_dashboard_summary(
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get dashboard summary."""
    sales_service = SalesFunnelAnalytics(db)
    customer_service = CustomerAnalytics(db)
    product_service = ProductAnalytics(db)
    insight_service = ExecutiveInsightService(db)
    
    # Get last 30 days data
    end_date = utcnow()
    start_date = end_date - timedelta(days=30)
    
    # Filter by sales if needed
    sales_id = None
    if user.get("role") == UserRole.SALES_REP.value:
        sales_id = user.get("sub")
    
    # Gather key metrics
    funnel = await sales_service.get_funnel_overview(start_date, end_date, sales_id)
    pipeline = await sales_service.get_sales_pipeline(sales_id)
    executive = await insight_service.get_executive_overview(start_date, end_date, sales_id)
    
    return {
        "status": "success",
        "data": {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "key_metrics": {
                "total_revenue": funnel["summary"]["total_revenue"],
                "total_orders": funnel["summary"]["total_orders"],
                "conversion_rate": funnel["summary"]["overall_conversion_rate"],
                "average_deal_size": funnel["summary"]["average_deal_size"],
                "pipeline_value": pipeline["total_pipeline_value"],
            },
            "executive_kpis": executive.get("kpis", {}),
            "insights": executive.get("insights", []),
            "funnel": funnel["funnel"],
            "quick_links": {
                "sales_funnel": "/api/v1/analytics/sales/funnel",
                "customers": "/api/v1/analytics/customers/distribution",
                "products": "/api/v1/analytics/products/performance",
            }
        }
    }
