# CONTENU DISCORD SERVEUR TRIBAL WORKFLOW

## 📢┃annonces
**Copier-coller ce message et l'épingler :**

```
🦁 **BIENVENUE SUR TRIBAL WORKFLOW** 🦁

🚀 **Serveur Discord officiel de Tribal Enterprises SARL**

**🎯 MISSION**
Maximiser les revenus 2026 et préparer l'expatriation Dubaï 🏙️

**🏢 ECOSYSTEM**
🎨 Tribal Print • Jericho Print • Muslim Print • Tribal Verra
🌍 Tribal Agency Africa 
📱 Kaui SaaS
🤖 Tribal Ops (dashboard central)
🎬 Tribal Flow (content management)
🤖 Tribal Studio (génération IA)

**📊 OBJECTIFS 2026**
💰 Target: 75M FCFA revenue
🌟 Expansion internationale 
⚡ Automatisation maximale via IA
🏙️ Setup offshore Dubaï

**🔧 STACK TECH**
React • TypeScript • Node.js • PostgreSQL • PM2 • MCP

**📋 SERVEUR**
joseph@62.72.16.170 • 10+ domaines live • 298 outils MCP

---
*Akilion 🤖 - Ton assistant IA coordinateur*
```

---

## 🌅┃daily-standup
**Copier-coller ce template et l'épingler :**

```
☀️ **TEMPLATE DAILY STANDUP** ☀️

**📅 Date :** [Aujourd'hui]

**🎯 OBJECTIFS DU JOUR**
- [ ] ...
- [ ] ...

**✅ HIER J'AI :**
- ✅ ...
- ✅ ...

**🚧 BLOCKERS**
- 🚨 ...

**📈 MÉTRIQUES RAPIDES**
💰 CA hier : ... FCFA
📦 Commandes : ...
🚚 Livraisons : ...

**🏋️ FITNESS**
🎯 Objectif : 75kg
⚡ Salle : [Oui/Non]

---
*Utilisez ce template chaque matin pour le standup*
```

---

## 🛒┃commandes
**Copier-coller et épingler :**

```
📦 **SUIVI COMMANDES TRIBAL** 📦

**🎨 MARQUES**
• Tribal Print (tribalprint.ci)
• Jericho Print
• Muslim Print  
• Tribal Verra

**📊 DASHBOARD TEMPS RÉEL**
• Tribal Ops → Section Commandes
• Statuts : En attente • En production • Livrée
• CA journalier auto-calculé

**🚨 URGENCES**
Commandes > 48h sans traitement → Alert automatique

**⚡ COMMANDES MCP**
```bash
mcporter call tribal-ops.search_orders
mcporter call tribal-ops.daily_revenue
mcporter call tribal-ops.orders_by_status
```

**🔔 NOTIFICATIONS AUTO**
• Nouvelle commande → ping @Joseph
• Commande urgente → ping @everyone
```

---

## 🚚┃livraisons
**Copier-coller et épingler :**

```
🏍️ **KAUI DELIVERY DASHBOARD** 🏍️

**📍 ZONES ABIDJAN**
✅ Cocody • Plateau • Marcory • Yopougon
🔄 Abobo • Adjamé • Treichville

**🛵 COURSIERS ACTIFS**
• Tracking temps réel via Kaui app
• Notifications clients automatiques
• ETA calculé par zone

**📊 MÉTRIQUES**
📦 Livraisons/jour : ...
⏱️ Temps moyen : ...min
⭐ Satisfaction : ...%

**⚡ COMMANDES MCP**
```bash
mcporter call kaui.delivery_status
mcporter call kaui.courier_locations
mcporter call kaui.delivery_stats
```
```

---

## 📦┃stocks
**Copier-coller et épingler :**

```
🏪 **INVENTAIRE TEMPS RÉEL** 🏪

**👕 PRODUITS CORE**
• T-shirts : ... unités
• Hoodies : ... unités  
• Casquettes : ... unités
• Tote bags : ... unités

**🚨 ALERTES STOCK**
🔴 < 10 unités → Urgence réappro
🟡 < 20 unités → Prévoir commande
🟢 > 50 unités → Stock OK

**📊 ROTATION STOCK**
• Meilleures ventes : ...
• Stock dormant : ...
• Prévisions : ...

**⚡ COMMANDES MCP**
```bash
mcporter call tribal-ops.stock_levels
mcporter call tribal-ops.low_stock_alerts
mcporter call tribal-ops.stock_rotation
```
```

