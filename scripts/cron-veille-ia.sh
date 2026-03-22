#!/bin/bash

# Wrapper pour le cron job de veille IA
# S'assure que l'environnement est correct

export PATH="/usr/local/bin:/usr/bin:/bin:$PATH"
export PYTHONPATH="/usr/local/bin/python3"

WORKSPACE="/Users/macbookpro/.openclaw/workspace"
LOG_FILE="$WORKSPACE/logs/cron-veille-ia.log"

cd "$WORKSPACE"

echo "$(date): Démarrage cron veille IA" >> "$LOG_FILE"

# Exécute le script Python de veille simple (Hacker News + GitHub + traduction)
python3 scripts/veille-ia-simple.py >> "$LOG_FILE" 2>&1

echo "$(date): Fin cron veille IA" >> "$LOG_FILE"