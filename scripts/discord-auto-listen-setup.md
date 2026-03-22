# SETUP DISCORD AUTO-LISTEN

## Objectif
Configurer des channels Discord où Akilion répond automatiquement sans @mention

## Channels cibles pour auto-listen
- #💬┃chat-akilion (conversation libre)
- #⚡┃quick-commands (commandes rapides)  
- #🤖┃ai-studio (discussions IA)
- #🌅┃daily-standup (standup quotidien)

## Configuration OpenClaw

### Méthode 1 - Config globale Discord
```bash
# Activer l'écoute automatique pour Discord
openclaw config set discord.alwaysListen true

# Ou seulement pour des channels spécifiques
openclaw config set discord.autoListenChannels ["1485034396762378494","1485034490924499178"]
```

### Méthode 2 - Config par channel
```bash
# Daily standup (toujours écouter)
openclaw config set discord.channels.1485034396762378494.alwaysListen true

# General dev (toujours écouter)  
openclaw config set discord.channels.1485034490924499178.alwaysListen true

# AI Studio vocal (toujours écouter)
openclaw config set discord.channels.1485036024018243614.alwaysListen true
```

### Méthode 3 - Keywords triggers
```bash
# Répondre sur keywords sans mention
openclaw config set discord.keywords ["akilion","hey","help","status","rapport","urgent"]
```

## Channel IDs
- #🌅┃daily-standup: 1485034396762378494
- #⌨️┃general-dev: 1485034490924499178  
- #🤖┃AI Studio: 1485036024018243614

## Restart nécessaire
```bash
openclaw gateway restart
```