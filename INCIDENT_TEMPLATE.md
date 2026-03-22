# INCIDENT_TEMPLATE.md - Documentation Standardisée

## 📋 Template Incident/Bug Report

```markdown
# [INCIDENT-YYYY-MM-DD] Titre descriptif

## 🚨 Détection
- **Date/Heure** : YYYY-MM-DD HH:MM UTC
- **Détecté par** : Agent/Humain/Monitoring
- **Criticité** : CRITIQUE/ÉLEVÉE/MOYENNE/FAIBLE
- **Impact** : Description impact business/technique

## 🔍 Diagnostic
- **Cause racine** : Explication technique précise
- **Symptômes** : Ce qui était cassé/visible
- **Logs/Erreurs** : Extraits pertinents
- **Reproduction** : Étapes pour reproduire

## 🔧 Resolution 
- **Actions effectuées** : Liste détaillée des corrections
- **Fichiers modifiés** : Paths complets + backup locations
- **Tests validation** : Preuves que le fix fonctionne
- **Durée downtime** : Si applicable

## 📚 Prévention Récurrence
- **Monitoring ajouté** : Alertes/checks pour détecter
- **Documentation mise à jour** : Runbooks/procedures
- **Automatisation** : Scripts/crons pour éviter répétition
- **Formation** : Connaissances à retenir

## 📊 Métriques Post-Incident
- **MTTR** : Mean Time To Recovery
- **MTBF** : Mean Time Between Failures  
- **Lessons learned** : 3 points clés

## 🔗 Liens
- **GitHub Issue** : #XXX
- **PR Fix** : #XXX
- **Monitoring** : Dashboard/alerts URLs
- **Related incidents** : Liens vers incidents similaires
```

## 🤖 Template pour Agents

Chaque fois qu'un incident est traité :
1. **Copier template** 
2. **Remplir détails**
3. **Créer GitHub issue** avec le contenu
4. **Commit + Push** sur tribal-lab repo
5. **Fermer issue** avec référence commit
6. **Mettre à jour runbooks** si nécessaire

Date: {DATE}  
Agent: {AGENT_NAME}  
Incident ID: INCIDENT-{YYYY-MM-DD}-{COUNTER}