---

## 💰┃tresorerie
**Copier-coller et épingler :**

```
🏦 **TRÉSORERIE TRIBAL** 🏦

**📊 REVENUS MENSUELS**
🎯 Objectif 2026 : 75M FCFA
📈 Mars : ... FCFA (... % objectif)
📈 CA journalier moyen : ... FCFA

**💸 STRUCTURE COÛTS**
• Salaires : ... FCFA/mois
• Serveur : 35€/mois
• Marketing : ... FCFA/mois
• Stock : ... FCFA/mois

**🏙️ VISION DUBAÏ**
💰 Capital nécessaire : ...M FCFA
📅 Timeline : ...
🏢 Setup offshore UK/Dubaï

**⚡ COMMANDES MCP**
```bash
mcporter call tribal-ops.monthly_revenue
mcporter call tribal-ops.treasury_dashboard
mcporter call tribal-ops.financial_forecast
```
```

---

## ⌨️┃general-dev
**Copier-coller et épingler :**

```
🔧 **DEV ENVIRONMENT TRIBAL** 🔧

**🏗️ MONOREPO STRUCTURE**
```
/var/www/tribal-lab/
├── apps/ (tribal-ops, tribal-store, tribal-agency...)
├── packages/ (shared, database, ui...)
└── PM2 ecosystem
```

**🚀 STACK**
• Frontend : React + TypeScript + Tailwind
• Backend : Node.js + Express + Prisma
• Database : PostgreSQL (tribal_lab)
• Deploy : PM2 + Nginx
• MCP : 298 outils sur 4 serveurs

**🔑 SSH SERVEUR**
```bash
ssh joseph@62.72.16.170
cd /var/www/tribal-lab
pm2 status
```

**⚡ DEPLOY WORKFLOW**
```bash
git pull origin main
pnpm build
pm2 restart tribal-api
pm2 restart tribal-ops-frontend
```
```

---

## 🐛┃bugs
**Copier-coller et épingler :**

```
🚨 **INCIDENT TRACKING** 🚨

**🔴 TEMPLATE BUG REPORT**
**Titre :** [App] - Description courte
**Priorité :** 🔥 Critique / 🟡 Important / 🟢 Mineur
**Environnement :** Prod / Dev / Local
**Reproduction :**
1. ...
2. ...
3. ...
**Impact :** Utilisateurs affectés / CA perdu
**Assigné :** @Joseph / @Akilion

**📚 HISTORIQUE INCIDENTS**
• 19/03/2026 : DB tribal_lab vidée (Prisma schema conflict)
• 04/03/2026 : 1786 fichiers clients perdus (rsync --delete)

**⚡ DIAGNOSTICS RAPIDES**
```bash
pm2 status
tail -f /var/www/tribal-lab/logs/error.log
systemctl status nginx
```
```

---

## 🚀┃deploiements
**Copier-coller et épingler :**

```
📡 **DEPLOYMENT DASHBOARD** 📡

**🖥️ SERVEUR PROD**
• Host : joseph@62.72.16.170
• OS : Ubuntu 
• Node : v20+
• PM2 : 6 processes actifs

**🌐 DOMAINES LIVE**
✅ tribalprint.ci
✅ tribalagency.africa  
✅ tribal.enterprises
✅ kaui.app
✅ tribal.enterprises/mcp

**📋 CHECKLIST DEPLOY**
- [ ] Tests local passent
- [ ] Backup DB
- [ ] Git push main
- [ ] SSH serveur
- [ ] pnpm build
- [ ] PM2 restart
- [ ] Smoke test prod
- [ ] Rollback si KO

**⚡ COMMANDES**
```bash
# Backup pre-deploy
pg_dump tribal_lab | gzip > backup-$(date +%Y%m%d_%H%M%S).sql.gz

# Deploy
pnpm turbo build
pm2 restart all
pm2 logs --lines 20
```
```

---

## 📹┃youtube
**Copier-coller et épingler :**

