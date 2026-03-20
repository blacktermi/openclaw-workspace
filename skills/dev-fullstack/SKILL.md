---
name: dev-fullstack
description: "Skill de développement Full-Stack React/TypeScript/Node.js orienté architecture souveraine sans CMS. Utilise ce skill dès que l'utilisateur demande de créer un composant React, une route API Node/Express, un hook custom, un module TypeScript, une page frontend, un formulaire, un tableau de bord, ou tout code lié à une application web full-stack. Déclenche aussi quand l'utilisateur mentionne Tribal Ops, Prisma, tRPC, Tailwind CSS, ou veut scaffolder une feature complète (front + back + types). Même si la demande semble simple ('fais-moi un bouton'), ce skill garantit la cohérence avec le stack Tribal."
---

# Dev Full-Stack — React / TypeScript / Node.js

Ce skill encadre la production de code pour l'écosystème Tribal Enterprises : applications métier internes, dashboards, APIs et composants UI, le tout sans CMS ni dépendance lourde.

## Philosophie

Joseph construit tout from scratch. Pas de WordPress, pas de Shopify, pas de Firebase. Chaque brique est codée en interne pour garder le contrôle total sur les coûts et l'architecture. Le code doit être lisible, typé strictement, et prêt pour la production.

## Stack de référence

| Couche | Technologie |
|--------|------------|
| Frontend | React 18+, TypeScript strict, Tailwind CSS, Vite |
| Backend | Node.js, Express ou Fastify, TypeScript |
| ORM | Prisma (PostgreSQL) |
| Monorepo | pnpm workspaces, structure `apps/` + `packages/` |
| Auth | JWT custom (pas de Auth0/Clerk) |
| Déploiement | VPS (PM2), pas de serverless |

## Conventions de code

### Nommage
- Composants : `PascalCase` (fichier et export)
- Hooks : `useCamelCase`
- Routes API : `kebab-case` pour les URLs, `camelCase` pour les handlers
- Types/Interfaces : `PascalCase`, préfixe `I` interdit (on utilise `type` sauf quand `interface` est nécessaire)

### Structure d'un composant React

```tsx
// Imports externes d'abord, puis internes
import { useState, useCallback } from 'react'
import { cn } from '@/lib/utils'

// Types en haut du fichier
type Props = {
  title: string
  onAction: (id: string) => void
  variant?: 'default' | 'compact'
}

// Export nommé par défaut
export function MyComponent({ title, onAction, variant = 'default' }: Props) {
  const [state, setState] = useState(false)

  const handleClick = useCallback(() => {
    onAction(title)
  }, [title, onAction])

  return (
    <div className={cn('p-4 rounded-lg', variant === 'compact' && 'p-2')}>
      <h2 className="text-lg font-semibold">{title}</h2>
      <button onClick={handleClick}>Action</button>
    </div>
  )
}
```

### Structure d'une route API

```ts
import { Router } from 'express'
import { prisma } from '@tribal/database'
import { z } from 'zod'

const router = Router()

const createOrderSchema = z.object({
  customerId: z.string().uuid(),
  items: z.array(z.object({
    productId: z.string(),
    quantity: z.number().min(1)
  }))
})

router.post('/orders', async (req, res) => {
  try {
    const data = createOrderSchema.parse(req.body)
    const order = await prisma.order.create({
      data: {
        customerId: data.customerId,
        items: { create: data.items }
      },
      include: { items: true, customer: true }
    })
    res.json({ success: true, data: order })
  } catch (error) {
    if (error instanceof z.ZodError) {
      return res.status(400).json({ success: false, errors: error.errors })
    }
    res.status(500).json({ success: false, message: 'Erreur serveur' })
  }
})

export default router
```

## Patterns obligatoires

1. **Validation Zod** sur toutes les entrées API — jamais de `req.body` brut
2. **Try/catch** sur chaque handler async — toujours retourner une réponse structurée `{ success, data?, message? }`
3. **Types partagés** dans `packages/shared/` — le frontend et le backend importent les mêmes types
4. **Pas de `any`** — utiliser `unknown` puis narrower avec des type guards
5. **Composants atomiques** — un composant = une responsabilité. Si ça dépasse 150 lignes, découper.

## Quand générer du code

- Toujours proposer le fichier complet, pas des snippets partiels
- Inclure les imports manquants
- Ajouter les types Prisma si la feature touche la DB
- Penser mobile-first pour le CSS (Tailwind : `md:` et `lg:` en progressif)
- Commenter uniquement ce qui n'est pas évident (pas de `// increment counter` sur `count++`)

## Erreurs fréquentes à éviter

- Ne pas utiliser `useEffect` pour de la logique qui devrait être dans un event handler
- Ne pas mettre de logique métier dans les composants — extraire dans des hooks ou utils
- Ne pas oublier les `key` uniques sur les listes (jamais l'index seul)
- Ne pas faire de requêtes API dans le rendu — toujours dans un `useEffect` ou `useSWR`/`react-query`
