# Skill: WhatsApp Manager — Multi-Compte & Auto-Reply

## Architecture

```
WhatsAppManager/
  main.js           → Electron main, IPC, OpenRouter AI, tray
  app.js            → Renderer (62KB), UI, tabs, regles auto-reply
  wa-preload.js     → WebView injection, DOM scraping
  sync-server.js    → Express sync API multi-workstation (:3200)
  index.html        → UI markup
  styles.css        → Dark theme
  package.json
```

## Multi-Compte via WebViews

Chaque compte WhatsApp = 1 WebView isole:
```javascript
const webview = document.createElement('webview');
webview.src = 'https://web.whatsapp.com';
webview.setAttribute('partition', `persist:wa-${accountId}`);
webview.setAttribute('preload', path.join(__dirname, 'wa-preload.js'));
// partition isole les sessions (QR code independant par compte)
```

## DOM Scraping (wa-preload.js)

### Selecteurs Critiques (fragiles — WhatsApp peut changer)
```javascript
// Messages entrants
const messages = document.querySelectorAll('.message-in div.copyable-text');

// Champ de saisie
const input = document.querySelector('div[contenteditable="true"][data-tab="10"]');

// Bouton envoi
const sendBtn = document.querySelector('[data-icon="send"]');

// Liste conversations
const chats = document.querySelectorAll('[data-testid="cell-frame-container"]');

// Nom du contact actif
const contactName = document.querySelector('header span[title]');

// Derniere heure message
const timestamp = document.querySelector('.message-in .copyable-text [data-pre-plain-text]');
```

### Injection de Texte
```javascript
// Simuler frappe humaine dans le champ WhatsApp
function typeMessage(text) {
  const input = document.querySelector('div[contenteditable="true"][data-tab="10"]');
  input.focus();
  document.execCommand('insertText', false, text);
  // Attendre puis cliquer envoi
  setTimeout(() => {
    const sendBtn = document.querySelector('[data-icon="send"]');
    if (sendBtn) sendBtn.click();
  }, 500);
}
```

## Auto-Reply System

### Regles de Reponse
```javascript
const rule = {
  id: 'rule-uuid',
  name: 'Accueil Client',
  trigger: {
    type: 'keyword',        // keyword | regex | all
    value: 'bonjour|salut', // pattern
    caseSensitive: false
  },
  response: {
    type: 'text',           // text | template | ai
    value: 'Bonjour ! Comment puis-je vous aider ?',
    delay: { min: 2000, max: 5000 } // delai humanise (ms)
  },
  filters: {
    contacts: [],           // vide = tous
    groups: false,          // ignorer groupes
    businessHours: { start: '08:00', end: '18:00' }
  },
  active: true
};
```

### Reponse AI (OpenRouter)
```javascript
// Quand rule.response.type === 'ai'
async function getAIResponse(message, context) {
  const response = await fetch('https://openrouter.ai/api/v1/chat/completions', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${OPENROUTER_API_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      model: 'anthropic/claude-sonnet-4-6',
      messages: [
        { role: 'system', content: context.systemPrompt },
        { role: 'user', content: message }
      ]
    })
  });
  return response.json();
}
```

### Delais Humanises
```javascript
// Eviter detection bot — delais variables
function humanDelay(min = 2000, max = 5000) {
  return Math.floor(Math.random() * (max - min + 1)) + min;
}

// Delai de frappe simule
function typingDelay(text) {
  return text.length * 50 + humanDelay(500, 1500); // ~50ms par caractere
}
```

## Deduplication

```javascript
// Eviter de repondre 2 fois au meme message
const processedMessages = new Set();
const messageKey = `${contactId}-${messageText}-${timestamp}`;
if (processedMessages.has(messageKey)) return;
processedMessages.add(messageKey);
// Nettoyer les vieux messages (> 1h)
setTimeout(() => processedMessages.delete(messageKey), 3600000);
```

## Sync Multi-Workstation (sync-server.js)

```javascript
// Express server port 3200
// Synchronise regles et contacts entre machines
app.post('/api/sync/rules', authMiddleware, (req, res) => {
  // Merge regles depuis autre machine
});
app.get('/api/sync/rules', authMiddleware, (req, res) => {
  // Envoyer regles courantes
});
// Auth via WAM_API_KEY header
```

## MCP Backend (Tribal MCP Server)

Outils WhatsApp cote serveur (via Twilio):
- `send_whatsapp` — Envoi message a un numero
- `send_template_whatsapp` — Envoi template approuve
- `unread_messages` — Messages non lus
- `search_customers` — Recherche clients

## Points Critiques

1. **Selecteurs DOM fragiles** — WhatsApp Web change regulierement ses classes CSS. Verifier a chaque mise a jour.
2. **Deduplication obligatoire** — Sans ca, boucle infinie de reponses.
3. **Delais humanises** — Reponse instantanee = detection bot = ban.
4. **Partition WebView** — Chaque compte doit avoir sa propre partition pour isoler les sessions.
5. **Pas d'API officielle** — Tout passe par DOM scraping, donc inherently fragile.
6. **Rate limiting** — Max 1 message/5 sec par compte pour eviter ban.

## Environnement

```
WAM_API_KEY=xxx        # Auth sync server
WAM_PORT=3200          # Port sync (defaut)
OPENROUTER_API_KEY=xxx # AI responses
TRIBAL_OPS_API_URL=xxx # Backend endpoint
```
