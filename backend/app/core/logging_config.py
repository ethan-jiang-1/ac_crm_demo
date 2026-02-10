"""
Logging configuration for CRM backend.

Logs are written to both console and files in the logs/ directory.
"""

import os
import logging
import logging.handlers
from pathlib import Path

# Get project root (parent of backend directory)
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
LOGS_DIR = PROJECT_ROOT / "logs"

# Ensure logs directory exists
LOGS_DIR.mkdir(exist_ok=True)

# Log file paths
API_LOG_FILE = LOGS_DIR / "api.log"
ERROR_LOG_FILE = LOGS_DIR / "error.log"
DB_LOG_FILE = LOGS_DIR / "database.log"
FRONTEND_LOG_FILE = LOGS_DIR / "frontend.log"


def setup_logging():
    """Configure logging for the application."""
    
    # Root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_format = logging.Formatter(
        '%(asctime)s [%(levelname)s] %(name)s: %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(console_format)
    root_logger.addHandler(console_handler)
    
    # API log file handler (rotating)
    api_handler = logging.handlers.RotatingFileHandler(
        API_LOG_FILE,
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5,
        encoding='utf-8'
    )
    api_handler.setLevel(logging.DEBUG)
    api_format = logging.Formatter(
        '%(asctime)s [%(levelname)s] [%(name)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    api_handler.setFormatter(api_format)
    
    # Error log file handler
    error_handler = logging.handlers.RotatingFileHandler(
        ERROR_LOG_FILE,
        maxBytes=10*1024*1024,
        backupCount=5,
        encoding='utf-8'
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(api_format)
    
    # API logger
    api_logger = logging.getLogger("crm.api")
    api_logger.setLevel(logging.DEBUG)
    api_logger.addHandler(api_handler)
    api_logger.addHandler(error_handler)

    # Frontend log file handler (rotating)
    frontend_handler = logging.handlers.RotatingFileHandler(
        FRONTEND_LOG_FILE,
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5,
        encoding='utf-8'
    )
    frontend_handler.setLevel(logging.DEBUG)
    frontend_handler.setFormatter(api_format)

    # Frontend logger
    frontend_logger = logging.getLogger("crm.frontend")
    frontend_logger.setLevel(logging.DEBUG)
    frontend_logger.addHandler(frontend_handler)
    frontend_logger.addHandler(error_handler)
    
    # Database logger
    db_handler = logging.handlers.RotatingFileHandler(
        DB_LOG_FILE,
        maxBytes=10*1024*1024,
        backupCount=3,
        encoding='utf-8'
    )
    db_handler.setLevel(logging.DEBUG)
    db_format = logging.Formatter(
        '%(asctime)s [DB] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    db_handler.setFormatter(db_format)
    
    db_logger = logging.getLogger("crm.db")
    db_logger.setLevel(logging.DEBUG)
    db_logger.addHandler(db_handler)
    
    # Startup message
    api_logger.info("=" * 60)
    api_logger.info("Logging system initialized")
    api_logger.info(f"Logs directory: {LOGS_DIR}")
    api_logger.info(f"API log: {API_LOG_FILE}")
    api_logger.info(f"Error log: {ERROR_LOG_FILE}")
    api_logger.info(f"DB log: {DB_LOG_FILE}")
    api_logger.info(f"Frontend log: {FRONTEND_LOG_FILE}")
    api_logger.info("=" * 60)
    
    return api_logger


# Global logger instance
logger = None

def get_logger():
    """Get the configured logger."""
    global logger
    if logger is None:
        logger = setup_logging()
    return logger
