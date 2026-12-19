
# Automated Database Backup, Integrity Verification & Disaster Recovery Management System Using Python

## Project Description

This project is a Python-based application that automates database backup, verifies backup integrity, and supports database restoration.

It uses SQLite for database management and Python for backup automation, integrity checking, and disaster recovery.

## Features

- Create SQLite databases.
- Generate timestamp-based database backups.
- Verify database backup integrity.
- Generate and verify SHA-256 hashes.
- Restore databases from existing backups.
- Create safety backups before restoration.
- Manage old backups using retention policies.
- Schedule automatic database backups.
- Maintain application logs.

## Technologies Used

- Python 3
- SQLite
- APScheduler
- SHA-256
- Logging
- VS Code

## Project Structure

```text
project/
├── main.py
├── database.py
├── backup.py
├── restore.py
├── integrity.py
├── retention.py
├── scheduler.py
├── logger.py
├── config.py
├── requirements.txt
├── database.db
├── backups/
├── logs/
├── tests/
└── .gitignore
```

## Installation

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```powershell
venv\Scripts\Activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Run the main application:

```bash
python main.py
```

## Automatic Backup Scheduler

Run the scheduler separately:

```bash
python scheduler.py
```

The scheduler automatically creates backups at the configured interval.

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Backup Storage

All database backups are stored in the `backups/` directory.

Application logs are stored in the `logs/` directory.

## Project Objective

The main objective is to reduce manual database backup work, detect backup corruption, and support database recovery when needed.

## Author

Kiran Kumari

B.Tech – Computer Science and Engineering
