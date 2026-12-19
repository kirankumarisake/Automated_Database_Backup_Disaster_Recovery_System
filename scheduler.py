
from apscheduler.schedulers.blocking import BlockingScheduler

from backup import create_backup
from config import MAX_BACKUPS
from retention import manage_backups
from logger import log_info, log_error


# Create scheduler
scheduler = BlockingScheduler()


def automatic_backup():

    print("\nStarting automatic database backup...")

    try:

        backup_path = create_backup()

        if backup_path is None:
            print("Automatic backup failed!")
            log_error("Scheduled backup failed.")
            return

        print("Automatic backup completed successfully!")
        log_info(f"Scheduled backup created: {backup_path}")

        # Apply backup retention policy
        manage_backups(keep_count=MAX_BACKUPS)

    except Exception as error:

        print("Automatic backup failed:", error)
        log_error(f"Automatic backup failed: {error}")


# Schedule automatic backup every 1 hour
scheduler.add_job(
    automatic_backup,
    trigger="interval",
    hours=1
)


print("Automatic Backup Scheduler Started!")
print("A backup will be created every 1 hour.")
print("Press CTRL + C to stop the scheduler.")

try:

    scheduler.start()

except (KeyboardInterrupt, SystemExit):

    print("\nScheduler stopped.")
    log_info("Automatic backup scheduler stopped.")
