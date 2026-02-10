"""Quoting API endpoints.

GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001
"""
from typing import Optional, List

import io

from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.time import utcnow
from app.auth.dependencies import get_current_user, require_role
from app.auth.models import UserRole
from app.services.quote_service import QuoteService
from app.services.quote_pdf_service import generate_quote_pdf
from app.models.quoting.models import QuoteStatus, QuoteItemType

router = APIRouter(prefix="/api/v1/quotes", tags=["报价管理"])


# ============ Pydantic Schemas ============

class QuoteItemCreate(BaseModel):
    """Quote item creation schema."""
    product_id: Optional[str] = Field(None, description="关联产品ID")
    item_type: str = Field(QuoteItemType.PRODUCT.value, description="项目类型")
    name: str = Field(..., description="项目名称")
    description: Optional[str] = Field(None, description="项目描述")
    quantity: float = Field(1.0, ge=0, description="数量")
    unit: str = Field("个", description="单位")
    unit_price: float = Field(..., ge=0, description="单价")
    discount_percent: float = Field(0.0, ge=0, le=100, description="折扣率(%)")


class QuoteCreate(BaseModel):
    """Quote creation schema."""
    customer_id: str = Field(..., description="客户ID")
    title: Optional[str] = Field(None, description="报价标题")
    description: Optional[str] = Field(None, description="报价说明")
    terms: Optional[str] = Field(None, description="商务条款")
    valid_days: int = Field(30, ge=1, le=365, description="有效期(天)")
    items: List[QuoteItemCreate] = Field(..., min_length=1, description="报价项目")
    template_id: Optional[str] = Field(None, description="使用的模板ID")


class QuoteUpdate(BaseModel):
    """Quote update schema."""
    title: Optional[str] = Field(None, description="报价标题")
    description: Optional[str] = Field(None, description="报价说明")
    terms: Optional[str] = Field(None, description="商务条款")
    valid_until: Optional[str] = Field(None, description="有效期")
    items: Optional[List[QuoteItemCreate]] = Field(None, description="报价项目")


class QuoteResponse(BaseModel):
    """Quote response schema."""
    id: str
    quote_number: str
    version: int
    customer_id: str
    customer_name: str
    title: str
    total_amount: float
    status: str
    created_at: str
    
    model_config = ConfigDict(from_attributes=True)


class QuoteListResponse(BaseModel):
    """Quote list response."""
    items: List[QuoteResponse]
    total: int
    limit: int
    offset: int


class QuoteDetailResponse(BaseModel):
    """Quote detail response."""
    id: str
    quote_number: str
    version: int
    customer_id: str
    customer_name: str
    customer_contact: Optional[str]
    customer_phone: Optional[str]
    customer_email: Optional[str]
    sales_id: Optional[str]
    sales_name: Optional[str]
    title: str
    description: Optional[str]
    terms: Optional[str]
    valid_until: Optional[str]
    subtotal: float
    discount_amount: float
    tax_rate: float
    tax_amount: float
    total_amount: float
    currency: str
    status: str
    requires_approval: bool
    approved_by: Optional[str]
    approved_at: Optional[str]
    items: List[dict]
    created_at: str
    updated_at: str


class QuoteTemplateCreate(BaseModel):
    """Quote template creation schema."""
    name: str = Field(..., description="模板名称")
    code: str = Field(..., description="模板编码")
    description: Optional[str] = Field(None, description="模板描述")
    title_template: Optional[str] = Field(None, description="标题模板")
    description_template: Optional[str] = Field(None, description="描述模板")
    terms_template: Optional[str] = Field(None, description="商务条款模板")
    default_valid_days: int = Field(30, description="默认有效期(天)")
    default_tax_rate: float = Field(6.0, description="默认税率(%)")
    items_template: Optional[List[dict]] = Field(None, description="模板项目")
    category: Optional[str] = Field(None, description="模板分类")


class QuoteFromTemplate(BaseModel):
    """Create quote from template schema."""
    customer_id: str = Field(..., description="客户ID")
    overrides: Optional[dict] = Field(None, description="覆盖模板的内容")


class ApprovalAction(BaseModel):
    """Approval action schema."""
    comments: Optional[str] = Field(None, description="审批意见")


class CustomerResponse(BaseModel):
    """Customer response schema."""
    notes: Optional[str] = Field(None, description="备注")


# ============ Quote CRUD Endpoints ============

