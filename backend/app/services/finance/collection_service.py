"""Collection management service.

GOAL/TRACE: GOAL-FIN-001 | VS-FIN-001
AC-FIN-003, AC-FIN-004
"""
import uuid
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, desc
from sqlalchemy.orm import selectinload

from app.models.order.models import Order, PaymentStatus
from app.models.finance.models import (
    CollectionTask, CollectionReminder, 
    CollectionStatus, CollectionPriority
)


class CollectionService:
    """Service for collection management."""
    
    # Days before due to send reminder
    REMINDER_DAYS_BEFORE = [7, 3, 1]
    
    # Days after due to escalate
    ESCALATION_DAYS = [7, 14, 30]
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_collection_task(
        self,
        order_id: str,
        assigned_to: str,
        priority: str = "medium",
        notes: Optional[str] = None,
    ) -> CollectionTask:
        """Create a new collection task."""
        # Get order info
        result = await self.db.execute(
            select(Order).where(Order.id == order_id)
        )
        order = result.scalar_one_or_none()
        
        if not order:
            raise ValueError(f"Order {order_id} not found")
        
        task = CollectionTask(
            id=str(uuid.uuid4()),
            order_id=order_id,
            customer_id=order.customer_id,
            assigned_to=assigned_to,
            amount_due=order.remaining_amount,
            priority=priority,
            status=CollectionStatus.PENDING.value,
            due_date=datetime.utcnow() + timedelta(days=30),  # Default 30 days
            notes=notes,
        )
        
        self.db.add(task)
        await self.db.commit()
        await self.db.refresh(task)
        
        return task
    
    async def get_collection_tasks(
        self,
        assigned_to: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        overdue_only: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> List[CollectionTask]:
        """Get collection tasks with filters."""
        query = select(CollectionTask).options(selectinload(CollectionTask.customer))
        
        if assigned_to:
            query = query.where(CollectionTask.assigned_to == assigned_to)
        if status:
            query = query.where(CollectionTask.status == status)
        if priority:
            query = query.where(CollectionTask.priority == priority)
        if overdue_only:
            query = query.where(
                and_(
                    CollectionTask.due_date < datetime.utcnow(),
                    CollectionTask.status.notin_([
                        CollectionStatus.COMPLETED.value,
                        CollectionStatus.REFUSED.value,
                    ])
                )
            )
        
        query = query.order_by(desc(CollectionTask.priority), CollectionTask.due_date)
        query = query.offset(offset).limit(limit)
        
        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def update_collection_task(
        self,
        task_id: str,
        status: Optional[str] = None,
        promised_date: Optional[datetime] = None,
        next_follow_up: Optional[datetime] = None,
        notes: Optional[str] = None,
        refusal_reason: Optional[str] = None,
        amount_collected: Optional[float] = None,
    ) -> CollectionTask:
        """Update collection task with follow-up information.
        
        AC-FIN-004: 催收任务跟踪
        """
        result = await self.db.execute(
            select(CollectionTask).where(CollectionTask.id == task_id)
        )
        task = result.scalar_one_or_none()
        
        if not task:
            raise ValueError(f"Collection task {task_id} not found")
        
        if status:
            task.status = status
            if status == CollectionStatus.COMPLETED.value:
                task.completed_at = datetime.utcnow()
            elif status == CollectionStatus.REFUSED.value:
                # Auto-escalate on refusal
                task.priority = CollectionPriority.CRITICAL.value
        
        if promised_date:
            task.promised_date = promised_date
            task.status = CollectionStatus.PROMISED.value
        
        if next_follow_up:
            task.next_follow_up_date = next_follow_up
        
        if notes:
            task.notes = (task.notes or "") + f"\n[{datetime.utcnow().isoformat()}] {notes}"
        
        if refusal_reason:
            task.refusal_reason = refusal_reason
            # Auto-escalate
            await self._escalate_task(task, "customer_refused")
        
        if amount_collected:
            task.amount_collected = amount_collected
            if task.amount_collected >= task.amount_due:
                task.status = CollectionStatus.COMPLETED.value
                task.completed_at = datetime.utcnow()
        
        task.follow_up_count += 1
        task.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(task)
        
        return task
    
    async def _escalate_task(
        self,
        task: CollectionTask,
        reason: str,
        escalate_to: Optional[str] = None,
    ) -> None:
        """Escalate a collection task to supervisor."""
        task.status = CollectionStatus.ESCALATED.value
        task.escalated_to = escalate_to
        task.priority = CollectionPriority.CRITICAL.value
        
        # Create escalation reminder
        await self._create_reminder(
            task_id=task.id,
            user_id=escalate_to or task.assigned_to,  # Fallback
            reminder_type="escalation",
            message=f"催收任务已升级: {reason}. 客户: {task.customer_id}, 金额: {task.amount_due}",
        )
    
    async def _create_reminder(
        self,
        task_id: str,
        user_id: str,
        reminder_type: str,
        message: str,
        days_until_due: Optional[int] = None,
    ) -> CollectionReminder:
        """Create a collection reminder."""
        reminder = CollectionReminder(
            id=str(uuid.uuid4()),
            task_id=task_id,
            user_id=user_id,
            reminder_type=reminder_type,
            days_until_due=days_until_due,
            message=message,
        )
        
        self.db.add(reminder)
        await self.db.commit()
        await self.db.refresh(reminder)
        
        return reminder
    
    async def process_daily_reminders(self) -> Dict[str, Any]:
        """Process daily collection reminders.
        
        AC-FIN-003: 智能回款催收提醒
        """
        now = datetime.utcnow()
        reminders_created = 0
        escalations = 0
        
        # Get all active tasks
        result = await self.db.execute(
            select(CollectionTask).where(
                CollectionTask.status.notin_([
                    CollectionStatus.COMPLETED.value,
                    CollectionStatus.REFUSED.value,
                ])
            )
        )
        tasks = result.scalars().all()
        
        for task in tasks:
            if not task.due_date:
                continue
            
            days_until_due = (task.due_date - now).days
            
            # Pre-due reminders
            if days_until_due > 0 and days_until_due in self.REMINDER_DAYS_BEFORE:
                await self._create_reminder(
                    task_id=task.id,
                    user_id=task.assigned_to,
                    reminder_type="due_soon",
                    days_until_due=days_until_due,
                    message=f"提醒: {task.customer_id} 的账款将于 {days_until_due} 天后到期，请跟进催收",
                )
                reminders_created += 1
            
            # Overdue escalations
            if days_until_due < 0:
                days_overdue = abs(days_until_due)
                
                if days_overdue in self.ESCALATION_DAYS:
                    await self._escalate_task(
                        task=task,
                        reason=f"逾期 {days_overdue} 天未处理",
                    )
                    escalations += 1
                elif days_overdue > 0:
                    # Regular overdue reminder
                    await self._create_reminder(
                        task_id=task.id,
                        user_id=task.assigned_to,
                        reminder_type="overdue",
                        days_until_due=days_until_due,
                        message=f"警告: {task.customer_id} 的账款已逾期 {days_overdue} 天，请立即跟进",
                    )
                    reminders_created += 1
        
        return {
            "processed_at": now.isoformat(),
            "tasks_checked": len(tasks),
            "reminders_created": reminders_created,
            "escalations": escalations,
        }
    
    async def get_user_reminders(
        self,
        user_id: str,
        unread_only: bool = False,
        limit: int = 20,
    ) -> List[CollectionReminder]:
        """Get reminders for a user."""
        query = select(CollectionReminder).where(
            CollectionReminder.user_id == user_id
        )
        
        if unread_only:
            query = query.where(CollectionReminder.is_read == False)
        
        query = query.order_by(desc(CollectionReminder.created_at)).limit(limit)
        
        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def mark_reminder_read(self, reminder_id: str) -> CollectionReminder:
        """Mark a reminder as read."""
        result = await self.db.execute(
            select(CollectionReminder).where(CollectionReminder.id == reminder_id)
        )
        reminder = result.scalar_one_or_none()
        
        if not reminder:
            raise ValueError(f"Reminder {reminder_id} not found")
        
        reminder.is_read = True
        reminder.read_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(reminder)
        
        return reminder
    
    async def get_collection_dashboard(self) -> Dict[str, Any]:
        """Get collection dashboard summary."""
        now = datetime.utcnow()
        
        # Task counts by status
        status_counts = {}
        for status in CollectionStatus:
            result = await self.db.execute(
                select(func.count(CollectionTask.id)).where(
                    CollectionTask.status == status.value
                )
            )
            status_counts[status.value] = result.scalar()
        total_tasks = sum(status_counts.values())
        
        # Overdue tasks
        overdue_result = await self.db.execute(
            select(func.count(CollectionTask.id)).where(
                and_(
                    CollectionTask.due_date < now,
                    CollectionTask.status.notin_([
                        CollectionStatus.COMPLETED.value,
                        CollectionStatus.REFUSED.value,
                    ])
                )
            )
        )
        overdue_count = overdue_result.scalar()
        
        # Total amounts
        amount_result = await self.db.execute(
            select(
                func.sum(CollectionTask.amount_due).label("total_due"),
                func.sum(CollectionTask.amount_collected).label("total_collected"),
            )
        )
        amounts = amount_result.one()
        
        # Pending reminders
        pending_reminders = await self.db.execute(
            select(func.count(CollectionReminder.id)).where(
                CollectionReminder.is_read == False
            )
        )
        
        return {
            "task_summary": status_counts,
            "by_status": status_counts,
            "total_tasks": total_tasks,
            "overdue_tasks": overdue_count,
            "total_due": round(amounts.total_due or 0, 2),
            "total_collected": round(amounts.total_collected or 0, 2),
            "collection_rate": round(
                (amounts.total_collected or 0) / (amounts.total_due or 1) * 100, 2
            ),
            "pending_reminders": pending_reminders.scalar(),
            "as_of": now.isoformat(),
        }
