"""
Logger Configuration
Professional logging for the framework
"""

import sys
from loguru import logger
from pathlib import Path

# Create logs directory if it doesn't exist
Path("logs").mkdir(exist_ok=True)

# Remove default logger
logger.remove()

# Add console logger with custom format
logger.add(
    sys.stdout,
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level="INFO",
    colorize=True
)

# Add file logger
logger.add(
    "logs/test_execution.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG",
    rotation="10 MB",
    retention="30 days",
    compression="zip"
)


def log_test_start(test_name):
    """Log test start"""
    logger.info("═" * 60)
    logger.info(f"🧪 TEST START: {test_name}")
    logger.info("═" * 60)


def log_test_end(test_name, status):
    """Log test end"""
    emoji = "✅" if status == "PASSED" else "❌"
    logger.info("─" * 60)
    logger.info(f"{emoji} TEST {status}: {test_name}")
    logger.info("═" * 60)
    logger.info("")


def step(description):
    """Log test step"""
    logger.info(f"   ▶ {description}")


def verify(verification):
    """Log verification"""
    logger.info(f"   ✓ {verification}")


def separator():
    """Log separator"""
    logger.info("═" * 60)


# Export logger functions
__all__ = ['logger', 'log_test_start', 'log_test_end', 'step', 'verify', 'separator']
