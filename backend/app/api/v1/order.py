"""Order management API endpoints.

GOAL/TRACE: GOAL-ORDER-001 | VS-ORDER-001
"""
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, status, Query
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.auth.dependencies import get_current_user_strict, require_role_strict
from app.auth.models import UserRole
from app.services.order_service import OrderService
from app.models.order.models import OrderStatus, PaymentStatus, PaymentMethod

router = APIRouter(prefix="/api/v1/orders", tags=["订单管理"])


def _raise_not_found_or_bad_request(error: ValueError, not_found_detail: str) -> None:
    """Raise 404 for not-found errors, otherwise 400."""
    if "not found" in str(error).lower():
        raise HTTPException(status_code=404, detail=not_found_detail)
    raise HTTPException(status_code=400, detail=str(error))


# ============ Pydantic Schemas ============

class OrderItemCreate(BaseModel):
    """Order item creation schema."""
    product_id: Optional[str] = Field(None, description="关联产品ID")
    name: str = Field(..., description="项目名称")
    description: Optional[str] = Field(None, description="项目描述")
    quantity: float = Field(1.0, ge=0, description="数量")
    unit: str = Field("个", description="单位")
    unit_price: float = Field(..., ge=0, description="单价")
    discount_percent: float = Field(0.0, ge=0, le=100, description="折扣率(%)")


class OrderCreate(BaseModel):
    """Order creation schema."""
    customer_id: str = Field(..., description="客户ID")
    title: Optional[str] = Field(None, description="订单标题")
    description: Optional[str] = Field(None, description="订单说明")
    terms: Optional[str] = Field(None, description="交付条款")
    delivery_address: Optional[str] = Field(None, description="交付地址")
    expected_delivery_date: Optional[str] = Field(None, description="预计交付日期")
    items: List[OrderItemCreate] = Field(..., min_length=1, description="订单项目")
    quote_id: Optional[str] = Field(None, description="来源报价单ID")


class OrderUpdate(BaseModel):
    """Order update schema."""
    title: Optional[str] = Field(None, description="订单标题")
    description: Optional[str] = Field(None, description="订单说明")
    terms: Optional[str] = Field(None, description="交付条款")
    delivery_address: Optional[str] = Field(None, description="交付地址")
    expected_delivery_date: Optional[str] = Field(None, description="预计交付日期")
    contract_number: Optional[str] = Field(None, description="合同编号")
    items: Optional[List[OrderItemCreate]] = Field(None, description="订单项目")


class OrderResponse(BaseModel):
    """Order response schema."""
    id: str
    order_number: str
    customer_id: str
    customer_name: str
    title: str
    total_amount: float
    status: str
    payment_status: str
    created_at: str
    
    model_config = ConfigDict(from_attributes=True)


class OrderListResponse(BaseModel):
    """Order list response."""
    items: List[OrderResponse]
    total: int
    limit: int
    offset: int


class PaymentCreate(BaseModel):
    """Payment creation schema."""
    amount: float = Field(..., gt=0, description="支付金额")
    method: str = Field(..., description="支付方式")
    is_deposit: bool = Field(False, description="是否为定金")
    is_final: bool = Field(False, description="是否为尾款")
    scheduled_date: Optional[str] = Field(None, description="计划支付日期")
    notes: Optional[str] = Field(None, description="备注")


class PaymentRecord(BaseModel):
    """Payment record schema."""
    transaction_id: Optional[str] = Field(None, description="交易流水号")


class TrackingInfo(BaseModel):
    """Tracking info schema."""
    tracking_number: Optional[str] = Field(None, description="物流单号")


# ============ Order CRUD Endpoints ============

