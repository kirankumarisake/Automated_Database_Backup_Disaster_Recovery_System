
import sqlite3
from datetime import datetime

from logger import log_info, log_error, log_success
from config import DB_PATH, BACKUP_DIR


def restore_database():

    try:
        log_info("Database restoration process started.")

        # Find all available backup files
        backup_files = sorted(
            BACKUP_DIR.glob("backup_*.db"),
            reverse=True
        )

        if not backup_files:
            print("No backup files found!")
            log_error("Restore failed: No backup files found.")
            return

        print("\nAvailable Backups:")

        for index, file in enumerate(backup_files, start=1):
            print(f"{index}. {file}")

        # Select backup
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

        # Verify selected backup integrity
        backup_connection = sqlite3.connect(selected_backup)

        try:
            result = backup_connection.execute(
                "PRAGMA integrity_check"
            ).fetchone()[0]
        finally:
            backup_connection.close()

        if result != "ok":
            print("Selected backup is corrupted!")
            log_error("Restore stopped: Backup integrity check failed.")
            return

        print("\nSelected backup:", selected_backup)

        # Ask for confirmation
        confirm = input(
            "Are you sure you want to restore? (yes/no): "
        )

        if confirm.lower() != "yes":
            print("Restore cancelled.")
            log_info("Database restoration cancelled.")
            return

        # Create safety backup before restoration
        if DB_PATH.exists():

            BACKUP_DIR.mkdir(parents=True, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            safety_file = (
                BACKUP_DIR / f"pre_restore_{timestamp}.db"
            )

            source = sqlite3.connect(DB_PATH)
            destination = sqlite3.connect(safety_file)

            try:
                source.backup(destination)
            finally:
                destination.close()
                source.close()

            log_success(f"Safety backup created: {safety_file}")

        # Restore selected backup
        source = sqlite3.connect(selected_backup)
        destination = sqlite3.connect(DB_PATH)

        try:
            source.backup(destination)
        finally:
            destination.close()
            source.close()

        print("\nDatabase restored successfully!")
        log_success(f"Database restored from {selected_backup}")

    except Exception as error:
        print("Restore error:", error)
        log_error(f"Database restoration failed: {error}")


if __name__ == "__main__":
    restore_database()
