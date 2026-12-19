
import sqlite3
import hashlib

from config import BACKUP_DIR
from logger import log_info, log_error, log_success


def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def verify_backup_integrity():

    try:

        log_info("Backup integrity verification started.")

        backup_files = sorted(
            BACKUP_DIR.glob("backup_*.db"),
            reverse=True
        )

        if not backup_files:
            print("No backup files found!")
            log_error("Integrity verification failed: No backups found.")
            return

        print("\nAvailable Backups:")

        for index, file in enumerate(backup_files, start=1):
            print(f"{index}. {file.name}")

        choice = input("\nSelect backup number: ")

        if not choice.isdigit():
            print("Please enter a valid number.")
            log_error("Invalid backup selection.")
            return

        number = int(choice)

        if number < 1 or number > len(backup_files):
            print("Invalid backup number!")
            log_error("Invalid backup number selected.")
            return

        selected_backup = backup_files[number - 1]

        # Step 1: Check SQLite database integrity
        connection = sqlite3.connect(selected_backup)

        try:
            result = connection.execute(
                "PRAGMA integrity_check"
            ).fetchone()[0]
        finally:
            connection.close()

        if result == "ok":
            print("\nDatabase integrity: PASSED")
            log_success("SQLite integrity check passed.")
        else:
            print("\nDatabase integrity: FAILED")
            print("Details:", result)
            log_error(f"SQLite integrity check failed: {result}")
            return

        # Step 2: Calculate SHA-256 hash
        current_hash = calculate_hash(selected_backup)

        print("\nCalculated SHA-256 hash:")
        print(current_hash)

        # Step 3: Compare with saved hash file
        hash_file = selected_backup.with_suffix(
            selected_backup.suffix + ".sha256"
        )

        if hash_file.exists():

            with open(hash_file, "r") as file:
                saved_hash = file.read().strip()

            if current_hash == saved_hash:
                print("\nSHA-256 verification: PASSED")
                log_success("SHA-256 hash verification passed.")
            else:
                print("\nSHA-256 verification: FAILED")
                log_error("SHA-256 hash mismatch detected.")

        else:
            print("\nSHA-256 verification: No saved hash file found.")
            log_info("No saved SHA-256 hash file available for comparison.")

    except Exception as error:

        print("Integrity verification error:", error)
        log_error(f"Integrity verification failed: {error}")


if __name__ == "__main__":
    verify_backup_integrity()
