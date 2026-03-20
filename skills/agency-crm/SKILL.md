# Skill: Agency CRM — Pipeline & Gestion Clients

## Pipeline Commercial

```
Lead → Contact → Briefing → Devis → Negociation → Projet → Livraison
```

### Statuts Lead
- **NOUVEAU** — Premier contact, pas encore traite
- **EN_COURS** — En discussion, qualification en cours
- **DEVIS_ENVOYE** — Devis transmis au client
- **NEGOCIE** — Devis en negociation (prix, scope, delais)
- **CONVERTI** — Lead converti en projet actif
- **REFUSE** — Client a refuse / pas de suite
- **ARCHIVE** — Dossier clos

### Conversion Lead → Projet
```
1. Qualifier le lead (besoin, budget, timeline)
2. Creer un briefing detaille
3. Generer un devis (POST /quotes)
4. Envoyer le devis (POST /quotes/:id/send)
5. Si accepte: convertir en projet (POST /quotes/:id/convert-to-project)
6. Le workflow 7 etapes demarre automatiquement
```

## Gestion Projets

### Structure Projet
```typescript
{
  refNumber: "TAA-2026-0042",
  name: "Branding Entreprise X",
  service: AgencyService,      // branding | web | entreprise
  status: "EN_COURS",
  budget: 500000,              // FCFA
  spent: 250000,
  startDate: "2026-03-01",
  deadline: "2026-04-15",
  steps: AgencyProjectStep[],  // 7 etapes workflow
  payments: AgencyPayment[],
  messages: AgencyMessage[],
  clientToken: "abc123..."     // Acces portail client
}
```

### Paiements
```typescript
type PaymentType = 'DEPOSIT' | 'MILESTONE' | 'FINAL'

// Regles:
// - Acompte minimum 50% avant demarrage
// - Paiements jalons apres validation etape
// - Solde a la livraison finale
// - Methodes: Orange Money, Wave, virement
```

## Prospection Automatisee

### Scraper Google/Maps
```
POST /prospects/scrape
Body: {
  query: "restaurant abidjan",     // Recherche Google/Maps
  location: "Abidjan",
  maxResults: 50
}
→ Retourne: nom, telephone, email, site web, adresse, note Google
```

### Enrichissement
```
- Verification site web (isUsefulWebsite)
- Extraction emails/telephones
- Score de pertinence
- Export CSV pour campagnes
```

## Communication Client

### Portail Client (token)
- Le client recoit un lien unique: tribalagency.africa/projet/{token}
- Il voit: avancement workflow, messages, factures
- Il peut: envoyer des messages, valider des etapes

### Emails Automatiques
| Declencheur | Template |
|-------------|----------|
| Premier contact | Lead contacte |
| Devis genere | Devis envoye (avec lien) |
| Paiement recu | Acompte recu |
| Projet demarre | Acces projet (token) |
| Etape terminee | Etape completee |
| Nouveau message | Notification message |

## KPIs a Suivre

- Nombre de leads / mois
- Taux de conversion lead → projet
- CA total et par service
- Panier moyen par type de projet
- Delai moyen de livraison
- Taux de recouvrement (factures payees vs emises)
- Nombre de prospects scrapes et convertis

## Regles

1. Toujours qualifier un lead avant d'envoyer un devis
2. Devis valide 30 jours — relancer si pas de reponse
3. Acompte 50% obligatoire avant de demarrer
4. Chaque changement de statut = email au client
5. Les prospects scrapes doivent etre valides avant contact
6. Portfolio: toujours mettre a jour apres livraison projet
