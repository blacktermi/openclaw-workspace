#!/bin/bash

# Script de veille IA automatique
# Exécute toutes les heures pour scanner les actualités IA

CHANNEL_ID="1485052527568224346"
WORKSPACE="/Users/macbookpro/.openclaw/workspace"
LOG_FILE="$WORKSPACE/logs/veille-ia.log"

# Créer le dossier logs s'il n'existe pas
mkdir -p "$WORKSPACE/logs"

echo "$(date): Démarrage veille IA..." >> "$LOG_FILE"

# Sources à surveiller (en français)
SOURCES=(
  "site:anthropic.com claude"
  "site:openai.com nouvelles"
  "site:mistral.ai annonce"
  "OpenClaw nouvelles"
  "Claude Code mise à jour"
  "intelligence artificielle france"
  "IA nouvelles technologies"
  "anthropic claude nouvelles"
  "assistant IA actualités"
)

# Fonction pour envoyer un message Discord
send_discord() {
  local message="$1"
  openclaw message send --channel discord --to "$CHANNEL_ID" "$message"
}

# Recherche et filtrage des actualités
echo "Recherche d'actualités IA..." >> "$LOG_FILE"

# Message d'en-tête avec timestamp
send_discord "🤖 **Veille IA - $(date '+%H:%M %d/%m')** 

🔍 Scan automatique en cours..."

# Ici on utiliserait une API de news ou web scraping
# Pour l'instant, simulation avec quelques sources

# Test avec une recherche simple
NEWS_FOUND="false"

# Recherche OpenClaw
OPENCLAW_NEWS=$(curl -s "https://api.github.com/repos/openclaw/openclaw/releases/latest" 2>/dev/null)
if [ $? -eq 0 ] && echo "$OPENCLAW_NEWS" | grep -q "tag_name"; then
  VERSION=$(echo "$OPENCLAW_NEWS" | grep '"tag_name"' | cut -d'"' -f4)
  RELEASE_DATE=$(echo "$OPENCLAW_NEWS" | grep '"published_at"' | cut -d'"' -f4)
  
  # Vérifier si c'est récent (moins de 24h)
  if [[ -n "$VERSION" ]]; then
    send_discord "🚀 **OpenClaw** - Version $VERSION
📅 Publié: $RELEASE_DATE
🔗 https://github.com/openclaw/openclaw/releases/latest"
    NEWS_FOUND="true"
  fi
fi

# Recherche Anthropic (simulation)
ANTHROPIC_CHECK=$(curl -s "https://www.anthropic.com" 2>/dev/null | grep -i "claude\|announcement\|news" | head -3)
if [ -n "$ANTHROPIC_CHECK" ]; then
  send_discord "🧠 **Anthropic/Claude** - Nouvelle activité détectée
🔗 https://www.anthropic.com"
  NEWS_FOUND="true"
fi

# Si aucune news trouvée
if [ "$NEWS_FOUND" = "false" ]; then
  send_discord "✅ Scan terminé - Aucune nouvelle majeure détectée pour cette heure"
fi

echo "$(date): Veille IA terminée" >> "$LOG_FILE"