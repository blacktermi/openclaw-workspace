# MEMORY.md - Akilion

## 2026-03-19 — INCIDENT CRITIQUE : Base de donnees tribal_lab videe

- **Cause** : `tribal-agency-intl-api` avait son propre schema Prisma (9 modeles `agency_intl_*`) pointant vers `tribal_lab` (meme DB que tribal-ops). Une commande `prisma migrate` a supprime les 79 autres tables.
- **Impact** : tribalprint.ci completement down pour les clients (uploads, commandes, tout casse). `[object Object]` affiche a l'ecran.
- **Resolution** : Restauration depuis backup quotidien (`/home/joseph/backups/daily-20260319_000001/`)
- **Regles ajoutees** : 5 regles Prisma critiques dans TOOLS.md + CLAUDE.md du monorepo. Jamais deux schemas Prisma sur la meme DB. Jamais `migrate dev` en prod. Backup avant toute migration. Apps satellites = DB separee.
- **CLAUDE.md du monorepo** contient deja un incident rsync --delete du 04/03/2026 (1786 fichiers clients perdus). Deux incidents majeurs documentes dans le meme fichier maintenant.
- **Fix devise Tribal Agency Intl** : Bug corrige — les pages ops n'etaient pas souscrites au store Zustand `useCurrency()`. 7 fichiers corriges.
- **Renommage** : Tribal Agency → Tribal Studio Ltd (nom indisponible au UK)

## 2026-03-20 — Objectifs & Vision Joseph

- **Objectif 2026** : Maximiser les revenus et s'expatrier à Dubaï
- **Tribal Studio Ltd** : Société créée au UK (renommée depuis Tribal Agency car nom indisponible)
- **Tribal Agency International** : `tribal-agency-intl-api` déployé sur le serveur (PM2, port dédié, DB PostgreSQL séparée `tribal_agency_intl`)
- **Domaines live** : tribalprint.ci, tribalagency.africa, tribal.enterprises, kaui.app
- **Projet off-shore/UK** : Structurer une entité pour que Tribal Agency devienne internationale
- **Automatisation calendrier mensuel** : Cron à créer — le 1er de chaque mois, générer toutes les tâches récurrentes dans Tribal Flow pour le mois entier

### Planning hebdo type (base pour le cron mensuel)
- **Lun/Jeu** : Dev matin (8h-12h) + Commandes→Imprimeur (14h-17h) + Salle (19h30)
- **Mar** : Dev toute la journée
- **Mer** : Souka Emballage matin + Dev après-midi + Salle (19h30)
- **Ven** : Souka Emballage matin + Dev/réflexion après-midi
- **Sam** : YouTube (tournage/montage) + Leg Day (19h30)
- **Dim** : YouTube (publish) + Leg Day (19h30)
- **Tous les jours** : WhatsApp
- **Dernier jour du mois** : Bilan mensuel

## 2026-03-06 — Setup complet

- 8 agents OpenClaw configures: Akilion (main), Ops, Dev, Marketing, Design, Electron, WhatsApp, Agency
- Tous sur claude-opus-4-6
- 15 skills au total (5 existantes + 10 nouvelles creees)
- Architecture serveur complete documentee (PM2, Nginx, 10+ domaines)
- Schema BDD explore: 60+ modeles Prisma, 2432 lignes
- Tous les projets locaux documentes (7 Electron apps, monorepo, Kaui SaaS, demos)
- Exploration complete du dossier /Volumes/Extreme SSD/Documents/Developper/
