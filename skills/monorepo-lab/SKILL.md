# Skill: Monorepo Tribal-LAB — Architecture & Conventions

## Structure

```
Tribal-LAB/               (v4.0.0)
  pnpm-workspace.yaml     → Workspace config
  turbo.json               → Turborepo pipeline
  package.json             → Scripts racine
  apps/
    tribal-ops/            → Dashboard principal (React + Vite)
    tribal-enterprise/     → Portail entreprise
    tribal-store/          → Boutique en ligne
    tribalagency/          → Site agence
    mosis/                 → App auxiliaire
  packages/
    @tribal/core/          → Utilitaires partages
    @tribal/database/      → Schemas Prisma + migrations
    @tribal/api/           → Client API type-safe
    @tribal/design-system/ → Composants UI + tokens
    @tribal/print-ui/      → Composants impression
    @tribal/backend-api/   → Logique backend partagee
```

## Commandes

```bash
# Dev (depuis la racine)
pnpm dev                    # Tous les apps
pnpm dev --filter tribal-ops  # Seulement tribal-ops
pnpm dev --filter @tribal/design-system

# Build
pnpm build                  # Turbo build all
pnpm build --filter tribal-ops

# Lint & Type check
pnpm lint
pnpm typecheck

# Ajouter dependance
pnpm add package-name --filter tribal-ops
pnpm add package-name --filter @tribal/core  # package interne
```

## Packages Internes

### @tribal/core
- Fonctions utilitaires partagees (formatage, validation, helpers)
- Constantes business (devises FCFA/MAD, statuts commande)
- Types TypeScript communs

### @tribal/database
- Schema Prisma (PostgreSQL)
- Migrations
- Seed data
- Client Prisma configure

### @tribal/api
- Client API type-safe pour le backend
- Hooks React Query (useQuery, useMutation)
- Types reponse API auto-generes

### @tribal/design-system
- Composants React reutilisables (Button, Input, Modal, Table, Card...)
- Design tokens (couleurs, typographie, espacements)
- Theme Tribal (dark/light)
- Storybook optionnel

### @tribal/print-ui
- Composants specifiques impression (factures, etiquettes, bons)
- Mise en page A4/A5/ticket
- Codes-barres, QR codes

### @tribal/backend-api
- Logique backend partagee entre apps
- Middleware communs
- Validation schemas Zod

## Conventions Code

### Import packages internes
```typescript
import { formatCurrency, OrderStatus } from '@tribal/core';
import { prisma } from '@tribal/database';
import { useOrders } from '@tribal/api';
import { Button, Modal } from '@tribal/design-system';
```

### Structure App (tribal-ops)
```
tribal-ops/
  src/
    components/     → Composants specifiques a l'app
    pages/          → Pages/routes
    hooks/          → Hooks custom
    stores/         → State management (Zustand)
    utils/          → Utilitaires locaux
    App.tsx         → Router principal
    main.tsx        → Entry point
  vite.config.ts
  tsconfig.json
```

### Conventions TypeScript
```typescript
// Types: PascalCase, prefixe selon contexte
type OrderStatus = 'pending' | 'confirmed' | 'delivered';
interface CreateOrderPayload { ... }

// Composants: PascalCase, fichier = nom composant
export function OrderCard({ order }: { order: Order }) { ... }

// Hooks: camelCase, prefixe use
export function useOrders(filters: OrderFilters) { ... }

// Utils: camelCase
export function formatPrice(amount: number, currency: string) { ... }
```

## Deploy

```bash
# Frontend Tribal Ops
cd apps/tribal-ops && pnpm build
rsync -avz dist/ joseph@62.72.16.170:/var/www/tribal-lab/apps/tribal-ops/dist/

# Frontend Tribal Store
cd apps/tribal-store && pnpm build
rsync -avz dist/ joseph@62.72.16.170:/var/www/tribal-lab/apps/tribal-store/dist/

# JAMAIS rsync --delete vers /var/www/tribal-lab/
```

## Regles

1. Toujours passer par les packages internes — pas de copier-coller entre apps
2. Les types partages vont dans @tribal/core, pas dupliques
3. Prisma schema unique dans @tribal/database
4. Un composant utilise dans 2+ apps → @tribal/design-system
5. `pnpm` obligatoire (pas npm, pas yarn)
6. Turbo cache — ne pas committer `.turbo/`
