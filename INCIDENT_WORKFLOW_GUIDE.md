# 📋 GUIDE - Workflow Incident/Bug → GitHub

## 🎯 Objectif
**Chaque bug/incident traité doit être documenté systématiquement pour éviter la récurrence et assurer la traçabilité.**

---

## 🤖 Pour les Agents (OBLIGATOIRE)

### Quand un incident/bug est détecté et traité :

#### 1. **Créer documentation incident**
```bash
./scripts/incident-workflow.sh "Titre incident descriptif" "CRITIQUE"
# Criticité: CRITIQUE|ELEVEE|MOYENNE|FAIBLE
```

#### 2. **Compléter détails** dans fichier généré
- Cause racine technique précise
- Actions correctives effectuées  
- Tests de validation
- Mesures prévention récurrence

#### 3. **Push vers GitHub**
```bash
./scripts/push-incident.sh "INCIDENT-2026-03-22-XXXXXX"
```

---

## 🏗️ Structure Créée

```
/
├── INCIDENT_TEMPLATE.md           # Template standardisé
├── INCIDENT_WORKFLOW_GUIDE.md     # Ce guide
├── incidents/                     # Dossier incidents documentés
│   └── INCIDENT-2026-03-22-213000.md  # Exemple backup security
└── scripts/
    ├── incident-workflow.sh       # Création incident
    └── push-incident.sh          # GitHub push + issue
```

---

## 📋 Template Sections (à remplir obligatoirement)

### **🚨 Détection**
- Date/heure précise
- Qui/quoi a détecté (agent, humain, monitoring)
- Criticité business
- Impact utilisateurs

### **🔍 Diagnostic** 
- **Cause racine** (pas juste symptôme)
- Logs/erreurs pertinents
- Étapes reproduction

### **🔧 Resolution**
- Actions exactes effectuées
- Fichiers modifiés (avec backups)
- Tests validation que ça marche

### **📚 Prévention Récurrence** ⭐ **LE PLUS IMPORTANT**
- Monitoring/alertes ajoutés
- Documentation/runbooks mis à jour  
- Automatisation pour éviter répétition
- Formation/knowledge à retenir

---

## 🔄 Workflow Automatique

1. **Agent détecte** incident/bug
2. **Agent traite** et corrige  
3. **Agent documente** avec `incident-workflow.sh`
4. **Agent push** avec `push-incident.sh`
5. **GitHub issue** créée automatiquement
6. **Traçabilité** complète assurée

---

## ✅ Avantages Système

### **🛡️ Sécurité**
- Zéro récurrence incidents documentés
- Audit trail complet
- Knowledge base cumulative

### **📈 Efficacité** 
- Template standardisé = speed
- Automation GitHub = moins effort manuel
- Searchable incident database

### **🎯 Business**
- MTTR réduit sur incidents similaires  
- Proof compliance/sécurité
- Formation équipe basée sur real incidents

---

## 🚨 RÈGLES AGENTS

### **OBLIGATOIRE pour :**
- Incidents sécurité (toujours CRITIQUE)
- Database issues/corruptions
- Service downtime
- Performance dégradations significatives
- Configuration errors avec impact business

### **RECOMMANDÉ pour :**
- Bugs reproductibles fixés
- Optimisations performance
- Refactorings majeurs
- Dependency updates avec issues

### **FACULTATIF pour :**
- Typos documentation
- Cosmetic UI changes
- Minor config adjustments

---

## 🎯 Exemple Complet 

**Incident traité aujourd'hui :** `INCIDENT-2026-03-22-213000.md`
- ✅ Bug: PGPASSWORD hardcodé (CRITIQUE)
- ✅ Fix: .pgpass sécurisé + monitoring Discord
- ✅ Prevention: Template + automation + guidelines
- ✅ GitHub: Issue + commit pushed  

**Résultat :** Vulnérabilité critique → mitigée, plus jamais récurrence

---

## 🚀 Next Steps

1. **Joseph** : Valider ce système et l'ajuster si nécessaire
2. **Tous agents** : Utiliser systématiquement pour incidents futurs  
3. **Monthly review** : Analyser patterns incidents pour améliorer infrastructure
4. **GitHub CLI setup** : Automatiser complètement creation issues

**🎯 Goal :** Zero incident récurrence + Maximum learning from failures

Date: 2026-03-22  
Créé par: Agent Akilion (Security Coordinator)