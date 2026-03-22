# Configuration des APIs Social Media

## Reddit API
1. Aller sur https://www.reddit.com/prefs/apps
2. Créer une nouvelle app (script type)
3. Noter client_id et client_secret
4. Ajouter dans .env : `REDDIT_CLIENT_ID` et `REDDIT_CLIENT_SECRET`

## Twitter/X API  
1. Demander accès développeur sur https://developer.twitter.com
2. Créer une app et noter les tokens
3. Ajouter dans .env : `TWITTER_BEARER_TOKEN`

## Configuration complète
Une fois les tokens obtenus, remplacer `veille-ia-simple.py` par `veille-ia-complete.py` dans le cron.

## Comptes Twitter à surveiller (une fois l'API configurée)
- @AnthropicAI (Anthropic/Claude)
- @OpenAI (GPT, ChatGPT) 
- @sama (Sam Altman)
- @ylecun (Yann LeCun)
- @karpathy (Andrej Karpathy)
- @MistralAI
- @GoogleAI

## Subreddits à surveiller (une fois l'API configurée)
- r/MachineLearning
- r/artificial
- r/OpenAI  
- r/ClaudeAI
- r/singularity
- r/LocalLLaMA