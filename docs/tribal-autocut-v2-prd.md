# PRD — Tribal Autocut v2
## Pipeline de montage vidéo automatisé par IA

**Version:** 1.0
**Date:** 21 Mars 2026
**Auteur:** Akilion pour Joseph Kakou
**Statut:** Draft

---

## 1. Vision

Transformer une vidéo brute (face cam YouTube, contenu Tribal) en vidéo montée automatiquement — sans renommage manuel, sans Premiere Pro. Pipeline 100% local, piloté par IA.

**Input:** Vidéo brute (1 fichier) + B-roll optionnel (dossier)
**Output:** Vidéo montée, exportée en MP4 (prête à upload)

---

## 2. Workflow utilisateur

```
┌─────────────────────────────────────────────────────┐
│  1. Joseph filme sa vidéo (face cam, 10-30 min)     │
│  2. Glisse le fichier dans le dossier d'entrée      │
│  3. (Optionnel) Ajoute du b-roll dans /broll/       │
│  4. Lance la commande: tribal-autocut process        │
│  5. L'IA transcrit, analyse, génère le montage      │
│  6. Remotion render la vidéo finale                  │
│  7. Preview → ajustements si nécessaire → export     │
└─────────────────────────────────────────────────────┘
```

**Temps estimé:** 5-15 min de processing pour une vidéo de 10 min (selon GPU)

---

## 3. Architecture technique

### 3.1 Stack

| Composant | Techno | Pourquoi |
|-----------|--------|----------|
| **Transcription** | Whisper.cpp (local) | Gratuit, rapide, fonctionne offline, supporte le français |
| **Analyse & Découpe IA** | Claude API (via OpenRouter) | Meilleure compréhension du contexte, génère le script de montage |
| **Montage & Render** | Remotion (React/TSX) | Dans le stack Joseph, programmatique, prévisualisation web |
| **Détection silences** | FFmpeg (local) | Natif, rapide, coupe les blancs automatiquement |
| **CLI** | Node.js + Commander | Cohérent avec le stack existant |
| **UI Preview** | Remotion Studio (web local) | Preview avant export, ajustements visuels |

### 3.2 Schéma pipeline

```
Vidéo brute (.mp4/.mov)
    │
    ├──► FFmpeg: Extraction audio (.wav)
    │
    ├──► Whisper.cpp: Transcription + timestamps
    │       → transcript.json (mot par mot avec timecodes)
    │
    ├──► FFmpeg: Détection silences > 1.5s
    │       → silences.json
    │
    ├──► Claude API: Analyse & Structure
    │       Input: transcript.json + silences.json + template choisi
    │       Output: montage-script.json
    │       {
    │         "segments": [
    │           { "start": 0, "end": 15, "type": "intro", "keep": true },
    │           { "start": 15, "end": 18, "type": "silence", "keep": false },
    │           { "start": 18, "end": 45, "type": "point_1", "keep": true, "broll": "product-shot.mp4" },
    │           ...
    │         ],
    │         "captions": [...],
    │         "music": "upbeat",
    │         "transitions": "cut"
    │       }
    │
    ├──► Générateur TSX: Convertit montage-script.json → composition Remotion
    │
    └──► Remotion Render: Export MP4 final
            (GPU accéléré si dispo)
```

### 3.3 Structure du projet

```
tribal-autocut/
├── src/
│   ├── cli/
│   │   └── index.ts              # CLI principal (tribal-autocut)
│   ├── pipeline/
│   │   ├── extract-audio.ts      # FFmpeg: vidéo → audio
│   │   ├── transcribe.ts         # Whisper.cpp: audio → transcript
│   │   ├── detect-silences.ts    # FFmpeg: détection silences
│   │   ├── analyze.ts            # Claude: transcript → montage-script
│   │   └── generate-composition.ts # Script → TSX Remotion
│   ├── remotion/
│   │   ├── Root.tsx              # Composition racine
│   │   ├── components/
│   │   │   ├── VideoSegment.tsx  # Clip vidéo avec timing
│   │   │   ├── Caption.tsx       # Sous-titres animés
│   │   │   ├── Transition.tsx    # Transitions entre segments
│   │   │   ├── BRoll.tsx         # Overlay b-roll
│   │   │   └── Intro.tsx         # Templates intro/outro
│   │   └── templates/
│   │       ├── youtube-long.ts   # Template YouTube classique
│   │       ├── youtube-short.ts  # Template Shorts/Reels
│   │       └── tribal-promo.ts   # Template pub Tribal
│   ├── config/
│   │   └── defaults.ts          # Config par défaut
│   └── utils/
│       ├── ffmpeg.ts            # Helpers FFmpeg
│       └── files.ts             # Gestion fichiers I/O
├── templates/                    # Prompts Claude par type de vidéo
│   ├── youtube-tutorial.md
│   ├── youtube-vlog.md
│   └── promo-product.md
├── package.json
├── tsconfig.json
└── remotion.config.ts
```

---

## 4. Templates de montage

### 4.1 YouTube Long (8-15 min)
- Hook (0-30s) — extrait le moment le plus accrocheur
- Intro branding (3s)
- Contenu structuré (chapitres auto-détectés)
- Sous-titres dynamiques (style hormozi)
- B-roll intercalé aux moments clés
- CTA + Outro

### 4.2 YouTube Shorts / Reels (< 60s)
- Extraction automatique du meilleur moment
- Format vertical (crop 9:16)
- Sous-titres gros, centrés
- Rythme rapide (cuts < 3s)

