
import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/studyhub.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger()

logger.info("StudyHub application started")
logger.warning("Warning message")
logger.error("Error message")
