#!/bin/bash
# =============================================================
# Tribal Lab - Push Incident vers GitHub
# Crée issue GitHub + commit + push  
# =============================================================

set -euo pipefail

if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <incident-id>"
    echo "Exemple: $0 INCIDENT-2026-03-22-213045"
    exit 1
fi

INCIDENT_ID="$1"
INCIDENT_FILE="incidents/${INCIDENT_ID}.md"

# Vérifier que le fichier existe
if [ ! -f "$INCIDENT_FILE" ]; then
    echo "❌ Fichier incident non trouvé: $INCIDENT_FILE"
    exit 1
fi

echo "🚀 Push incident vers GitHub: $INCIDENT_ID"

# 1. Git add + commit
git add "$INCIDENT_FILE"
git add "scripts/"  # Au cas où il y aurait des scripts modifiés
git commit -m "📋 [INCIDENT] $INCIDENT_ID

- Documentation complète incident
- Actions correctives appliquées  
- Prévention récurrence mise en place

Resolves: #incident-$(echo $INCIDENT_ID | tr '[:upper:]' '[:lower:]')"

# 2. Push vers GitHub
echo "📤 Push vers GitHub..."
git push origin main

# 3. Créer GitHub issue si gh CLI disponible
if command -v gh &> /dev/null; then
    echo "🐙 Création GitHub issue..."
    
    ISSUE_TITLE="[INCIDENT] $(grep "^# \[INCIDENT" "$INCIDENT_FILE" | sed 's/# \[INCIDENT-[^]]*\] //')"
    ISSUE_BODY="$(cat "$INCIDENT_FILE")"
    
    gh issue create \
        --title "$ISSUE_TITLE" \
        --body "$ISSUE_BODY" \
        --label "incident,documentation" \
        --assignee @me
        
    echo "✅ GitHub issue créée"
else
    echo "⚠️  GitHub CLI non disponible - créer issue manuellement"
fi

echo "🎯 Incident documentation complete:"
echo "   📁 Fichier: $INCIDENT_FILE"  
echo "   🔗 Commit: $(git rev-parse HEAD | head -c 8)"
echo "   📤 Pushed to GitHub"