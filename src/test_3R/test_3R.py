"""Example module for the demo package"""

from .logger_config import logger


def hello_world(message):
    """Example function to say Hello world with a message"""
    logger.debug("This is DEBUG level log message")
    logger.info("This is INFO level log message")
    logger.warning("This is WARN level log message")
    logger.error("This is ERROR level log message")
    return f"Hello world!: {message}"


def addone(number):
    """Return number + 1."""
    if not isinstance(number, int):
        raise TypeError(f"addone expects an int, got {type(number).__name__}")
    return number + 1
