#!/bin/bash

# Test manuel de la veille IA

CHANNEL_ID="1485052527568224346"

echo "🧪 Test du système de veille IA..."

# Test d'envoi direct via OpenClaw CLI  
openclaw message send --channel discord --target "$CHANNEL_ID" --message "🧪 **Test veille IA** - $(date '+%H:%M %d/%m') - Vérification du système automatique..."

echo "Message de test envoyé ✅"