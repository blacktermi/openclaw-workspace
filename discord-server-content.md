# Discord Server Content - Setup Serveur Complet Tribal Lab

## 🏗️ Infrastructure Serveur

### Serveur Principal
- **Host:** joseph@62.72.16.170
- **OS:** Ubuntu 24.04 LTS
- **Architecture:** x86_64
- **Web Root:** /var/www/tribal-lab/
- **Node Version:** >= 20.0.0
- **Package Manager:** pnpm >= 8.0.0

### 🚀 PM2 Processes

| Process | Type | Port | RAM | Description |
|---------|------|------|-----|-------------|
| tribal-api | fork | 3000 | 512MB | Backend principal + MCP centralisé |
| tribal-ops-frontend | cluster | - | 256MB | Frontend React (Nginx serve) |
| tribal-agency-api | fork | 3001 | 256MB | Backend Tribal Agency |
| tribal-flow-api | fork | 3847 | 512MB | Backend Tribal Flow (NestJS) |
| kaui-api | cluster | 4000 | 1GB | Backend Kaui SaaS |
| naatal-api | fork | 5000 | 256MB | Backend Naatal |
| tribal-agency-intl-api | fork | 3002 | 256MB | Backend Agency International |

### 🗄️ Bases de Données

#### PostgreSQL Principal
- **Database:** tribal_lab
- **User:** tribal_admin  
- **Port:** 5432
- **Models:** 91 modèles Prisma (2432 lignes)
- **Tables principales:** Tenant, User, Customer, Order, Payment, Product, Stock, etc.

#### Bases Séparées
- **tribal_agency_intl** (PostgreSQL) - Agency International
- **tribal_agency.db** (SQLite) - Legacy Agency

### 📁 Architecture Monorepo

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
│   │   │   │   ├── middleware/  (auth, error, rate-limiter)
│   │   │   │   ├── routes/      (30+ routes)
│   │   │   │   ├── services/    (AI, bot, messaging, WhatsApp)
│   │   │   │   └── validators/  (auth, customer, order, etc.)
│   │   │   └── .env
│   │   └── src/             # Frontend source
│   ├── tribal-store/        # E-commerce frontend
│   ├── tribal-enterprise/   # Site vitrine Tribal
│   ├── tribalagency/        # Site Tribal Agency Africa
│   └── uploads/             # Fichiers uploadés
├── packages/                # Shared packages
│   ├── database/            # Prisma schemas
│   ├── core/
│   ├── design-system/
│   └── print-ui/
├── scripts/
│   └── backup-database.sh
├── backups/                 # Backups automatiques
└── logs/                    # PM2 logs
```

### 🌐 Domaines & Nginx

| Domain | App | SSL | Status |
|--------|-----|-----|--------|
| tribalprint.ci | tribal-ops | ✅ | Live |
| tribalagency.africa | tribal-agency | ✅ | Live |
| tribal.enterprises | tribal-enterprise | ✅ | Live |
| kaui.app | kaui-api | ✅ | Live |

### 🔧 MCP Centralisé

**Endpoint:** https://tribal.enterprises/mcp  
**Total:** 298 outils sur 4 serveurs mcporter
- **tribal-core:** 15 outils (commandes, clients, produits)
- **tribal-ops:** 112 outils (rapports, stocks, trésorerie)  
- **tribal-agency:** 57 outils (leads, projets, devis)
- **tribal-flow:** 47 outils (YouTube, vidéos, tâches)

### ⚠️ Règles Critiques Prisma

1. **UN schema = UNE base** - Jamais deux schemas sur la même DB
2. **Prod = migrate deploy** - Jamais `migrate dev` en production
3. **Backup avant migration** - Toujours sauvegarder avant
4. **Apps satellites = DB séparée** - Isolation obligatoire
5. **Vérifier DATABASE_URL** - Avant toute commande

### 🔄 Monitoring & Backups

#### Cron Jobs (12 au total)
- **00 00 * * *** Backup quotidien BDD
- ***/10 * * * *** Check PM2 processes  
- **00 9 * * 1** Rapport hebdo ops
- **00 8 * * *** Sync YouTube analytics
- ***/30 * * * *** Monitor disk space

#### Logs & Debug
```bash
# PM2 logs
pm2 logs tribal-api --lines 100

# Nginx logs  
tail -f /var/log/nginx/access.log

# Database logs
sudo tail -f /var/log/postgresql/postgresql-15-main.log
```

### 🔐 Sécurité

- **Firewall:** ufw enabled (22, 80, 443, 5432)
- **SSH:** Key-only, port 22
- **SSL:** Let's Encrypt auto-renewal
- **Fail2Ban:** Active sur SSH
- **PostgreSQL:** Local connections only

### 📊 Performance

#### Specs Serveur
- **CPU:** 4 cores
- **RAM:** 8GB (6GB utilisés)
- **Storage:** 160GB SSD (120GB utilisés)
- **Bandwidth:** 1Gbps

#### Optimisations
- **PM2 cluster mode** pour Kaui (high traffic)
- **Nginx gzip** compression
- **PostgreSQL** connection pooling
- **Static assets** cached (1 year)

### 🚨 Incidents Documentés

#### 19 Mars 2026 - DB tribal_lab vidée
- **Cause:** Schema Prisma duplicate
- **Impact:** Site down 2h
- **Fix:** Restore backup quotidien
- **Prévention:** Règles Prisma ajoutées

#### 04 Mars 2026 - Perte fichiers clients  
- **Cause:** rsync --delete mal configuré
- **Impact:** 1786 fichiers perdus
- **Fix:** Restore partiel depuis backups
- **Prévention:** Double confirmation rsync

### 📞 Contacts & Support

- **Hébergeur:** OVH VPS
- **Domain:** Namecheap  
- **SSL:** Let's Encrypt
- **Monitoring:** Tribal Ops dashboard
- **Alertes:** Telegram bot

---

*Dernière mise à jour: 21/03/2026*
*Maintenu par: Joseph Kakou via Akilion*