# Configuration Discord Webhook pour Tech Leaders Monitoring

## 🎯 Objectif
Recevoir les notifications de la surveillance tech leaders directement dans le canal Discord **#tech-twitter**.

## 📋 Étapes de configuration

### 1. Créer un webhook Discord

1. Aller dans le canal **#tech-twitter** 
2. Clic droit → **Modifier le canal**
3. **Intégrations** → **Webhooks** → **Créer un webhook**
4. Nom : `Tech Leaders Monitor`
5. Avatar : Logo de robot ou tech
6. Copier l'**URL du webhook**

### 2. Configurer la variable d'environnement

```bash
# Méthode 1: Export temporaire (session actuelle)
export DISCORD_WEBHOOK_TWITTER="https://discord.com/api/webhooks/YOUR_WEBHOOK_URL"

# Méthode 2: Permanent dans ~/.zshrc (recommandé)
echo 'export DISCORD_WEBHOOK_TWITTER="https://discord.com/api/webhooks/YOUR_WEBHOOK_URL"' >> ~/.zshrc
source ~/.zshrc
```

### 3. Tester la configuration

```bash
# Vérifier que la variable est configurée
echo $DISCORD_WEBHOOK_TWITTER

# Tester le monitoring avec Discord
cd /Users/macbookpro/.openclaw/workspace/scripts
node tech-leaders-monitor-hybrid.js
```

## 📊 Format des notifications Discord

Chaque notification contiendra :

```
🔬 Andrej Karpathy
🇫🇷 karpathy a poussé une mise à jour vers autoresearch

🇺🇸 karpathy pushed autoresearch

🔗 Lien GitHub
📅 Timestamp
🏷️ Type: github/blog/alternative
```

## 🎨 Personnalisation

### Emojis par source :
- **🔬 Andrej Karpathy** (Ex-OpenAI, Tesla)
- **⚡ Georgi Gerganov** (llama.cpp)
- **🎓 Jeremy Howard** (Fast.AI)
- **🤖 OpenAI Blog** (Annonces officielles)
- **🔍 Google AI Blog** (Recherche)
- **💻 Microsoft AI Blog** (Microsoft Research)
- **🔥 Hacker News AI** (Trending)
- **📄 ArXiv CS.AI** (Papers récents)

### Couleurs par type :
- **GitHub Activity** : Gris foncé (#24292e)
- **Blogs officiels** : Bleu Twitter (#1DA1F2)
- **Sources alternatives** : Vert (#00D4AA)

## 🚨 Sans webhook Discord

Si aucun webhook n'est configuré, les notifications apparaîtront uniquement dans les logs :

```bash
# Voir les notifications en temps réel
tail -f /tmp/tech-monitoring.log
```

## ⚙️ Configuration avancée

### Filtrer par type de notification

Modifier dans `tech-leaders-monitor-hybrid.js` :

```javascript
// Désactiver certains types d'activité GitHub
const skipGitHubTypes = ['push', 'commit']; // Garder seulement releases, issues, PRs

// Filtrer par mots-clés importants
const importantKeywords = ['release', 'AI', 'model', 'training', 'breakthrough'];
```

### Fréquence de monitoring

```bash
# Modifier le cron (actuellement 30 min)
crontab -e

# Exemples d'autres fréquences :
# */15 * * * *    # Toutes les 15 minutes
# 0 */2 * * *     # Toutes les 2 heures
# 0 9,17 * * *    # 9h et 17h seulement
```

## 🔧 Troubleshooting

### Webhook ne fonctionne pas
```bash
# Tester manuellement avec curl
curl -X POST "$DISCORD_WEBHOOK_TWITTER" \
  -H "Content-Type: application/json" \
  -d '{"content": "Test webhook tech leaders monitoring"}'
```

### Trop de notifications
```bash
# Augmenter le délai minimum entre activités
# Dans le script, modifier maxAgeHours de 24 à 6
```

### Pas assez de notifications
```bash
# Vérifier que les sources sont accessibles
node scripts/twitter-alternatives.js
```

## 📈 Monitoring de performance

```bash
# Statistiques du cache
cat /tmp/tech-leaders-cache.json | jq '.items | length'

# Activité par source (dernières 24h)
grep "nouveaux items" /tmp/tech-monitoring.log | tail -20
```