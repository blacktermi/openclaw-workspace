#!/bin/bash

# SETUP TECH LEADERS MONITORING - SOLUTION GRATUITE
# Configuration et activation de la surveillance hybride

set -e

echo "🚀 SETUP TECH LEADERS MONITORING"
echo "=================================="

# Variables
SCRIPT_DIR="/Users/macbookpro/.openclaw/workspace/scripts"
CACHE_DIR="/tmp"
CRON_SCRIPT="$SCRIPT_DIR/tech-leaders-monitor-hybrid.js"

# 1. Vérifier les permissions
echo "🔧 Vérification des permissions..."
chmod +x "$SCRIPT_DIR"/*.js
chmod +x "$SCRIPT_DIR"/*.sh

# 2. Tester le script principal
echo "🧪 Test du monitoring..."
if node "$CRON_SCRIPT"; then
    echo "✅ Script de monitoring fonctionnel"
else
    echo "❌ Erreur dans le script de monitoring"
    exit 1
fi

# 3. Configuration du cron (toutes les 30 minutes)
echo "⏰ Configuration du cron..."
CRON_ENTRY="*/30 * * * * cd $SCRIPT_DIR && node tech-leaders-monitor-hybrid.js >> /tmp/tech-monitoring.log 2>&1"

# Vérifier si le cron existe déjà
if crontab -l 2>/dev/null | grep -F "tech-leaders-monitor-hybrid.js" >/dev/null; then
    echo "⚠️ Cron déjà configuré"
else
    # Ajouter le cron
    (crontab -l 2>/dev/null; echo "$CRON_ENTRY") | crontab -
    echo "✅ Cron configuré: surveillance toutes les 30 minutes"
fi

# 4. Configuration Discord (optionnel)
echo "💬 Configuration Discord..."
if [[ -n "${DISCORD_WEBHOOK_TWITTER:-}" ]]; then
    echo "✅ Webhook Discord configuré"
else
    echo "⚠️ Webhook Discord non configuré (optionnel)"
    echo "   Pour l'activer: export DISCORD_WEBHOOK_TWITTER='your_webhook_url'"
fi

# 5. Créer les fichiers de logs
touch /tmp/tech-monitoring.log
touch /tmp/tech-leaders-monitor.log

# 6. Résumé final
echo ""
echo "📋 CONFIGURATION TERMINÉE !"
echo "=========================="
echo "✅ Script monitoring: $CRON_SCRIPT"
echo "✅ Cron configuré: Surveillance toutes les 30 min"
echo "✅ Cache: $CACHE_DIR/tech-leaders-cache.json"
echo "✅ Logs: /tmp/tech-monitoring.log"
echo ""
echo "🎯 SOURCES SURVEILLÉES:"
echo "🐙 GitHub Activity: Karpathy, Gerganov, Howard"
echo "📰 Blogs: OpenAI, Meta AI, Google AI, Microsoft AI"
echo "🔍 Alternatives: HackerNews AI, ArXiv, The Gradient"
echo ""
echo "📊 MONITORING ACTIF :"
echo "Prochaine exécution dans 30 minutes"
echo "Logs en temps réel: tail -f /tmp/tech-monitoring.log"
echo ""
echo "🎉 SURVEILLANCE TECH LEADERS GRATUITE ACTIVÉE !"