### 4.3 Promo Tribal (15-30s)
- Produit centré
- Textes animés (prix, features)
- Musique énergique
- Logo + CTA fin

---

## 5. Commandes CLI

```bash
# Monter une vidéo YouTube
tribal-autocut process video.mp4 --template youtube-long

# Avec b-roll
tribal-autocut process video.mp4 --template youtube-long --broll ./broll/

# Générer un Short à partir d'un long
tribal-autocut shorts video.mp4 --count 3

# Preview dans le navigateur (Remotion Studio)
tribal-autocut preview video.mp4

# Juste transcrire
tribal-autocut transcribe video.mp4

# Lister les templates
tribal-autocut templates
```

---

## 6. Dépendances locales

### À installer sur le Mac

| Outil | Installation | Taille |
|-------|-------------|--------|
| **FFmpeg** | `brew install ffmpeg` | ~80 MB (probablement déjà installé) |
| **Whisper.cpp** | `brew install whisper-cpp` | ~50 MB + modèle |
| **Modèle Whisper** | `large-v3` recommandé pour le français | ~3 GB |
| **Remotion** | `npm i remotion @remotion/cli` | ~150 MB node_modules |
| **Node.js** | Déjà installé (v24) | ✅ |

**Total espace disque:** ~3.5 GB (principalement le modèle Whisper)
**RAM recommandée:** 8 GB minimum (16 GB idéal pour render Remotion)

### API externe (seul coût)

| Service | Usage | Coût estimé |
|---------|-------|-------------|
| **Claude API** (via OpenRouter) | Analyse transcription + génération script montage | ~$0.05-0.15 par vidéo |

**Tout le reste tourne en local.** Pas d'upload cloud, pas d'abonnement.

---

## 7. Phases de développement

### Phase 1 — MVP (2-3 jours)
- [ ] Setup projet Remotion + CLI basique
- [ ] Pipeline: extraction audio → transcription Whisper
- [ ] Pipeline: détection silences FFmpeg
- [ ] Intégration Claude pour analyse transcript
- [ ] Template YouTube Long basique (cuts + silences supprimés)
- [ ] Render MP4

**Résultat:** Vidéo brute → vidéo montée automatiquement (cuts basiques)

### Phase 2 — Sous-titres & B-roll (2 jours)
- [ ] Sous-titres animés (style hormozi/caption)
- [ ] Système de b-roll automatique (dossier → insertion aux bons moments)
- [ ] Transitions entre segments
- [ ] Intro/outro template

**Résultat:** Montage plus pro avec sous-titres et b-roll

### Phase 3 — Shorts & Templates (2 jours)
- [ ] Extraction automatique de Shorts depuis un long format
- [ ] Crop 9:16 intelligent (détection visage)
- [ ] Template Shorts/Reels
- [ ] Template Promo Tribal
- [ ] Preview Remotion Studio amélioré

**Résultat:** Pipeline complet multi-format

### Phase 4 — Intégration Tribal Flow (optionnel)
- [ ] API endpoint dans Tribal Flow pour trigger le pipeline
- [ ] Dashboard web pour gérer les projets vidéo
- [ ] Upload direct vers YouTube via API
- [ ] Historique des renders

---

## 8. Exemple concret

Joseph filme une vidéo "Comment créer un t-shirt personnalisé" (12 min).

```bash
tribal-autocut process tournage-tshirt.mp4 --template youtube-long --broll ./broll-imprimerie/
```

**Ce qui se passe automatiquement:**
1. Audio extrait (2s)
2. Transcription française complète avec timestamps (30s)
3. 14 silences détectés et marqués (1s)
4. Claude analyse et structure:
   - Hook: "Regardez ce résultat!" (extrait à 8:42)
   - Intro: 0:00-0:25 (nettoyé)
   - Chapitre 1: Choix du design (1:30-3:45)
   - Chapitre 2: Impression (4:00-7:20) → b-roll imprimante inséré
   - Chapitre 3: Résultat (7:30-10:00)
   - CTA: 10:00-10:30
   - Silences coupés, hésitations nettoyées
5. Sous-titres générés sur les moments clés
6. Remotion render → `output/tournage-tshirt-final.mp4` (8 min, montée)

**Temps total:** ~3-5 minutes
**Temps économisé:** ~2-4 heures de montage manuel

---

## 9. Risques & Limites

| Risque | Mitigation |
|--------|-----------|
| Whisper imprécis en français ivoirien | Utiliser le modèle `large-v3`, ajouter un prompt contextuel |
| Claude coupe mal les segments | Toujours preview avant export, ajustement via Remotion Studio |
| Render lent sans GPU | Remotion supporte le render par frame, parallélisable |
| B-roll mal placé | L'IA propose, tu valides dans le preview |

---

## 10. Décision à prendre

**Whisper.cpp vs Deepgram vs Groq Whisper ?**
- **Whisper.cpp** : 100% local, gratuit, mais plus lent (~1x temps réel)
- **Groq Whisper** : API ultra-rapide (10s pour 10min), quasi-gratuit ($0.001/min), mais online
- **Deepgram** : Meilleur en français, payant ($0.01/min)

**Recommandation:** Commencer avec **Whisper.cpp local** (offline, gratuit). Si trop lent, switcher vers Groq Whisper (quasi-gratuit, 100x plus rapide).

---

*Document vivant — sera mis à jour au fur et à mesure du développement.*
