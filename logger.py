
import logging

from config import LOG_DIR


# Create logs directory if it does not exist
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Log file location
LOG_FILE = LOG_DIR / "system.log"


# Configure logging
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)

logger = logging.getLogger("DatabaseBackupSystem")


def log_info(message):
    logger.info(message)


def log_error(message):
    logger.error(message)


def log_success(message):
    logger.info("SUCCESS: %s", message)


def log_warning(message):
    logger.warning(message)


if __name__ == "__main__":

    log_info("Logger module started.")
    log_success("Logging system working successfully.")

    print("Logger initialized successfully!")
    print("Log file location:", LOG_FILE)
