# Skill: Tribal AutoCut — Adobe Premiere Pro Plugin

## Architecture

```
Tribal AutoCut/
  main.js              → Electron main process
  preload.js           → Context bridge
  renderer/
    index.html         → UI (4 modes)
    app.js             → Frontend logic, FFmpeg orchestration
    styles.css         → Dark theme Adobe-like
  cep/                 → CEP Extension (Premiere Pro)
    manifest.xml       → Extension manifest
    jsx/               → ExtendScript (Premiere Pro scripting)
      host.jsx         → Premiere Pro API calls
    index.html         → CEP panel UI
  ffmpeg/              → FFmpeg binary embarque
  package.json
```

## 4 Modes de Fonctionnement

### 1. Silence Removal (principal)
```
Input: video/audio file
→ FFmpeg analyse audio (silencedetect filter)
→ Detecte segments silencieux (threshold dB + duration)
→ Genere cut list (timestamps)
→ CEP applique les coupes dans Premiere Pro timeline
```

Parametres:
- `silenceThreshold`: -30 a -50 dB (defaut: -35dB)
- `minSilenceDuration`: 0.3 a 2.0 sec (defaut: 0.5s)
- `padding`: 0.05 a 0.3 sec (marge avant/apres)

### 2. Scene Detection
```
Input: video file
→ FFmpeg scene detection (scdet filter)
→ Detecte changements de scene (threshold)
→ Coupe automatique aux transitions
```

### 3. Beat Detection
```
Input: audio/video file
→ FFmpeg analyse audio (aubio/onset detection)
→ Detecte les beats musicaux
→ Synchronise les coupes sur les beats
```

### 4. Multi-Cam Switching
```
Input: multiple video files
→ Analyse audio sync entre cameras
→ Genere sequence multi-cam
→ Switch automatique base sur l'audio actif
```

## FFmpeg Commands Cles

```bash
# Silence detection
ffmpeg -i input.mp4 -af "silencedetect=noise=-35dB:d=0.5" -f null - 2>&1

# Scene detection
ffmpeg -i input.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1

# Extract audio for analysis
ffmpeg -i input.mp4 -vn -acodec pcm_s16le -ar 44100 output.wav

# Cut segment
ffmpeg -i input.mp4 -ss START -to END -c copy segment.mp4

# Concatenate segments
ffmpeg -f concat -safe 0 -i segments.txt -c copy output.mp4
```

## CEP Extension (Premiere Pro)

### ExtendScript API (jsx)
```javascript
// host.jsx — Premiere Pro scripting
function addCutAtTime(timeInSeconds) {
  var seq = app.project.activeSequence;
  var time = new Time();
  time.seconds = timeInSeconds;
  seq.setPlayerPosition(time.ticks);
  // razor at playhead
}

function importFile(filePath) {
  app.project.importFiles([filePath]);
}

function getActiveSequenceInfo() {
  var seq = app.project.activeSequence;
  return JSON.stringify({
    name: seq.name,
    duration: seq.end,
    tracks: seq.videoTracks.numTracks
  });
}
```

### CEP ↔ Electron Communication
```javascript
// CEP panel envoie les resultats a Electron via localhost
fetch('http://localhost:PORT/api/premiere/status', {
  method: 'POST',
  body: JSON.stringify({ action: 'cuts-applied', count: 42 })
});
```

## Build & Install

```bash
# Build Electron app
npm run build:mac-arm

# Installer extension CEP
# Copier dossier cep/ vers:
# macOS: ~/Library/Application Support/Adobe/CEP/extensions/com.tribal.autocut/
# Windows: %APPDATA%/Adobe/CEP/extensions/com.tribal.autocut/

# Mode debug CEP (desactiver signature)
defaults write com.adobe.CSXS.11 PlayerDebugMode 1
```

## Regles

1. FFmpeg doit etre embarque dans le bundle (pas de dependance systeme)
2. Traitement en background thread — jamais bloquer l'UI
3. Preview des coupes avant application dans Premiere
4. Toujours garder le fichier original intact
5. Les parametres de silence sont ajustables par l'utilisateur
6. Supporter les formats: MP4, MOV, MKV, WAV, MP3, AAC