@router.post(
    "",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建报价单",
    description="创建新的报价单"
)
async def create_quote(
    data: QuoteCreate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new quote."""
    service = QuoteService(db)
    
    quote = await service.create_quote(
        customer_id=data.customer_id,
        sales_id=user.get("sub"),
        items=[item.model_dump() for item in data.items],
        title=data.title,
        description=data.description,
        terms=data.terms,
        valid_days=data.valid_days,
        template_id=data.template_id,
        created_by=user.get("sub")
    )
    
    return {
        "status": "success",
        "message": "报价单创建成功",
        "data": quote.to_dict(include_items=True)
    }


@router.get(
    "",
    response_model=QuoteListResponse,
    summary="报价单列表",
    description="获取报价单列表"
)
async def list_quotes(
    status: Optional[str] = Query(None, description="状态筛选"),
    customer_id: Optional[str] = Query(None, description="客户筛选"),
    keyword: Optional[str] = Query(None, description="关键词搜索"),
    min_amount: Optional[float] = Query(None, ge=0, description="最低金额"),
    max_amount: Optional[float] = Query(None, ge=0, description="最高金额"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List quotes."""
    service = QuoteService(db)
    
    filters = {}
    
    # Regular sales can only see their own quotes
    if user.get("role") == UserRole.SALES_REP.value:
        filters["sales_id"] = user.get("sub")
    elif customer_id:
        filters["customer_id"] = customer_id
    
    if status:
        filters["status"] = status
    if keyword:
        filters["keyword"] = keyword
    if min_amount is not None:
        filters["min_amount"] = min_amount
    if max_amount is not None:
        filters["max_amount"] = max_amount
    
    quotes, total = await service.list_quotes(
        filters=filters if filters else None,
        limit=limit,
        offset=offset
    )
    
    return QuoteListResponse(
        items=[QuoteResponse(
            id=q.id,
            quote_number=q.quote_number,
            version=q.version,
            customer_id=q.customer_id,
            customer_name=q.customer_name,
            title=q.title,
            total_amount=q.total_amount,
            status=q.status,
            created_at=q.created_at.isoformat() if q.created_at else ""
        ) for q in quotes],
        total=total,
        limit=limit,
        offset=offset
    )


# ============ Public Share Endpoints (no auth, must be before /{quote_id}) ============

@router.get(
    "/share/{token}",
    response_model=dict,
    summary="公开查看报价",
    description="通过分享链接查看报价单（无需登录）"
)
async def get_shared_quote(
    token: str,
    db: AsyncSession = Depends(get_db)
):
    """View a quote via share token (public, no auth)."""
    service = QuoteService(db)
    quote = await service.get_quote_by_share_token(token)
    if not quote:
        raise HTTPException(status_code=404, detail="分享链接无效")

    if quote.valid_until and quote.valid_until < utcnow():
        await service.record_expired_share_access(quote, token)
        raise HTTPException(status_code=410, detail="报价单已过期")

    return {
        "status": "success",
        "data": quote.to_dict(include_items=True)
    }


@router.get(
    "/share/{token}/pdf",
    summary="公开下载PDF",
    description="通过分享链接下载报价单PDF（无需登录）"
)
async def get_shared_quote_pdf(
    token: str,
    db: AsyncSession = Depends(get_db)
):
    """Download PDF via share token (public, no auth)."""
    service = QuoteService(db)
    quote = await service.get_quote_by_share_token(token)
    if not quote:
        raise HTTPException(status_code=404, detail="分享链接无效")

    if quote.valid_until and quote.valid_until < utcnow():
        await service.record_expired_share_access(quote, token)
        raise HTTPException(status_code=410, detail="报价单已过期")

    pdf_bytes = generate_quote_pdf(quote.to_dict(include_items=True))
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="quote_{quote.quote_number}.pdf"'
        }
    )


# ============ Quote Detail ============

