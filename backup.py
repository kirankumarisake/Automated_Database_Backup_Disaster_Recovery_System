
import sqlite3
import hashlib
from datetime import datetime

from config import DB_PATH, BACKUP_DIR
from logger import log_info, log_error, log_success


def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def create_backup():

    backup_path = None

    try:

        # Check whether original database exists
        if not DB_PATH.exists():

            print("Error: Original database not found!")
            log_error("Backup failed: Original database not found.")
            return None

        # Create backup directory if necessary
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)

        # Generate timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        backup_path = BACKUP_DIR / f"backup_{timestamp}.db"

        # Connect to original database
        source = sqlite3.connect(DB_PATH)
        destination = sqlite3.connect(backup_path)

        try:
            source.backup(destination)
        finally:
            destination.close()
            source.close()

        # Verify backup integrity
        connection = sqlite3.connect(backup_path)

        try:
            result = connection.execute(
                "PRAGMA integrity_check"
            ).fetchone()[0]
        finally:
            connection.close()

        if result != "ok":

            print("Backup integrity check failed!")
            log_error("Backup integrity check failed.")

            backup_path.unlink(missing_ok=True)
            return None

        # Generate SHA-256 hash
        file_hash = calculate_hash(backup_path)

        hash_file = backup_path.with_suffix(
            backup_path.suffix + ".sha256"
        )

        with open(hash_file, "w") as file:
            file.write(file_hash)

        print("\nBackup created successfully!")
        print("Backup location:", backup_path)
        print("Backup integrity verification successful!")
        print("SHA-256 hash generated successfully!")

        log_success(f"Backup created: {backup_path}")

        return backup_path

    except Exception as error:

        print("Backup failed:", error)
        log_error(f"Backup failed: {error}")

        if backup_path is not None:
            backup_path.unlink(missing_ok=True)

            hash_file = backup_path.with_suffix(
                backup_path.suffix + ".sha256"
            )
            hash_file.unlink(missing_ok=True)

        return None


if __name__ == "__main__":
    create_backup()
