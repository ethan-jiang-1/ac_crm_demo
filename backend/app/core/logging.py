"""Logging configuration.

TRACE: STRUCT-001, AICTXT-001
SUBPLAN: WS00_INFRASTRUCTURE / WS01_AUTH
"""
import logging
import os
from datetime import datetime

from app.core.config import settings


def setup_logging():
    """Setup application logging."""
    # Create logs directory
    log_dir = settings.LOG_DIR
    os.makedirs(log_dir, exist_ok=True)
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # File handler for all logs
    log_file = os.path.join(log_dir, f"app_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)
    
    # File handler for auth logs (security audit)
    auth_log_file = os.path.join(log_dir, f"auth_{datetime.now().strftime('%Y%m%d')}.log")
    auth_handler = logging.FileHandler(auth_log_file)
    auth_handler.setLevel(logging.INFO)
    auth_handler.setFormatter(formatter)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG if settings.DEBUG else logging.INFO)
    console_handler.setFormatter(formatter)
    
    # Setup root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG if settings.DEBUG else logging.INFO)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)
    
    # Setup auth logger
    auth_logger = logging.getLogger("auth")
    auth_logger.setLevel(logging.INFO)
    auth_logger.addHandler(auth_handler)
    
    return root_logger, auth_logger


# Create loggers
logger = logging.getLogger(__name__)
auth_logger = logging.getLogger("auth")