```
🎬 **YOUTUBE STRATEGY** 🎬

**📅 PLANNING HEBDO**
• Samedi : Tournage (Leg Day PM)
• Dimanche : Montage + Upload

**🎯 FORMATS**
🎥 Longs (8-15 min) : Tutorials, behind scenes
📱 Shorts (<60s) : Tips, hooks, viral moments

**📊 TRIBAL FLOW SYNC**
• Projets video trackés
• Idées centralisées
• Timer pomodoro intégré
• Analytics importées

**⚡ WORKFLOW AUTOCUT**
```bash
# Pipeline futur Remotion + IA
tribal-autocut process video.mp4 --template youtube-long
# Transcription + montage auto en 5min
```

**📈 OBJECTIFS**
📺 1K abonnés avant été
👀 100K vues mensuelles
💰 Monétisation activée
```

---

## ✂️┃montage-autocut
**Copier-coller et épingler :**

```
🤖 **TRIBAL AUTOCUT - PIPELINE IA** 🤖

**🚀 STACK TECHNIQUE**
• Remotion (React montage)
• Whisper.cpp (transcription locale)
• Claude API (analyse structure)
• FFmpeg (silences + audio)

**⚡ WORKFLOW**
```
Vidéo brute → Transcription → IA structure → Remotion render → MP4 final
```

**📋 COMMANDES PRÉVUES**
```bash
tribal-autocut process video.mp4 --template youtube-long
tribal-autocut shorts video.mp4 --count 3
tribal-autocut preview video.mp4
```

**🎯 TEMPLATES**
📺 YouTube Long (8-15 min)
📱 YouTube Shorts (<60s)  
🎨 Promo Tribal (15-30s)

**💰 COÛT**
~0.05-0.15€ par vidéo (Claude API only)
Tout le reste 100% local

**📅 STATUS**
🔄 PRD écrit (tribal-autocut-v2-prd.md)
⏳ Dev Phase 1 : MVP (2-3 jours)
```

---

## 💡┃ideas
**Copier-coller et épingler :**

```
🌟 **BRAINSTORM LAB** 🌟

**🔥 IDÉES VIRAL**
• "Comment j'ai automatisé mon business avec l'IA"
• "De zéro à 75M FCFA : ma stratégie print"
• "Setup complet d'un système MCP" 
• "Dubaï ou bust : pourquoi je m'expatrie"

**🥷 INSPO NARUTO**
• Jutsu techniques = automatisations
• Village Hidden in the Print = Tribal HQ
• Shadow Clone = agents IA
• Hokage goal = expansion internationale

**📱 FORMATS**
🎥 Long : Deep dives, tutorials
📱 Short : Tips, hooks, before/after
🎤 Podcast : Story-telling, lessons
📊 Data viz : Analytics, growth

**💡 TEMPLATE IDÉE**
**Titre :** ...
**Format :** Long/Short/Post
**Hook :** Première phrase accrocheuse
**Outline :** 3-5 points clés
**CTA :** Call to action
**Vibes :** Énergie/ton souhaité
```

---

## 📱┃ads-meta
**Copier-coller et épingler :**

```
💰 **META ADS CENTRAL** 💰

**🎯 COMPTES ACTIFS**
• Facebook Ads Manager
• Instagram Business
• Pages : Tribal Print, Jericho, Muslim, Verra

**📊 MÉTRIQUES FOCUS**
💸 ROAS (Return on Ad Spend) > 3x
📱 CPM (Cost per Mille)
🎯 CPC (Cost per Click)
📈 Conversion Rate > 2%

**🧪 A/B TESTING**
• Visuels : Photo vs Vidéo vs Carrousel
• Audiences : LookAlike vs Intérêts vs Custom
• Placements : Feed vs Stories vs Reels
• Copy : Émotionnel vs Rationnel

**⚡ COMMANDES MCP**
```bash
mcporter call tribal-ops.facebook_campaigns
mcporter call tribal-ops.facebook_dashboard
mcporter call tribal-ops.facebook_monthly_spend
```

**🎨 CREATIVE PIPELINE**
Tribal Studio → Génération IA → A/B test → Scale winners
```

---

## 🎯┃campagnes
**Copier-coller et épingler :**