@router.get(
    "/{quote_id}",
    response_model=dict,
    summary="报价单详情",
    description="获取报价单详细信息"
)
async def get_quote(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get quote detail."""
    service = QuoteService(db)
    
    quote = await service.get_quote(quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="报价单不存在")
    
    # Check permission
    if user.get("role") == UserRole.SALES_REP.value and quote.sales_id != user.get("sub"):
        raise HTTPException(status_code=403, detail="无权查看此报价单")
    
    return {
        "status": "success",
        "data": quote.to_dict(include_items=True)
    }


@router.put(
    "/{quote_id}",
    response_model=dict,
    summary="更新报价单",
    description="更新报价单信息（仅草稿状态）"
)
async def update_quote(
    quote_id: str,
    data: QuoteUpdate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update a quote."""
    service = QuoteService(db)
    
    quote = await service.get_quote(quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="报价单不存在")
    
    # Check permission
    if quote.sales_id != user.get("sub") and user.get("role") not in [
        UserRole.ADMIN.value, UserRole.SALES_MANAGER.value
    ]:
        raise HTTPException(status_code=403, detail="无权修改此报价单")
    
    try:
        update_data = data.model_dump(exclude_unset=True)
        if data.items:
            update_data["items"] = [item.model_dump() for item in data.items]
        
        quote = await service.update_quote(
            quote_id=quote_id,
            data=update_data,
            updated_by=user.get("sub")
        )
        
        return {
            "status": "success",
            "message": "报价单更新成功",
            "data": quote.to_dict(include_items=True)
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete(
    "/{quote_id}",
    response_model=dict,
    summary="删除报价单",
    description="删除报价单（仅草稿状态）"
)
async def delete_quote(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a quote."""
    service = QuoteService(db)
    
    quote = await service.get_quote(quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="报价单不存在")
    
    # Check permission
    if quote.sales_id != user.get("sub") and user.get("role") not in [
        UserRole.ADMIN.value, UserRole.SALES_MANAGER.value
    ]:
        raise HTTPException(status_code=403, detail="无权删除此报价单")
    
    try:
        success = await service.delete_quote(quote_id)
        if success:
            return {"status": "success", "message": "报价单删除成功"}
        else:
            raise HTTPException(status_code=400, detail="删除失败")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============ Quote Workflow Endpoints ============

@router.post(
    "/{quote_id}/submit",
    response_model=dict,
    summary="提交审批",
    description="提交报价单进行审批"
)
async def submit_for_approval(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Submit quote for approval."""
    service = QuoteService(db)
    
    quote = await service.get_quote(quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="报价单不存在")
    
    if quote.sales_id != user.get("sub"):
        raise HTTPException(status_code=403, detail="无权操作此报价单")
    
    try:
        quote = await service.submit_for_approval(quote_id)
        return {
            "status": "success",
            "message": "已提交审批" if quote.requires_approval else "已自动批准",
            "data": quote.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{quote_id}/approve",
    response_model=dict,
    summary="批准报价单",
    description="批准报价单（需要审批权限）"
)
async def approve_quote(
    quote_id: str,
    data: ApprovalAction,
    user: dict = Depends(require_role([UserRole.ADMIN, UserRole.SALES_MANAGER])),
    db: AsyncSession = Depends(get_db)
):
    """Approve a quote."""
    service = QuoteService(db)
    
    try:
        quote = await service.approve_quote(
            quote_id=quote_id,
            approver_id=user.get("sub"),
            approver_name=user.get("name", "Unknown"),
            comments=data.comments
        )
        return {
            "status": "success",
            "message": "报价单已批准",
            "data": quote.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{quote_id}/reject",
    response_model=dict,
    summary="拒绝报价单",
    description="拒绝报价单（需要审批权限）"
)
async def reject_quote(
    quote_id: str,
    data: ApprovalAction,
    user: dict = Depends(require_role([UserRole.ADMIN, UserRole.SALES_MANAGER])),
    db: AsyncSession = Depends(get_db)
):
    """Reject a quote."""
    service = QuoteService(db)
    
    try:
        quote = await service.reject_quote(
            quote_id=quote_id,
            approver_id=user.get("sub"),
            reason=data.comments or "审批未通过"
        )
        return {
            "status": "success",
            "message": "报价单已拒绝",
            "data": quote.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{quote_id}/send",
    response_model=dict,
    summary="发送给客户",
    description="发送报价单给客户"
)
async def send_to_customer(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Send quote to customer."""
    service = QuoteService(db)
    
    quote = await service.get_quote(quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="报价单不存在")
    
    if quote.sales_id != user.get("sub"):
        raise HTTPException(status_code=403, detail="无权操作此报价单")
    
    try:
        quote = await service.send_to_customer(quote_id)
        return {
            "status": "success",
            "message": "报价单已发送给客户",
            "data": quote.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{quote_id}/accept",
    response_model=dict,
    summary="客户接受",
    description="标记报价单为客户已接受"
)
async def customer_accept(
    quote_id: str,
    data: CustomerResponse,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Mark quote as accepted by customer."""
    service = QuoteService(db)
    
    try:
        quote = await service.customer_accept(quote_id, data.notes)
        return {
            "status": "success",
            "message": "报价单已接受",
            "data": quote.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{quote_id}/decline",
    response_model=dict,
    summary="客户拒绝",
    description="标记报价单为客户已拒绝"
)
async def customer_decline(
    quote_id: str,
    data: CustomerResponse,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Mark quote as declined by customer."""
    service = QuoteService(db)
    
    try:
        quote = await service.customer_decline(quote_id, data.notes)
        return {
            "status": "success",
            "message": "报价单已拒绝",
            "data": quote.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============ PDF / Share / Version / Convert Endpoints ============

@router.get(
    "/{quote_id}/pdf",
    summary="下载PDF",
    description="下载报价单PDF"
)
async def download_quote_pdf(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Download quote as PDF."""
    service = QuoteService(db)
    quote = await service.get_quote(quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="报价单不存在")

    pdf_bytes = generate_quote_pdf(quote.to_dict(include_items=True))
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="quote_{quote.quote_number}.pdf"'
        }
    )


@router.post(
    "/{quote_id}/share",
    response_model=dict,
    summary="生成分享链接",
    description="生成报价单分享链接"
)
async def generate_share_link(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate a share token for a quote."""
    service = QuoteService(db)
    try:
        token = await service.generate_share_token(quote_id)
        return {
            "status": "success",
            "data": {"share_token": token}
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get(
    "/{quote_id}/versions",
    response_model=dict,
    summary="版本历史",
    description="获取报价单版本历史"
)
async def get_version_history(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get version history for a quote."""
    service = QuoteService(db)
    try:
        versions = await service.get_version_history(quote_id)
        return {
            "status": "success",
            "data": versions
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post(
    "/{quote_id}/versions",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建新版本",
    description="创建报价单新版本"
)
async def create_new_version(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new version of a quote."""
    service = QuoteService(db)
    try:
        quote = await service.create_new_version(
            quote_id=quote_id,
            created_by=user.get("sub")
        )
        return {
            "status": "success",
            "message": "新版本创建成功",
            "data": quote.to_dict(include_items=True)
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{quote_id}/convert",
    response_model=dict,
    summary="转订单",
    description="将报价单转为订单"
)
async def convert_to_order(
    quote_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Convert a quote to an order."""
    service = QuoteService(db)
    try:
        quote = await service.convert_to_order(quote_id)
        return {
            "status": "success",
            "message": "报价单已转为订单",
            "data": quote.to_dict(include_items=True)
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============ Template Endpoints ============

@router.get(
    "/templates/list",
    response_model=dict,
    summary="模板列表",
    description="获取报价单模板列表"
)
async def list_templates(
    category: Optional[str] = Query(None, description="分类筛选"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List quote templates."""
    service = QuoteService(db)
    
    templates, total = await service.list_templates(
        category=category,
        active_only=True,
        limit=limit,
        offset=offset
    )
    
    return {
        "status": "success",
        "data": {
            "items": [t.to_dict(include_items=True) for t in templates],
            "total": total,
            "limit": limit,
            "offset": offset
        }
    }


@router.post(
    "/templates",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建模板",
    description="创建新的报价单模板（管理员权限）"
)
async def create_template(
    data: QuoteTemplateCreate,
    user: dict = Depends(require_role([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Create a quote template."""
    service = QuoteService(db)
    
    template = await service.create_template(
        name=data.name,
        code=data.code,
        data=data.model_dump(exclude_unset=True),
        created_by=user.get("sub")
    )
    
    return {
        "status": "success",
        "message": "模板创建成功",
        "data": template.to_dict(include_items=True)
    }


@router.post(
    "/templates/{template_id}/create",
    response_model=dict,
    summary="从模板创建",
    description="使用模板创建报价单"
)
async def create_from_template(
    template_id: str,
    data: QuoteFromTemplate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create quote from template."""
    service = QuoteService(db)
    
    try:
        quote = await service.create_quote_from_template(
            template_id=template_id,
            customer_id=data.customer_id,
            sales_id=user.get("sub"),
            overrides=data.overrides
        )
        
        return {
            "status": "success",
            "message": "报价单创建成功",
            "data": quote.to_dict(include_items=True)
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
