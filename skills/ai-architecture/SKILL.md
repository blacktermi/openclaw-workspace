---
name: ai-architecture
description: "Skill d'architecture IA et automatisation via MCP (Model Context Protocol), bots métier, et intégrations de modèles génératifs. Utilise ce skill quand l'utilisateur veut concevoir un serveur MCP, créer un outil MCP, écrire un system prompt pour un bot, intégrer une API d'IA (Claude, Fal.ai, OpenRouter), concevoir un workflow d'automatisation, ou architecturer un système multi-agents. Déclenche aussi pour Puyol Bot, Tribal Studio, génération d'images, ou toute discussion sur l'intégration de l'IA dans un produit métier. Même une question comme 'comment connecter Claude à mes données' doit déclencher ce skill."
---

# AI Architecture — MCP, Bots & Intégrations IA

Ce skill guide la conception de systèmes d'IA intégrés aux opérations business de Tribal Enterprises. L'objectif : connecter les modèles d'IA aux données réelles de l'entreprise pour automatiser les workflows.

## Contexte Tribal

Joseph opère un écosystème de 11 serveurs MCP avec 74 outils qui connectent Claude aux systèmes internes : stocks, facturation FNE, Orange Money, commandes, WhatsApp, analytics Meta. Chaque nouvel outil doit s'intégrer dans cette architecture existante.

## Architecture MCP

### Structure d'un serveur MCP

Un serveur MCP expose des outils que Claude peut appeler. Chaque outil est une fonction avec un schéma d'entrée/sortie clair.

```ts
// server.ts — Structure de base d'un serveur MCP
import { Server } from '@modelcontextprotocol/sdk/server/index.js'
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js'

const server = new Server({
  name: 'tribal-module-name',
  version: '1.0.0'
}, {
  capabilities: { tools: {} }
})

// Déclaration d'un outil
server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [{
    name: 'get_order',
    description: 'Récupérer une commande par ID avec tous les détails (items, client, paiements)',
    inputSchema: {
      type: 'object',
      properties: {
        orderId: { type: 'string', description: 'ID de la commande (UUID)' }
      },
      required: ['orderId']
    }
  }]
}))

// Implémentation de l'outil
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params

  switch (name) {
    case 'get_order':
      const order = await prisma.order.findUnique({
        where: { id: args.orderId },
        include: { items: true, customer: true, payments: true }
      })
      return {
        content: [{
          type: 'text',
          text: JSON.stringify(order, null, 2)
        }]
      }
  }
})

const transport = new StdioServerTransport()
await server.connect(transport)
```

### Principes de design MCP

1. **Un outil = une action atomique.** `get_order` récupère une commande, `update_order_status` change le statut. Pas d'outil qui fait les deux.

2. **Descriptions riches.** Claude choisit quel outil appeler en lisant la description. Être précis sur ce que l'outil retourne et quand l'utiliser.

3. **Schémas stricts.** Typer chaque paramètre avec description. Claude génère de meilleurs appels quand le schéma est explicite.

4. **Retour structuré.** Toujours retourner du JSON parseable. Inclure les relations utiles (client avec la commande, items avec les prix).

5. **Gestion d'erreurs gracieuse.** Ne jamais crasher le serveur — retourner un message d'erreur clair que Claude peut interpréter.

## Conception de System Prompts

Pour les bots métier comme Puyol, le system prompt est le cerveau du bot. Il doit être :

### Structure recommandée

```
1. IDENTITÉ — Qui est le bot, pour quelle entreprise, quel ton
2. CONTEXTE MÉTIER — Données clés (produits, prix, process)
3. OUTILS DISPONIBLES — Ce que le bot peut faire concrètement
4. RÈGLES DE COMPORTEMENT — Ce qu'il doit/ne doit pas faire
5. FORMAT DE RÉPONSE — Comment structurer les réponses
```

### Exemple de section identité

```
Tu es Puyol, l'assistant IA de Tribal Enterprises, une imprimerie basée à Abidjan.
Tu gères les commandes, les stocks, la facturation et la communication client.
Ton ton est professionnel mais chaleureux — tu parles comme un collègue compétent.
Tu réponds toujours en français. Tu utilises le FCFA comme monnaie.
```

### Bonnes pratiques

- Injecter un snapshot des données réelles dans le prompt (stats du jour, commandes en cours) pour que le bot ait du contexte frais
- Limiter le system prompt à ~4000 tokens — au-delà, l'attention du modèle se dilue
- Tester chaque modification avec 5-10 scénarios réels avant de déployer

## Intégration d'APIs IA

### Fal.ai (Tribal Studio — Génération d'images)

```ts
import * as fal from '@fal-ai/serverless-client'

fal.config({ credentials: process.env.FAL_KEY })

async function generateImage(prompt: string, model = 'fal-ai/flux-2/flex') {
  const result = await fal.subscribe(model, {
    input: { prompt, image_size: 'landscape_16_9' },
    logs: true
  })
  return result.images[0].url
}
```

### OpenRouter (LLM multi-modèles)

```ts
async function chat(messages: Message[], model = 'anthropic/claude-sonnet-4') {
  const response = await fetch('https://openrouter.ai/api/v1/chat/completions', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${process.env.OPENROUTER_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ model, messages, max_tokens: 4096 })
  })
  return response.json()
}
```

## Workflow de conception d'un nouvel outil MCP

1. **Identifier le besoin** — Quelle action manuelle veut-on automatiser ?
2. **Définir l'interface** — Quels paramètres en entrée, quelles données en sortie ?
3. **Prototyper** — Écrire l'outil isolément, tester avec des données réelles
4. **Intégrer** — Ajouter au serveur MCP existant, déclarer dans la config Claude
5. **Documenter** — Description claire pour que Claude sache quand l'utiliser
6. **Monitorer** — Logger les appels pour détecter les erreurs et optimiser
