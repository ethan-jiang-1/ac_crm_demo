"""Frontend log ingestion endpoint.

TRACE: FE-ERR-001
"""

from typing import Optional, Literal
import logging

from fastapi import APIRouter, Request, Response
from pydantic import BaseModel, Field, ConfigDict

logger = logging.getLogger("crm.frontend")

router = APIRouter(prefix="/api/v1/logs", tags=["Frontend Logs"])


class FrontendLogEntry(BaseModel):
    """Single frontend log entry."""

    model_config = ConfigDict(extra="ignore")

    timestamp: str = Field(..., max_length=40)
    level: Literal["warn", "error"]
    component: str = Field(..., max_length=100)
    message: str = Field(..., max_length=2000)
    request_id: Optional[str] = Field(None, max_length=200)
    url: Optional[str] = Field(None, max_length=500)
    user_agent: Optional[str] = Field(None, max_length=500)
    user_id: Optional[str] = Field(None, max_length=200)
    error_name: Optional[str] = Field(None, max_length=200)
    error_message: Optional[str] = Field(None, max_length=2000)
    error_stack: Optional[str] = Field(None, max_length=5000)


class FrontendLogBatch(BaseModel):
    """Batch upload for frontend logs."""

    model_config = ConfigDict(extra="ignore")

    logs: list[FrontendLogEntry] = Field(default_factory=list, max_length=20)


@router.post("/frontend", status_code=204)
async def receive_frontend_logs(batch: FrontendLogBatch, request: Request) -> Response:
    """Receive frontend log batches and write to frontend log file."""
    client_ip = (
        request.headers.get("x-forwarded-for")
        or request.headers.get("x-real-ip")
        or getattr(request.client, "host", "unknown")
    )

    for entry in batch.logs:
        log_level = logging.WARNING if entry.level == "warn" else logging.ERROR
        parts = [
            f"[{entry.request_id or '-'}]",
            f"[{client_ip}]",
            f"[{entry.component}]",
            entry.message,
        ]

        if entry.url:
            parts.append(f"| page={entry.url}")
        if entry.user_id:
            parts.append(f"| user={entry.user_id}")
        if entry.error_name:
            parts.append(f"| {entry.error_name}: {entry.error_message or ''}")

        logger.log(log_level, " ".join(parts))

        if entry.error_stack and log_level >= logging.ERROR:
            logger.error(f"[{entry.request_id or '-'}] Stack:\n{entry.error_stack}")

    return Response(status_code=204)