@router.post(
    "",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建订单",
    description="创建新订单"
)
async def create_order(
    data: OrderCreate,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Create a new order."""
    service = OrderService(db)
    
    from datetime import datetime
    expected_date = None
    if data.expected_delivery_date:
        expected_date = datetime.fromisoformat(data.expected_delivery_date.replace('Z', '+00:00'))
    
    try:
        order = await service.create_order(
            customer_id=data.customer_id,
            sales_id=user.get("sub"),
            items=[item.model_dump() for item in data.items],
            title=data.title,
            description=data.description,
            terms=data.terms,
            delivery_address=data.delivery_address,
            expected_delivery_date=expected_date,
            quote_id=data.quote_id,
            created_by=user.get("sub")
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    return {
        "status": "success",
        "message": "订单创建成功",
        "data": order.to_dict(include_items=True)
    }


@router.get(
    "",
    response_model=OrderListResponse,
    summary="订单列表",
    description="获取订单列表"
)
async def list_orders(
    status: Optional[str] = Query(None, description="状态筛选"),
    payment_status: Optional[str] = Query(None, description="支付状态筛选"),
    customer_id: Optional[str] = Query(None, description="客户筛选"),
    keyword: Optional[str] = Query(None, description="关键词搜索"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """List orders."""
    service = OrderService(db)
    
    filters = {}
    
    # Regular sales can only see their own orders
    if user.get("role") == UserRole.SALES_REP.value:
        filters["sales_id"] = user.get("sub")
    elif customer_id:
        filters["customer_id"] = customer_id
    
    if status:
        filters["status"] = status
    if payment_status:
        filters["payment_status"] = payment_status
    if keyword:
        filters["keyword"] = keyword
    
    orders, total = await service.list_orders(
        filters=filters if filters else None,
        limit=limit,
        offset=offset
    )
    
    return OrderListResponse(
        items=[OrderResponse(
            id=o.id,
            order_number=o.order_number,
            customer_id=o.customer_id,
            customer_name=o.customer_name,
            title=o.title,
            total_amount=o.total_amount,
            status=o.status,
            payment_status=o.payment_status,
            created_at=o.created_at.isoformat() if o.created_at else ""
        ) for o in orders],
        total=total,
        limit=limit,
        offset=offset
    )


@router.get(
    "/{order_id}",
    response_model=dict,
    summary="订单详情",
    description="获取订单详细信息"
)
async def get_order(
    order_id: str,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Get order detail."""
    service = OrderService(db)
    
    order = await service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    # Check permission
    if user.get("role") == UserRole.SALES_REP.value and order.sales_id != user.get("sub"):
        raise HTTPException(status_code=403, detail="无权查看此订单")
    
    return {
        "status": "success",
        "data": order.to_dict(include_items=True)
    }


@router.put(
    "/{order_id}",
    response_model=dict,
    summary="更新订单",
    description="更新订单信息（仅草稿或待确认状态）"
)
async def update_order(
    order_id: str,
    data: OrderUpdate,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Update an order."""
    service = OrderService(db)
    
    order = await service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    # Check permission
    if order.sales_id != user.get("sub") and user.get("role") not in [
        UserRole.ADMIN.value, UserRole.SALES_MANAGER.value
    ]:
        raise HTTPException(status_code=403, detail="无权修改此订单")
    
    try:
        update_data = data.model_dump(exclude_unset=True)
        if data.items:
            update_data["items"] = [item.model_dump() for item in data.items]
        if data.expected_delivery_date:
            from datetime import datetime
            update_data["expected_delivery_date"] = datetime.fromisoformat(
                data.expected_delivery_date.replace('Z', '+00:00')
            )
        
        order = await service.update_order(
            order_id=order_id,
            data=update_data,
            updated_by=user.get("sub")
        )
        
        return {
            "status": "success",
            "message": "订单更新成功",
            "data": order.to_dict(include_items=True)
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete(
    "/{order_id}",
    response_model=dict,
    summary="删除订单",
    description="删除订单（仅草稿状态）"
)
async def delete_order(
    order_id: str,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Delete an order."""
    service = OrderService(db)
    
    order = await service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    # Check permission
    if order.sales_id != user.get("sub") and user.get("role") not in [
        UserRole.ADMIN.value, UserRole.SALES_MANAGER.value
    ]:
        raise HTTPException(status_code=403, detail="无权删除此订单")
    
    try:
        success = await service.delete_order(order_id)
        if success:
            return {"status": "success", "message": "订单删除成功"}
        else:
            raise HTTPException(status_code=400, detail="删除失败")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============ Order Workflow Endpoints ============

@router.post(
    "/{order_id}/confirm",
    response_model=dict,
    summary="确认订单",
    description="确认草稿订单"
)
async def confirm_order(
    order_id: str,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Confirm order."""
    service = OrderService(db)
    
    order = await service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    if order.sales_id != user.get("sub"):
        raise HTTPException(status_code=403, detail="无权操作此订单")
    
    try:
        order = await service.confirm_order(order_id)
        return {
            "status": "success",
            "message": "订单已确认",
            "data": order.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/{order_id}/approve",
    response_model=dict,
    summary="审批订单",
    description="审批订单（经理权限）"
)
async def approve_order(
    order_id: str,
    user: dict = Depends(require_role_strict([UserRole.ADMIN, UserRole.SALES_MANAGER])),
    db: AsyncSession = Depends(get_db)
):
    """Approve order."""
    service = OrderService(db)
    
    try:
        order = await service.approve_order(order_id)
        return {
            "status": "success",
            "message": "订单已审批通过",
            "data": order.to_dict()
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "订单不存在")


@router.post(
    "/{order_id}/process",
    response_model=dict,
    summary="开始处理",
    description="开始订单处理"
)
async def start_processing(
    order_id: str,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Start order processing."""
    service = OrderService(db)
    
    try:
        order = await service.start_processing(order_id)
        return {
            "status": "success",
            "message": "订单开始处理",
            "data": order.to_dict()
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "订单不存在")


@router.post(
    "/{order_id}/ship",
    response_model=dict,
    summary="发货",
    description="标记订单已发货"
)
async def ship_order(
    order_id: str,
    data: TrackingInfo,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Mark order as shipped."""
    service = OrderService(db)
    
    try:
        order = await service.ship_order(order_id, data.tracking_number)
        return {
            "status": "success",
            "message": "订单已发货",
            "data": order.to_dict()
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "订单不存在")


@router.post(
    "/{order_id}/deliver",
    response_model=dict,
    summary="交付",
    description="标记订单已交付"
)
async def deliver_order(
    order_id: str,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Mark order as delivered."""
    service = OrderService(db)
    
    try:
        order = await service.deliver_order(order_id)
        return {
            "status": "success",
            "message": "订单已交付",
            "data": order.to_dict()
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "订单不存在")


@router.post(
    "/{order_id}/complete",
    response_model=dict,
    summary="完成订单",
    description="标记订单已完成"
)
async def complete_order(
    order_id: str,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Complete order."""
    service = OrderService(db)
    
    try:
        order = await service.complete_order(order_id)
        return {
            "status": "success",
            "message": "订单已完成",
            "data": order.to_dict()
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "订单不存在")


@router.post(
    "/{order_id}/cancel",
    response_model=dict,
    summary="取消订单",
    description="取消订单"
)
async def cancel_order(
    order_id: str,
    reason: Optional[str] = None,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Cancel order."""
    service = OrderService(db)
    
    order = await service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    # Check permission
    if order.sales_id != user.get("sub") and user.get("role") not in [
        UserRole.ADMIN.value, UserRole.SALES_MANAGER.value
    ]:
        raise HTTPException(status_code=403, detail="无权取消此订单")
    
    try:
        order = await service.cancel_order(order_id, reason)
        return {
            "status": "success",
            "message": "订单已取消",
            "data": order.to_dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============ Payment Endpoints ============

@router.post(
    "/{order_id}/payments",
    response_model=dict,
    summary="添加付款计划",
    description="添加付款计划或记录"
)
async def add_payment(
    order_id: str,
    data: PaymentCreate,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Add payment to order."""
    service = OrderService(db)
    
    from datetime import datetime
    scheduled_date = None
    if data.scheduled_date:
        scheduled_date = datetime.fromisoformat(data.scheduled_date.replace('Z', '+00:00'))
    
    try:
        payment = await service.add_payment(
            order_id=order_id,
            amount=data.amount,
            method=data.method,
            is_deposit=data.is_deposit,
            is_final=data.is_final,
            scheduled_date=scheduled_date,
            notes=data.notes,
            created_by=user.get("sub")
        )
        
        return {
            "status": "success",
            "message": "付款计划添加成功",
            "data": payment.to_dict()
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "订单不存在")


@router.post(
    "/payments/{payment_id}/record",
    response_model=dict,
    summary="记录付款",
    description="记录实际付款到账"
)
async def record_payment(
    payment_id: str,
    data: PaymentRecord,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Record payment received."""
    service = OrderService(db)
    
    try:
        payment = await service.record_payment(
            payment_id=payment_id,
            transaction_id=data.transaction_id
        )
        
        return {
            "status": "success",
            "message": "付款记录成功",
            "data": payment.to_dict()
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "付款记录不存在")


@router.post(
    "/from-quote/{quote_id}",
    response_model=dict,
    summary="从报价创建订单",
    description="基于已接受的报价创建订单"
)
async def create_from_quote(
    quote_id: str,
    expected_delivery_date: Optional[str] = None,
    user: dict = Depends(get_current_user_strict),
    db: AsyncSession = Depends(get_db)
):
    """Create order from quote."""
    service = OrderService(db)
    
    from datetime import datetime
    expected_date = None
    if expected_delivery_date:
        expected_date = datetime.fromisoformat(expected_delivery_date.replace('Z', '+00:00'))
    
    try:
        order = await service.create_order_from_quote(
            quote_id=quote_id,
            sales_id=user.get("sub"),
            expected_delivery_date=expected_date,
            created_by=user.get("sub")
        )
        
        return {
            "status": "success",
            "message": "订单创建成功",
            "data": order.to_dict(include_items=True)
        }
    except ValueError as e:
        _raise_not_found_or_bad_request(e, "报价单不存在")
