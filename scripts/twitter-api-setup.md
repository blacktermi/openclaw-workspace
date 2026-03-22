# 🐦 Configuration API Twitter/X - Guide Complet

## 📝 Étapes de configuration

### 1. Créer un compte développeur Twitter/X
🔗 **Lien :** https://developer.twitter.com/en/portal/dashboard

**Processus :**
- Se connecter avec ton compte Twitter
- Demander un accès développeur (gratuit pour usage basique)
- Expliquer le use case : "Monitoring tech influencers for news aggregation"
- Attendre l'approbation (généralement 1-24h)

### 2. Créer une App Twitter
- Aller dans le dashboard développeur
- Cliquer "Create App"
- Nom de l'app : "VeilleIA-AkilionBot"
- Description : "AI news monitoring and translation bot"

### 3. Obtenir les tokens
**Dans les paramètres de l'app, récupérer :**
- Bearer Token (v2 API)
- API Key & Secret (v1.1 API)  
- Access Token & Secret

### 4. Configuration dans le workspace

Créer ou modifier le fichier `.env` :

```bash
# Twitter API Configuration
TWITTER_BEARER_TOKEN=ton_bearer_token_ici
TWITTER_API_KEY=ton_api_key_ici  
TWITTER_API_SECRET=ton_api_secret_ici
TWITTER_ACCESS_TOKEN=ton_access_token_ici
TWITTER_ACCESS_SECRET=ton_access_secret_ici
```

### 5. Test de configuration

```bash
# Test simple de l'API
python3 scripts/twitter-vip-monitor.py
```

## 🔥 Comptes VIP configurés (25 leaders)

### 🤖 IA & OpenAI
- **@sama** - Sam Altman (OpenAI CEO)
- **@gdb** - Greg Brockman (OpenAI CTO)  
- **@ilyasut** - Ilya Sutskever (Safe Superintelligence)
- **@karpathy** - Andrej Karpathy (ex-OpenAI/Tesla)
- **@OpenAI** - OpenAI (officiel)

### 🧠 Anthropic & Claude
- **@darioamodei** - Dario Amodei (Anthropic CEO)
- **@daniela_amodei** - Daniela Amodei (Anthropic President)
- **@AnthropicAI** - Anthropic (officiel)

### 🔬 Research & Meta
- **@ylecun** - Yann LeCun (Meta AI Chief)
- **@fchollet** - François Chollet (Google/Keras)
- **@demishassabis** - Demis Hassabis (DeepMind CEO)
- **@JeffDean** - Jeff Dean (Google AI)
- **@GoogleAI** - Google AI (officiel)

### 💼 Tech CEOs
- **@elonmusk** - Elon Musk
- **@sundarpichai** - Sundar Pichai (Google CEO)
- **@satyanadella** - Satya Nadella (Microsoft CEO)
- **@JenHsunHuang** - Jensen Huang (NVIDIA CEO)

### 🇪🇺 European AI
- **@arthurmensch** - Arthur Mensch (Mistral AI CEO)
- **@MistralAI** - Mistral AI (officiel)
- **@clem** - Clément Delangue (Hugging Face CEO)
- **@huggingface** - Hugging Face (officiel)

### 💰 Investors & Thought Leaders  
- **@pmarca** - Marc Andreessen (a16z)
- **@elad** - Elad Gil (investor)
- **@balajis** - Balaji Srinivasan
- **@emollick** - Ethan Mollick (AI research)

## ⚡ Fonctionnalités du système

✅ **Traduction automatique** - Tous les tweets en français  
✅ **Surveillance temps réel** - Nouveaux tweets toutes les 30min  
✅ **Cache intelligent** - Évite les doublons  
✅ **Format Discord optimisé** - Texte original + traduction  
✅ **Links préservés** - Liens vers les tweets originaux  
✅ **Rate limiting** - Respecte les limites de l'API Twitter  

## 🚀 Une fois configuré

Le système surveillera automatiquement :
- **Nouveaux tweets** de tous les VIPs
- **Traduction en français** automatique
- **Publication sur Discord** dans #🐦┃tech-twitter
- **Fréquence** : Toutes les 30 minutes

---
*Configuration par Akilion 🦁 - Tribal Enterprises*