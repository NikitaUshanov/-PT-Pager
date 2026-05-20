import sys

from loguru import logger


logger.remove()

logger.add(
    sys.stdout,
    serialize=True,
    level="INFO",
)

__all__ = ["logger"]