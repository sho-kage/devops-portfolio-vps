#!/bin/bash
BACKUP_DIR="$(cd "$(dirname "$0")" && pwd)/backups"
DATE=$(date +%Y-%m-%d_%H-%M-%S)
docker exec portfolio_db pg_dump -U app_user app_db | gzip > "$BACKUP_DIR/db_backup_$DATE.sql.gz"
find "$BACKUP_DIR" -type f -name "*.sql.gz" -mtime +7 -delete
echo "Backup created: db_backup_$DATE.sql.gz"
