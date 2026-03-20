# Skill: Electron Apps — Build & Deploy

## Stack Commune

- Electron 33.3.1 + electron-builder 25.1.8
- Target: macOS ARM64 (apple silicon)
- Signing: non signe (dev interne)
- Auto-update: electron-updater via GitHub Releases

## Architecture Standard

```
main.js          → Main process (IPC, menus, tray, windows)
preload.js       → Context bridge, expose API au renderer
renderer/        → Frontend (HTML/CSS/JS ou React)
package.json     → Scripts build, electron-builder config
assets/          → Icones .icns, images
```

## Patterns Electron Tribal

### IPC Communication
```javascript
// main.js
ipcMain.handle('channel:action', async (event, data) => {
  // traitement main process
  return result;
});

// preload.js
contextBridge.exposeInMainWorld('api', {
  action: (data) => ipcRenderer.invoke('channel:action', data)
});

// renderer
const result = await window.api.action(data);
```

### WebView (WhatsApp Manager pattern)
```javascript
// Pour les apps qui wrappent des sites web
const webview = document.createElement('webview');
webview.setAttribute('preload', './wa-preload.js');
webview.setAttribute('partition', `persist:account-${id}`);
// partition isole cookies/storage par compte
```

### Tray + Background
```javascript
const tray = new Tray(iconPath);
tray.setContextMenu(Menu.buildFromTemplate([
  { label: 'Ouvrir', click: () => mainWindow.show() },
  { label: 'Quitter', click: () => app.quit() }
]));
mainWindow.on('close', (e) => {
  e.preventDefault();
  mainWindow.hide(); // reste dans le tray
});
```

## Build Commands

```bash
# macOS universal
npm run build:dmg

# macOS ARM64 seulement
npm run build:mac-arm
npx electron-builder --mac --arm64

# Windows
npm run build:win
npx electron-builder --win --x64
```

## electron-builder Config (package.json)

```json
{
  "build": {
    "appId": "com.tribal.appname",
    "productName": "App Name",
    "mac": {
      "target": [{ "target": "dmg", "arch": ["arm64"] }],
      "icon": "assets/icon.icns",
      "category": "public.app-category.productivity"
    },
    "win": {
      "target": "nsis",
      "icon": "assets/icon.ico"
    },
    "files": ["main.js", "preload.js", "renderer/**", "assets/**", "node_modules/**"],
    "extraResources": ["resources/**"]
  }
}
```

## Inventaire Apps (7 + 1 plugin)

| App | AppID | Port/Specifique |
|-----|-------|-----------------|
| Tribal Flow | com.tribal.flow | Express :3847, MCP :3848 |
| Tribal AutoCut | com.tribal.autocut | FFmpeg, CEP Premiere |
| WhatsApp Manager | com.tribal.whatsapp | WebViews, DOM scraping |
| Tribal Ops Desktop | com.tribal.ops | Wrap webapp |
| Tribal Studio | com.tribal.studio | Fal.ai generation |
| Tribal Store | com.tribal.store | Wrap webapp |
| Image Resizer | com.tribal.resizer | Sharp/Jimp batch |

## Debugging

```bash
# Lancer en mode dev avec DevTools
npx electron . --inspect
# ou
npm start

# Logs main process
console.log() → Terminal

# Logs renderer
DevTools Console (Cmd+Alt+I)

# Rebuild native modules
npx electron-rebuild
```

## Regles

1. Toujours tester sur macOS ARM64 avant build
2. Ne jamais hardcoder les chemins — utiliser `app.getPath()`
3. Preload obligatoire — jamais `nodeIntegration: true`
4. `contextIsolation: true` toujours
5. Les fichiers utilisateur dans `app.getPath('userData')`
6. Les assets embarques dans `process.resourcesPath`
