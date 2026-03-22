#!/bin/bash

# Wrapper pour le cron job de monitoring Twitter VIP

export PATH="/usr/local/bin:/usr/bin:/bin:$PATH"
export PYTHONPATH="/usr/local/bin/python3"

WORKSPACE="/Users/macbookpro/.openclaw/workspace"
LOG_FILE="$WORKSPACE/logs/cron-twitter-vip.log"

cd "$WORKSPACE"

echo "$(date): Démarrage cron Twitter VIP" >> "$LOG_FILE"

# Exécute le script Python de monitoring Twitter VIP avec Bearer Token seulement
python3 scripts/twitter-vip-bearer.py >> "$LOG_FILE" 2>&1

echo "$(date): Fin cron Twitter VIP" >> "$LOG_FILE"