"""FastAPI application entry point."""
# TRACE: STRUCT-001, AICTXT-001
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

# Initialize logging FIRST before any other imports
from app.core.logging_config import setup_logging
setup_logging()

from app.middleware.logging import EnhancedLoggingMiddleware
from app.auth import routes as auth_routes
from app.api import routes as api_routes
from app.api.v1 import customer as customer_routes
from app.api.v1 import product as product_routes
from app.api.v1 import quoting as quoting_routes
from app.api.v1 import order as order_routes
from app.api.v1 import analytics as analytics_routes
from app.api.v1 import finance as finance_routes
from app.api.v1 import risk as risk_routes
from app.api.v1 import opportunity as opportunity_routes
from app.api.v1 import funnel as funnel_routes
from app.api.v1 import frontend_logs as frontend_log_routes
from app.integration import routes as integration_routes

app = FastAPI(
    title="CRM API",
    description="Intelligent CRM Management System API",
    version="0.1.0",
    debug=settings.DEBUG,
)

# Request logging middleware (must be first)
app.add_middleware(EnhancedLoggingMiddleware)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.DEBUG else ["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": "0.1.0",
        "environment": settings.ENV,
    }


@app.get("/api/v1/health", tags=["Health"])
async def api_health_check():
    """Health check endpoint (API base)."""
    return await health_check()


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint."""
    return {"message": "CRM API", "docs": "/docs"}


# Register routers
app.include_router(auth_routes.router)
app.include_router(api_routes.router)
app.include_router(customer_routes.router)
app.include_router(product_routes.router)
app.include_router(quoting_routes.router)
app.include_router(order_routes.router)
app.include_router(analytics_routes.router)
app.include_router(finance_routes.router)
app.include_router(risk_routes.router)
app.include_router(opportunity_routes.router)
app.include_router(funnel_routes.router)
app.include_router(frontend_log_routes.router)
app.include_router(integration_routes.router)
