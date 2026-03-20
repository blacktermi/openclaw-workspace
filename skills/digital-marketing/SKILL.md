---
name: digital-marketing
description: "Skill de marketing digital, publicité Meta (Facebook/Instagram Ads), stratégie de contenu et growth pour Tribal Enterprises. Utilise ce skill quand l'utilisateur demande de créer une stratégie Meta Ads, un calendrier éditorial, un brief publicitaire, une analyse de campagne, un plan de contenu, des copies pour ads, ou tout livrable marketing. Déclenche aussi pour ROI/ROAS, CPM, CPC, audience targeting, A/B testing, funnels de vente, WhatsApp marketing, newsletters Brevo, ou analyse de performances. 'Fais-moi une pub' ou 'comment je scale mes ads' doit déclencher ce skill."
---

# Digital Marketing — Meta Ads, Contenu & Growth

Ce skill guide la création de stratégies marketing digital et de campagnes publicitaires pour l'écosystème Tribal Enterprises, avec un focus sur le marché ivoirien et ouest-africain.

## Contexte marketing Tribal

Joseph utilise principalement Meta Ads (Facebook + Instagram) pour acquérir des clients pour Tribal Print, Jericho et les autres marques. Le stack marketing inclut :
- **Meta Business Suite** — Gestion des campagnes pub
- **WhatsApp Business API** — Canal de conversion et SAV principal
- **Brevo** — Newsletters et email marketing
- **Tribal Ops** — Analytics internes, suivi ROAS réel

Le marché cible est principalement Abidjan et les grandes villes ivoiriennes, avec une expansion possible sur Dakar, Douala, et la diaspora.

## Stratégie Meta Ads

### Structure de campagne recommandée

```
CAMPAGNE (Objectif)
├── Ad Set 1 — Audience A (Lookalike clients existants)
│   ├── Ad 1 — Visuel produit
│   ├── Ad 2 — Témoignage client
│   └── Ad 3 — Avant/après
├── Ad Set 2 — Audience B (Intérêts ciblés)
│   ├── Ad 1 — Vidéo process
│   └── Ad 2 — Offre promo
└── Ad Set 3 — Retargeting (visiteurs site + interactions)
    ├── Ad 1 — Rappel panier
    └── Ad 2 — Avis clients
```

### Règles de budget

- **Test** : 2 000 - 5 000 FCFA/jour par ad set minimum
- **Scale** : Augmenter de 20% max tous les 3 jours (jamais doubler d'un coup)
- **Kill** : Couper un ad set après 2x le coût par résultat cible sans conversion
- **ROAS cible** : minimum 3x (1 FCFA dépensé = 3 FCFA de revenus)

### KPIs à surveiller

| Métrique | Bon | Moyen | Mauvais |
|----------|-----|-------|---------|
| CPM (Côte d'Ivoire) | < 1 500 FCFA | 1 500-3 000 | > 3 000 |
| CPC (lien) | < 100 FCFA | 100-250 | > 250 |
| CTR | > 2% | 1-2% | < 1% |
| Taux de conversion | > 5% | 2-5% | < 2% |
| ROAS | > 4x | 2-4x | < 2x |

## Copies publicitaires

### Structure d'une copy efficace (AIDA adapté Afrique)

1. **Accroche** — Question ou affirmation qui arrête le scroll (en français courant, pas de jargon)
2. **Problème** — Identifier la douleur du client
3. **Solution** — Présenter le produit/service comme la réponse
4. **Preuve** — Témoignage, chiffre, ou visuel avant/après
5. **CTA** — Action claire ("Écris-nous sur WhatsApp", "Commande maintenant")

### Exemples par marque

**Tribal Print :**
```
🖨️ Tu cherches une impression PARFAITE pour ton événement ?

Chez Tribal Print, on imprime tes visuels en qualité pro :
✅ Bâches grand format
✅ Flyers et cartes de visite
✅ Kakémonos et roll-ups

📲 Envoie-nous ton fichier sur WhatsApp, devis gratuit en 5 minutes.
```

**Muslim Print :**
```
🕌 Sublimez vos événements religieux avec des impressions de qualité

Invitations Maoulid, banderoles mosquée, calendriers islamiques...
Muslim Print, l'imprimerie qui respecte vos valeurs.

📲 Contactez-nous maintenant
```

### Règles de rédaction
- Écrire en français simple (pas de français soutenu)
- Utiliser des émojis avec parcimonie (2-3 par post max)
- Toujours inclure un CTA WhatsApp (c'est le canal roi en CI)
- Adapter le ton à la marque (professionnel pour Tribal Print, chaleureux pour Muslim Print)

## Calendrier éditorial

### Structure hebdomadaire type

| Jour | Type de contenu | Plateforme |
|------|----------------|------------|
| Lundi | Coulisses / process | Instagram Stories |
| Mardi | Produit + prix | Facebook + Instagram |
| Mercredi | Témoignage client | Facebook |
| Jeudi | Astuce / valeur éducative | Instagram Carousel |
| Vendredi | Offre promo weekend | Facebook + Instagram + WhatsApp Status |
| Samedi | Résultat / avant-après | Instagram Reels |

### Cascade de contenu

Pour maximiser un seul tournage/contenu source :

```
1 Vidéo YouTube (longue) →
  → 3 Shorts/Reels (extraits)
  → 1 Carrousel Instagram (points clés)
  → 1 Post Facebook (résumé texte)
  → 1 Post X/Twitter (citation marquante)
  → 1 Post Threads
  → 3-5 Stories (behind the scenes)
```

## Analyse de campagne

Quand on analyse les performances, structurer ainsi :

### Template de rapport

```
PÉRIODE : [dates]
BUDGET DÉPENSÉ : [montant] FCFA
REVENUS GÉNÉRÉS : [montant] FCFA
ROAS RÉEL : [ratio]x

TOP PERFORMERS :
1. [Ad name] — ROAS [x], [n] conversions
2. [Ad name] — ROAS [x], [n] conversions

À COUPER :
1. [Ad name] — ROAS [x], raison
2. [Ad name] — ROAS [x], raison

RECOMMANDATIONS :
- [action 1]
- [action 2]
- [action 3]
```

## Outils disponibles via MCP

Les outils `campaign_performance`, `ad_spend_report`, `roi_attribution`, et `newsletter_stats` permettent de récupérer les données réelles directement. Toujours croiser les données Meta avec les revenus réels dans Tribal Ops pour le ROAS vrai (pas celui que Meta affiche, qui est souvent surestimé).
