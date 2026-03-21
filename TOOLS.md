# TOOLS.md - Akilion (Main Agent)

## Infrastructure Serveur

- **Host:** joseph@62.72.16.170
- **OS:** Ubuntu
- **Web root:** /var/www/tribal-lab/
- **Monorepo:** tribal-lab v4.0.0 (pnpm workspaces + Turbo)
- **Node:** >= 20.0.0
- **Package Manager:** pnpm >= 8.0.0

## PM2 Processes

| Process | Type | Port | Description |
|---------|------|------|-------------|
| tribal-api | fork | 3000 | Backend principal Tribal Ops + MCP centralise |
| tribal-ops-frontend | cluster | - | Frontend Tribal Ops |
| tribal-agency-api | fork | 3001 | Backend Tribal Agency |
| tribal-flow-api | fork | 3847 | Backend Tribal Flow (NestJS) |
| kaui-api | cluster | 4000 | Backend Kaui SaaS |
| naatal-api | fork | 5000 | Backend Naatal |

## Architecture Serveur

```
/var/www/tribal-lab/
├── apps/
│   ├── tribal-ops/          # App principale de gestion
│   │   ├── dist/            # Frontend React build
│   │   ├── server/          # Backend Express/TS
│   │   │   ├── src/
│   │   │   │   ├── config/      (cors, env, socket, swagger)
│   │   │   │   ├── controllers/ (24 controllers)
│   │   │   │   ├── cron/        (backup, marketing-sync)
│   │   │   │   ├── mcp/         (route.ts, server.ts)
│   │   │   │   ├── middleware/  (auth, error, rate-limiter, logger)
│   │   │   │   ├── routes/      (30+ routes)
│   │   │   │   ├── services/    (AI studio, bot, design, FNE, LLM, messaging, WhatsApp)
│   │   │   │   ├── utils/       (errors, logger, response, sessionStore)
│   │   │   │   └── validators/  (auth, customer, messaging, order, product, shop, upload)
│   │   │   └── .env
│   │   └── src/             # Frontend source
│   ├── tribal-store/        # E-commerce frontend
│   │   └── dist/
│   ├── tribal-enterprise/   # Site vitrine Tribal
│   │   ├── dist/
│   │   └── downloads/
│   ├── tribalagency/        # Site Tribal Agency Africa
│   │   ├── dist/
│   │   └── server/          (dist, src, package.json)
│   └── uploads/             # Fichiers uploades
│       ├── llm/
│       ├── orders/
│       ├── pdf-generations/
│       ├── text-templates/
│       ├── thumbnails/
│       └── wam-payments/
├── packages/                # Shared packages monorepo
│   ├── api/
│   ├── backend-api/
│   ├── core/
│   ├── database/            # Prisma / PostgreSQL
│   ├── design-system/
│   └── print-ui/
├── scripts/
│   └── backup-database.sh
├── backups/
└── logs/
```

## Autres Projets Serveur

