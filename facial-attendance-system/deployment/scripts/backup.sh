#!/bin/bash

# Backup script for the Facial Authenticated Attendance System database

# Set the backup directory
BACKUP_DIR="./backups"

# Create backup directory if it doesn't exist
mkdir -p $BACKUP_DIR

# Set the current date and time for the backup filename
CURRENT_DATE=$(date +"%Y%m%d_%H%M%S")

# Database credentials
DB_USER="your_db_user"
DB_PASSWORD="your_db_password"
DB_NAME="your_db_name"

# Backup command
pg_dump -U $DB_USER -W $DB_PASSWORD $DB_NAME > $BACKUP_DIR/db_backup_$CURRENT_DATE.sql

# Check if the backup was successful
if [ $? -eq 0 ]; then
  echo "Database backup successful: $BACKUP_DIR/db_backup_$CURRENT_DATE.sql"
else
  echo "Database backup failed!"
fi