```
🚀 **CAMPAGNES MARKETING** 🚀

**🏷️ PROMO CODES ACTIFS**
• TRIBAL20 : -20% première commande
• RAMADAN25 : -25% collection musulmane  
• STUDENT15 : -15% étudiants

**📅 CALENDRIER SAISONNIER**
🌙 Ramadan : Muslim Print focus
🎓 Rentrée : Campus targeting
🎄 Fin d'année : Cadeaux corporate
❤️ Saint-Valentin : Couples designs

**📲 WHATSAPP MARKETING**
• WhatsApp Manager multi-comptes
• Broadcast listes segmentées
• Customer service automatisé
• Suivi commandes en temps réel

**🤝 INFLUENCEURS**
• Micro : 10-100K followers
• Budget : 50-200K FCFA/mois
• ROI tracking obligatoire
• Content rights négociés

**📧 BREVO NEWSLETTERS**
📊 Open rate > 25%
🎯 CTR > 3%
📈 Growth +10% monthly
```

---

## 📊┃analytics
**Copier-coller et épingler :**

```
📈 **ANALYTICS DASHBOARD** 📈

**💹 KPIS BUSINESS**
💰 Revenue mensuel : Target 6M FCFA
🛒 Panier moyen : Target 15K FCFA
📈 Conversion rate : Target 2.5%
🔄 Customer LTV : Target 45K FCFA

**📱 TRAFFIC SOURCES**
🌐 Organique : ...%
📱 Social : ...%
💸 Paid : ...%
📧 Email : ...%
🔗 Direct : ...%

**🎯 FACEBOOK ADS ROI**
💸 Ad Spend : ... FCFA
💰 Revenue Ads : ... FCFA  
📊 ROAS : ...x
📈 Trend : ↗️/↘️/→

**🌡️ HEAT MAPS**
🔥 Pages les + vues
🎯 Boutons les + cliqués  
📱 Devices préférés
⏰ Heures de pic

**⚡ DATA REFRESH**
Automatique via crons quotidiens + MCP
```

---

## 👥┃projets-clients
**Copier-coller et épingler :**

```
🏢 **TRIBAL AGENCY AFRICA** 🏢

**🌍 MISSION**
Branding • Sites web • Stratégie digitale pour l'Afrique

**📋 TEMPLATE PROJET**
**Client :** ...
**Service :** Site / Branding / Ads / Conseil
**Budget :** ... FCFA
**Timeline :** ... semaines
**Status :** Prospect / En cours / Livré / Facturé
**Deadlines :**
- [ ] Brief : ...
- [ ] Wireframes : ...
- [ ] Design : ...
- [ ] Dev : ...
- [ ] Testing : ...
- [ ] Go Live : ...

**💼 SERVICES**
🎨 Identité visuelle complète
💻 Sites web React/TypeScript
📱 Apps mobiles sur mesure
📊 Stratégie digitale 360°
📈 Marketing automation

**⚡ TOOLS**
• CRM : tribal-agency.db
• Facturation : comptabilité intégrée
• Files : cloud sécurisé
• Comms : WhatsApp Business
```

---

## 🎣┃leads
**Copier-coller et épingler :**

```
💎 **PIPELINE SALES** 💎

**🔥 PROSPECTS CHAUDS**
**Template lead :**
**Entreprise :** ...
**Contact :** ... (fonction)
**Besoin :** Site / Brand / Ads / Conseil
**Budget estimé :** ... FCFA
**Timeline :** ... mois
**Probability :** ...%
**Next action :** Call / Devis / Demo
**Source :** Référence / LinkedIn / Website

**📞 FOLLOW-UP CYCLE**
📧 J+1 : Email de remerciement + brochure
📱 J+3 : WhatsApp avec exemples similaires
📞 J+7 : Call qualification + brief
💼 J+10 : Devis personnalisé
🤝 J+14 : Négociation + closing

**📊 CONVERSION FUNNEL**
👀 Lead → 📞 Qualified → 💼 Proposal → 🤝 Client
Target : 30% → 60% → 40% = 7.2% global

**🤝 NETWORK**
• Chambres de commerce
• Events startup Abidjan
• LinkedIn Africa focus
• Partnerships agences
```