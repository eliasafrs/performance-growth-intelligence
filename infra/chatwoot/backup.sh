#!/usr/bin/env bash
# Backup diário do banco do Chatwoot (cron: 0 4 * * * /opt/chatwoot/backup.sh). Guarda 14 dias.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p backups
docker compose exec -T postgres pg_dump -U postgres chatwoot | gzip > "backups/chatwoot-$(date +%F).sql.gz"
find backups -name 'chatwoot-*.sql.gz' -mtime +14 -delete
