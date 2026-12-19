
from database import create_database, display_students
from backup import create_backup
from restore import restore_database
from integrity import verify_backup_integrity
from retention import manage_backups

from logger import log_info, log_error


def main():

    log_info("Database Backup System started.")

    while True:

        print("\n========================================")
        print("       DATABASE BACKUP SYSTEM")
        print("========================================")

        print("1. Create Database")
        print("2. Create Backup")
        print("3. Restore Database")
        print("4. Verify Backup Integrity")
        print("5. Manage Old Backups")
        print("6. Display Student Records")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                print("\nCreating database...")
                create_database()

            elif choice == "2":

                print("\nCreating database backup...")
                create_backup()

            elif choice == "3":

                print("\nRestoring database...")
                restore_database()

            elif choice == "4":

                print("\nVerifying backup integrity...")
                verify_backup_integrity()

            elif choice == "5":

                print("\nManaging old backups...")
                manage_backups()

            elif choice == "6":

                print("\nDisplaying student records...")
                display_students()

            elif choice == "7":

                print("\nThank you for using Database Backup System!")

                log_info("Database Backup System stopped.")

                break

            else:

                print("\nInvalid choice!")
                print("Please enter a number between 1 and 7.")

        except Exception as error:

            print("\nAn error occurred:", error)

            log_error(f"Main application error: {error}")

        if choice != "7":
            input("\nPress Enter to return to the menu...")


if __name__ == "__main__":

    main()