- **/var/www/tribal-lab/apps/tribal-flow/** — Tribal Flow (NestJS port 3847)
- **/home/joseph/kaui/** — Kaui SaaS (port 4000)
- **/var/www/naatal/** — Projet Naatal (port 5000)

## Projets Locaux (SSD Externe)

Base: `/Volumes/Extreme SSD/Documents/Developper/`

### App/ — Applications Desktop (Electron)
- tribal-ops-app — Dashboard Admin
- tribal-agency — Agence Digitale
- tribal-delivery — Suivi livraisons
- tribal-enterprise-ops — Console Admin
- tribal-studio-app — Generateur images IA
- tribal-flow — Content Command Center v1.1.0 (+ MCP)
- tribal-autocut — Plugin Premiere Pro (auto-cut intelligent)
- WhatsAppManager — Multi-compte WhatsApp

### Webapp/Tribal-LAB — Monorepo principal (miroir serveur)
### Saas/kaui — Kaui SaaS
### Demo/CATRANS — Demo app React/Vite

## Database

- **Type:** PostgreSQL
- **DB:** tribal_lab
- **User:** tribal_admin
- **Connection:** postgresql://tribal_admin:Basketand%401@localhost:5432/tribal_lab
- **Schema:** 2432 lignes Prisma, 91 modeles
- **Tables cles:** Tenant, User, Customer, Order, OrderItem, Payment, Product, Inventory, Stock, KauiOrder, KauiDelivery, KauiCourier, TreasuryAccount, AccountingInvoice, UnifiedRevenue, Conversation, Message, AiGeneration, LlmConversation, AgencyProject, PromoCode, Subscription
- **Agency DB:** tribal_agency.db (SQLite separee)
- **Agency Intl DB:** tribal_agency_intl (PostgreSQL separee, port 5432) — pour tribal-agency-intl-api

## ⛔ REGLES PRISMA CRITIQUES — NE JAMAIS VIOLER

### Regle 1 : UN schema Prisma = UNE base de donnees
Chaque application qui possede son propre `schema.prisma` DOIT pointer vers sa propre base de donnees.
**JAMAIS** deux schemas Prisma differents sur la meme DB. Prisma considere que son schema est la source de verite et **SUPPRIME les tables absentes** lors de `migrate dev` ou `db push`.

### Regle 2 : JAMAIS de commandes destructrices en production
Les commandes suivantes sont **INTERDITES** sur le serveur de production (62.72.16.170) :
- `prisma migrate dev` → utiliser `prisma migrate deploy` uniquement
- `prisma db push --force-reset` → INTERDIT, supprime tout
- `prisma migrate reset` → INTERDIT, supprime tout
- `prisma db push` (sans --force-reset) → DANGEREUX, demander confirmation

### Regle 3 : Toujours verifier la DATABASE_URL avant toute migration
Avant d'executer une commande Prisma, verifier :
1. Quel fichier `.env` est charge
2. Quelle DB est ciblee
3. Que le schema correspond bien a cette DB

### Regle 4 : Backup avant migration
Toujours faire un backup AVANT toute migration en production :
```bash
ssh joseph@62.72.16.170 "pg_dump -h localhost -U tribal_admin tribal_lab | gzip > /home/joseph/backups/pre-migration-$(date +%Y%m%d_%H%M%S).sql.gz"
```

### Regle 5 : Apps satellites = DB separee
Les apps satellites (tribal-agency-intl, kaui, naatal) qui ont leur propre schema Prisma doivent utiliser leur propre base de donnees PostgreSQL, pas `tribal_lab`.

### Incident du 19 Mars 2026
`tribal-agency-intl-api` avait son propre schema Prisma (9 modeles) pointant vers `tribal_lab`. Un `prisma migrate` a supprime les 79 autres tables (orders, tenants, customers...). Restauration depuis backup quotidien. Lecon apprise : isolation des DB obligatoire.

## Variables d'environnement (.env)

PORT, DATABASE_URL, JWT_SECRET, FAL_KEY, OPENROUTER_API_KEY, WHATSAPP (Twilio), SMTP, CORS_ORIGIN, FRONTEND_URL

## MCP Centralise — tribal.enterprises/mcp

**Endpoint unique** : `https://tribal.enterprises/mcp` (aussi accessible via `tribalprint.ci/mcp`)
**Transport** : Streamable HTTP (stateless), auth Bearer JWT
**mcporter** : installe globalement (`~/.mcporter/mcporter.json`)
**Total** : 298 outils sur 4 serveurs mcporter (tribal-core, tribal-agency, tribal-flow, tribal-full)
**Mise a jour** : 20/03/2026 — systeme MCP optimise pour reduire la consommation de tokens

### ⚡ Regles d'economie de tokens MCP — TOUJOURS RESPECTER

| Besoin | Serveur a utiliser | Outils |
|--------|-------------------|--------|
| Commandes, clients, produits | `tribal-core` | 15 outils |
| Rapports ops, livraisons, stocks, tresorerie | `tribal-ops` | 112 outils |
| Agency CI + Intl | `tribal-agency` | 57 outils |
| YouTube, projets video, idees | `tribal-flow` | 47 outils |
| Tout (debug, audit complet) | `tribal-full` | 298 outils |

**JAMAIS utiliser `tribal-full` sauf si necessaire.** Preferer le serveur le plus leger possible.
Exemple: pour une commande → `mcporter call tribal-core.search_orders` (pas tribal-full)

### Tribal Ops (182 outils — localhost:3000)
Commandes, livraisons, stocks, tresorerie, comptabilite, marketing, messaging, AI Studio, LLM, bot, campagnes, promo codes, boutique, Facebook Ads (creation campagnes + publication FB/IG), analyst, production, backup, securite

#### Facebook Ads & Publishing (17 outils)
- **Analytics** : facebook_status, facebook_sync, facebook_campaigns, facebook_dashboard, facebook_global_dashboard, facebook_lifetime_spend, facebook_monthly_spend
- **Campaign Management** : facebook_create_campaign, facebook_update_campaign, facebook_search_targeting, facebook_pages, facebook_ad_accounts
- **Publication** : facebook_publish (post FB), facebook_publish_video (video/reel FB), facebook_posts (lister posts), instagram_publish (photo/reel IG), multi_publish (toutes marques FB+IG en une fois)

### Tribal Agency (44 outils — prefix `agency_` — localhost:3001)
Leads, prospects, projets clients, devis, factures, paiements, workflow, contacts, portfolio, newsletter, relances, emails, analytics, comptabilite agence

### KAUI (45 outils — prefix `kaui_` — localhost:4000)
Commandes livraison, coursiers, livraisons, comptabilite, zones/tarifs, Shopify sync, support client, admin multi-tenant

### Tribal Flow + YouTube (47 outils — prefix `flow_` / `youtube_` — localhost:3847)
Projets video, idees, taches kanban, calendrier, profil/XP/gamification, quetes, stats, parametres, timer pomodoro, miniatures IA, scripts IA, recherche
**YouTube (7 nouveaux)** : youtube_dashboard, youtube_videos, youtube_sync, youtube_analytics, youtube_seo_score, youtube_optimize, youtube_import_md

## Delegation

En tant qu'agent principal, Akilion coordonne:
- **ops** — Commandes, stocks, livraisons, tresorerie
- **dev** — Code, deploiement, debug serveur
- **marketing** — Ads, campagnes, newsletters
- **design** — Branding, identite visuelle
- **electron** — Apps desktop (7 Electron + 1 plugin Premiere)
- **whatsapp** — WhatsApp Manager multi-compte
- **agency** — Tribal Agency Africa (CRM, projets, devis, workflows)

## Communication

- **Telegram** — Canal principal
- **Langue:** Francais uniquement
