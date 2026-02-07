"""
Enhanced FastAPI Logging Middleware

Provides detailed logging of all API requests and responses, including:
- Request body (truncated if too large)
- Error stack traces
- Timing information
- Request/response pairing via request ID
"""

import json
import time
import uuid
import logging
import traceback
from typing import Optional, Dict, Any

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

# Use the configured CRM API logger if available, otherwise fallback
logger = logging.getLogger("crm.api")
if not logger.handlers:
    logger = logging.getLogger(__name__)

# Sensitive fields to redact
SENSITIVE_FIELDS = {
    'password', 'token', 'secret', 'authorization', 
    'access_token', 'refresh_token', 'api_key'
}

MAX_BODY_SIZE = 5000  # Max characters to log


def sanitize_dict(d: Any) -> Any:
    """Redact sensitive fields from dictionary."""
    if not isinstance(d, dict):
        return d
    
    result = {}
    for key, value in d.items():
        key_lower = str(key).lower()
        if any(sensitive in key_lower for sensitive in SENSITIVE_FIELDS):
            result[key] = "***REDACTED***"
        elif isinstance(value, dict):
            result[key] = sanitize_dict(value)
        elif isinstance(value, list):
            result[key] = [sanitize_dict(item) if isinstance(item, dict) else item 
                          for item in value]
        else:
            result[key] = value
    return result


def truncate_body(body: Any, max_size: int = MAX_BODY_SIZE) -> Any:
    """Truncate large bodies."""
    if body is None:
        return None
    
    if isinstance(body, (dict, list)):
        body_str = json.dumps(body, ensure_ascii=False, default=str)
        if len(body_str) > max_size:
            return body_str[:max_size] + f"... [truncated {len(body_str) - max_size} chars]"
        return body
    
    body_str = str(body)
    if len(body_str) > max_size:
        return body_str[:max_size] + f"... [truncated {len(body_str) - max_size} chars]"
    return body


class EnhancedLoggingMiddleware(BaseHTTPMiddleware):
    """Enhanced logging middleware with detailed request/response logging."""
    
    async def dispatch(self, request: Request, call_next) -> Response:
        # Generate unique request ID
        request_id = request.headers.get('x-request-id') or str(uuid.uuid4())[:8]
        request.state.request_id = request_id
        
        start_time = time.time()
        
        # Extract client info
        client_ip = request.headers.get('x-forwarded-for') or \
                    request.headers.get('x-real-ip') or \
                    getattr(request.client, 'host', 'unknown')
        
        user_agent = request.headers.get('user-agent', '-')
        
        # Log request start
        logger.info(
            f"[{request_id}] → {request.method} {request.url.path} "
            f"from {client_ip}"
        )
        
        # Log query params if present
        if request.query_params:
            logger.debug(f"[{request_id}] Query params: {dict(request.query_params)}")
        
        # Capture request body for POST/PUT/PATCH
        request_body = None
        content_type = request.headers.get('content-type', '')
        
        if request.method in ['POST', 'PUT', 'PATCH'] and 'application/json' in content_type:
            try:
                body_bytes = await request.body()
                if body_bytes:
                    request_body = json.loads(body_bytes.decode())
                    sanitized = sanitize_dict(request_body)
                    logger.debug(f"[{request_id}] Request body: {truncate_body(sanitized, 2000)}")
                    
                    # Restore body for downstream handlers
                    async def receive_with_body():
                        return {"type": "http.request", "body": body_bytes}
                    request._receive = receive_with_body
            except Exception as e:
                logger.debug(f"[{request_id}] Could not parse request body: {e}")
        
        # Process request
        try:
            response = await call_next(request)
            process_time = (time.time() - start_time) * 1000
            
            # Format status code with color
            status = response.status_code
            if status < 300:
                status_str = f"\x1b[32m{status}\x1b[0m"  # Green
            elif status < 400:
                status_str = f"\x1b[33m{status}\x1b[0m"  # Yellow
            else:
                status_str = f"\x1b[31m{status}\x1b[0m"  # Red
            
            # Log response
            logger.info(
                f"[{request_id}] ← {status_str} {response.status_code} | "
                f"{process_time:.1f}ms | {request.method} {request.url.path}"
            )
            
            # Add headers for debugging
            response.headers['X-Response-Time'] = f"{process_time:.1f}ms"
            response.headers['X-Request-ID'] = request_id
            
            return response
            
        except Exception as exc:
            process_time = (time.time() - start_time) * 1000
            logger.error(
                f"[{request_id}] ✗ {exc.__class__.__name__}: {str(exc)} | "
                f"{process_time:.1f}ms | {request.method} {request.url.path}"
            )
            logger.error(f"[{request_id}] Stack trace:\n{traceback.format_exc()}")
            raise
