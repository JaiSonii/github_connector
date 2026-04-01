from loguru import logger
import sys

def setup_logger():
    logger.remove()
    logger.add(sys.stderr, level="INFO")
    logger.add("logs/file_{time}.log", rotation="500 MB", level="DEBUG")
    logger.info("Logger setup complete")