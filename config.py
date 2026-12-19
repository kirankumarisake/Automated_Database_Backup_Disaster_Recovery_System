
from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent

# Database configuration
DB_PATH = BASE_DIR / "database.db"

# Backup directory
BACKUP_DIR = BASE_DIR / "backups"

# Log directory
LOG_DIR = BASE_DIR / "logs"

# Backup retention settings
MAX_BACKUPS = 5

# Backup file format
BACKUP_PREFIX = "backup_"
BACKUP_EXTENSION = ".db"

# Hash algorithm
HASH_ALGORITHM = "sha256"
