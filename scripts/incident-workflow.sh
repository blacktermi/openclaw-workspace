#!/bin/bash
# =============================================================
# Tribal Lab - Workflow Incident → GitHub  
# Automatise la documentation et le push des incidents
# =============================================================

set -euo pipefail

# Configuration
INCIDENT_DIR="incidents"
REPO_PATH="/var/www/tribal-lab"
GITHUB_REPO="tribal-lab"  # À ajuster selon le vrai repo

# Vérifier arguments
if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <incident-title> <criticality>"
    echo "Criticality: CRITIQUE|ELEVEE|MOYENNE|FAIBLE"
    exit 1
fi

INCIDENT_TITLE="$1"
CRITICALITY="$2"
DATE=$(date +%Y-%m-%d)
INCIDENT_ID="INCIDENT-${DATE}-$(date +%H%M%S)"
INCIDENT_FILE="${INCIDENT_DIR}/${INCIDENT_ID}.md"

echo "🚨 Création incident: ${INCIDENT_ID}"

# Créer dossier incidents si nécessaire
mkdir -p "$INCIDENT_DIR"

# Générer fichier incident depuis template
sed -e "s/{DATE}/${DATE}/g" \
    -e "s/{AGENT_NAME}/$(whoami)/g" \
    -e "s/{YYYY-MM-DD}/${DATE}/g" \
    -e "s/{COUNTER}/$(date +%H%M%S)/g" \
    -e "s/Titre descriptif/${INCIDENT_TITLE}/g" \
    -e "s/CRITIQUE\/ÉLEVÉE\/MOYENNE\/FAIBLE/${CRITICALITY}/g" \
    INCIDENT_TEMPLATE.md > "$INCIDENT_FILE"

echo "📝 Fichier créé: $INCIDENT_FILE"

# Ouvrir dans l'éditeur pour complétion
if command -v code &> /dev/null; then
    code "$INCIDENT_FILE"
elif command -v nano &> /dev/null; then
    nano "$INCIDENT_FILE" 
else
    echo "⚠️  Éditeur non trouvé - éditer manuellement: $INCIDENT_FILE"
fi

echo "✅ Incident documenté. Prochaines étapes:"
echo "1. Compléter les détails dans: $INCIDENT_FILE"
echo "2. Exécuter: ./scripts/push-incident.sh $INCIDENT_ID"