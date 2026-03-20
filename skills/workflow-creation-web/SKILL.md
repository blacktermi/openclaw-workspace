# Skill: Workflow Creation Web — Sites & Applications

## Vue d'ensemble

Service de creation de sites vitrine, e-commerce et applications web.
Budget typique: 200 000 - 1 500 000 FCFA.

## 7 Etapes

### 1. Briefing Client
- Recueil des besoins, objectifs et references du client
- **Livrables:** Cahier des charges, sitemap, user stories
- **Questions cles:**
  - Objectif du site (vitrine, e-commerce, SaaS, portail)
  - Public cible et personas
  - Fonctionnalites requises
  - References et sites inspires
  - Contenu existant (textes, images, videos)
  - Hebergement et nom de domaine
- **Validation:** Client valide le cahier des charges

### 2. Maquette & Design
- Wireframes, maquettes UI et validation visuelle
- **Livrables:** Wireframes (mobile + desktop), maquettes haute fidelite, prototype interactif
- **Outils:** Figma, Adobe XD, Tribal Studio (generation IA)
- **Process:**
  - Wireframes low-fi → validation structure
  - Maquettes high-fi → validation design
  - Prototype cliquable → validation parcours
- **Validation:** Client approuve le design final

### 3. Developpement
- Integration et developpement du site web
- **Stack:** React + TypeScript + Vite + TailwindCSS
- **Backend:** Express/Node.js si besoin (API, auth, CMS)
- **Process:**
  - Setup projet + structure
  - Integration pages (responsive mobile-first)
  - Developpement fonctionnalites
  - Integration API / backend
- **Outils:** VS Code, GitHub, Vercel/PM2

### 4. Contenu & Medias
- Integration des textes, images et videos
- **Livrables:** Site avec contenu reel (pas de Lorem Ipsum)
- **Process:**
  - Collecte contenu client
  - Redaction/adaptation des textes
  - Optimisation images (WebP, lazy loading)
  - Integration videos (YouTube/Vimeo embed ou self-hosted)
  - SEO on-page (meta, alt, structured data)

### 5. Tests & Corrections
- Tests responsive, performance et corrections de bugs
- **Checklist:**
  - [ ] Responsive: mobile, tablette, desktop
  - [ ] Cross-browser: Chrome, Safari, Firefox
  - [ ] Performance: Lighthouse > 90
  - [ ] Accessibilite: contraste, navigation clavier
  - [ ] Formulaires: validation, envoi email
  - [ ] Liens: aucun lien mort
  - [ ] Images: toutes chargent, bon poids
  - [ ] SEO: meta, sitemap.xml, robots.txt

### 6. Mise en Ligne
- Deploiement, configuration DNS et SSL
- **Process:**
  - Build production (pnpm build)
  - Deploy serveur (rsync vers /var/www/ ou Vercel)
  - Configuration DNS (A record, CNAME)
  - SSL Let's Encrypt (certbot)
  - Configuration Nginx (reverse proxy si backend)
  - PM2 pour le backend (si applicable)
  - Test en production
- **Monitoring:** Uptime, erreurs 5xx, performance

### 7. Formation & Livraison
- Formation client et remise des acces
- **Livrables:**
  - Acces admin (si CMS/dashboard)
  - Documentation utilisation (guide PDF ou video)
  - Codes source (GitHub repo si demande)
  - Acces hebergement et DNS
- **Formation:** 1h visio ou en personne
- **Post-livraison:** Maintenance 30 jours incluse

## Tarification Indicative

| Type | Prix (FCFA) |
|------|-------------|
| Landing page | 100 000 - 200 000 |
| Site vitrine (5-10 pages) | 200 000 - 500 000 |
| E-commerce | 500 000 - 1 000 000 |
| Application web (SaaS) | 1 000 000 - 3 000 000 |
| Maintenance mensuelle | 30 000 - 100 000 |
