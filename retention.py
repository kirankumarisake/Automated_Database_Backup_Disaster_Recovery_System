
from config import BACKUP_DIR, MAX_BACKUPS
from logger import log_info, log_error, log_success


def manage_backups(keep_count=MAX_BACKUPS):

    try:

        # Find all database backup files
        backup_files = sorted(
            BACKUP_DIR.glob("backup_*.db"),
            reverse=True
        )

        print("\nTotal backup files:", len(backup_files))

        if len(backup_files) <= keep_count:
            print("No old backups need deletion.")
            log_info("Backup retention checked. No deletion required.")
            return

        # Identify old backups
        old_backups = backup_files[keep_count:]

        print("\nOld backups to be deleted:")

        for file in old_backups:
            print(file.name)

        # Ask for confirmation
        confirm = input(
            "\nDelete these old backups? (yes/no): "
        )

        if confirm.lower() != "yes":
            print("Deletion cancelled.")
            log_info("Backup retention deletion cancelled.")
            return

        # Delete old backup files and associated hash files
        for file in old_backups:

            file.unlink()

            hash_file = file.with_suffix(
                file.suffix + ".sha256"
            )

            if hash_file.exists():
                hash_file.unlink()

            print("Deleted:", file.name)
            log_success(f"Old backup deleted: {file}")

        print("\nBackup retention completed successfully!")

    except Exception as error:

        print("Retention error:", error)
        log_error(f"Backup retention failed: {error}")


if __name__ == "__main__":
    manage_backups()
