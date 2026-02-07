"""Customer service layer.

GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001
primary_us: US-CUST-001
source_us: US-CUST-001, US-CUST-002
sc_ref: SC-CUST-001
ac_ref: AC-CUST-001, AC-CUST-002
slice_id: VS-CUST-001
"""
import uuid
from datetime import datetime, timezone
from typing import Optional, List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, desc

from app.models.customer.models import Customer, CustomerStatus, CustomerTier, FollowUpRecord
from app.auth.models import UserRole


class CustomerService:
    """Customer service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    # === CRUD Operations ===
    
    async def create_customer(self, data: dict, owner_id: str) -> Customer:
        """Create a new customer.
        
        US-CUST-001: 客户创建
        """
        customer = Customer(
            id=str(uuid.uuid4()),
            name=data["name"],
            contact_name=data.get("contact_name"),
            phone=data.get("phone"),
            email=data.get("email"),
            industry=data.get("industry"),
            scale=data.get("scale"),
            annual_revenue=data.get("annual_revenue"),
            region=data.get("region"),
            address=data.get("address"),
            status=data.get("status", CustomerStatus.POTENTIAL.value),
            source=data.get("source"),
            owner_id=owner_id,
            team_id=data.get("team_id"),
            tags=data.get("tags"),
        )
        
        self.db.add(customer)
        await self.db.commit()
        await self.db.refresh(customer)
        
        return customer
    
    async def get_customer(self, customer_id: str) -> Optional[Customer]:
        """Get customer by ID."""
        result = await self.db.execute(
            select(Customer).where(Customer.id == customer_id)
        )
        return result.scalar_one_or_none()
    
    async def get_customer_with_follow_ups(self, customer_id: str) -> Optional[Customer]:
        """Get customer with follow-up records.
        
        US-CUST-001: 客户360°视图
        """
        result = await self.db.execute(
            select(Customer).where(Customer.id == customer_id)
        )
        return result.scalar_one_or_none()
    
    async def list_customers(
        self,
        user_id: str,
        user_role: str,
        team_id: Optional[str] = None,
        filters: Optional[dict] = None,
        limit: int = 20,
        offset: int = 0
    ) -> tuple[List[Customer], int]:
        """List customers with permission filtering.
        
        SC-CUST-001: 数据权限隔离-销售/主管视角
        """
        query = select(Customer)
        count_query = select(Customer)
        
        # Apply permission filter
        if user_role == UserRole.SALES_REP.value:
            # Sales rep: only own customers
            query = query.where(Customer.owner_id == user_id)
            count_query = count_query.where(Customer.owner_id == user_id)
        elif user_role == UserRole.SALES_MANAGER.value:
            # Manager: team customers
            if team_id:
                query = query.where(Customer.team_id == team_id)
                count_query = count_query.where(Customer.team_id == team_id)
        # Admin: no filter
        
        # Apply additional filters
        if filters:
            if filters.get("tier"):
                query = query.where(Customer.tier == filters["tier"])
                count_query = count_query.where(Customer.tier == filters["tier"])
            if filters.get("status"):
                query = query.where(Customer.status == filters["status"])
                count_query = count_query.where(Customer.status == filters["status"])
            if filters.get("industry"):
                query = query.where(Customer.industry == filters["industry"])
                count_query = count_query.where(Customer.industry == filters["industry"])
            if filters.get("keyword"):
                keyword = f"%{filters['keyword']}%"
                query = query.where(
                    or_(
                        Customer.name.ilike(keyword),
                        Customer.contact_name.ilike(keyword),
                        Customer.phone.ilike(keyword)
                    )
                )
                count_query = count_query.where(
                    or_(
                        Customer.name.ilike(keyword),
                        Customer.contact_name.ilike(keyword),
                        Customer.phone.ilike(keyword)
                    )
                )
        
        # Order by updated_at desc
        query = query.order_by(desc(Customer.updated_at))
        query = query.limit(limit).offset(offset)
        
        # Execute
        result = await self.db.execute(query)
        customers = result.scalars().all()
        
        # Get total count
        count_result = await self.db.execute(count_query)
        total = len(count_result.scalars().all())
        
        return list(customers), total
    
    async def update_customer(self, customer_id: str, data: dict) -> Optional[Customer]:
        """Update customer."""
        customer = await self.get_customer(customer_id)
        if not customer:
            return None
        
        # Update fields
        for key, value in data.items():
            if hasattr(customer, key) and value is not None:
                setattr(customer, key, value)
        
        customer.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(customer)
        
        return customer
    
    async def delete_customer(self, customer_id: str) -> bool:
        """Delete customer."""
        customer = await self.get_customer(customer_id)
        if not customer:
            return False
        
        await self.db.delete(customer)
        await self.db.commit()
        
        return True
    
    # === Follow-up Operations ===
    
    async def add_follow_up(self, customer_id: str, data: dict, sales_id: str) -> FollowUpRecord:
        """Add follow-up record.
        
        US-CUST-001: 跟进历史
        """
        follow_up = FollowUpRecord(
            id=str(uuid.uuid4()),
            customer_id=customer_id,
            follow_up_type=data["follow_up_type"],
            content=data["content"],
            next_follow_up_at=data.get("next_follow_up_at"),
            next_follow_up_type=data.get("next_follow_up_type"),
            sales_id=sales_id,
        )
        
        self.db.add(follow_up)
        
        # Update customer's last contact time
        customer = await self.get_customer(customer_id)
        if customer:
            customer.last_contact_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(follow_up)
        
        return follow_up
    
    async def get_follow_ups(self, customer_id: str, limit: int = 50) -> List[FollowUpRecord]:
        """Get follow-up records for customer.
        
        AC-CUST-002: 跟进历史时间轴
        """
        result = await self.db.execute(
            select(FollowUpRecord)
            .where(FollowUpRecord.customer_id == customer_id)
            .order_by(desc(FollowUpRecord.created_at))
            .limit(limit)
        )
        return list(result.scalars().all())
    
    # === Scoring Operations (Round 4) ===
    
    async def update_customer_score(self, customer_id: str, score: float, tier: str) -> Optional[Customer]:
        """Update customer score and tier.
        
        US-CUST-002: 智能客户分级
        """
        customer = await self.get_customer(customer_id)
        if not customer:
            return None
        
        customer.score = score
        customer.tier = tier
        customer.updated_at = datetime.now(timezone.utc)
        
        await self.db.commit()
        await self.db.refresh(customer)
        
        return customer
