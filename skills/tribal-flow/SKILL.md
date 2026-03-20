# Skill: Tribal Flow — Content Command Center

## Architecture

```
Tribal Flow/
  main.js           → Electron main + IPC handlers
  preload.js        → Context bridge
  renderer/
    index.html      → UI principale
    app.js          → Frontend logic
    styles.css      → Dark theme
  server/
    server.js       → Express backend (:3847)
    mcp-server.js   → MCP Server (:3848, 30+ tools)
    database.js     → SQLite via better-sqlite3
    routes/         → API REST routes
  package.json
```

## Express Backend (port 3847)

### Routes API
- `GET/POST /api/projects` — Projets (CRUD)
- `GET/POST /api/tasks` — Taches avec checklist
- `GET/POST /api/ideas` — Capture idees
- `GET/POST /api/timer` — Sessions pomodoro/timer
- `GET /api/calendar` — Vue calendrier
- `GET /api/stats` — Statistiques globales
- `GET /api/quests` — Quetes gamification
- `POST /api/quests/:id/complete` — Completer quete
- `POST /api/xp/add` — Ajouter XP

### Database SQLite
```sql
-- Tables principales
projects (id, name, description, status, color, created_at, updated_at)
tasks (id, project_id, title, description, priority, status, due_date, checklist)
ideas (id, title, content, tags, created_at)
timer_sessions (id, task_id, duration, type, started_at, ended_at)
quests (id, title, description, xp_reward, completed)
user_profile (id, username, level, xp, total_xp)
settings (key, value)
```

## MCP Server (port 3848)

30+ outils exposes via Model Context Protocol:
- `get_projects`, `create_project`, `update_project`, `delete_project`
- `get_tasks`, `create_task`, `update_task`, `delete_task`
- `toggle_checklist` — cocher/decocher item checklist
- `get_ideas`, `create_idea`, `delete_idea`
- `get_timer_sessions`, `create_timer_session`
- `get_calendar` — evenements calendrier
- `get_stats` — dashboard stats
- `get_quests`, `complete_quest`
- `add_xp` — gamification XP
- `get_profile` — profil utilisateur
- `get_settings`, `update_settings`
- `update_project_status` — changer statut projet
- `search_content` — recherche globale

## Gamification

- Systeme XP et niveaux
- Quetes completables avec recompenses XP
- Profil utilisateur avec progression
- Stats de productivite (temps, taches, projets)

## Patterns Code

### IPC Main ↔ Renderer
```javascript
// main.js
ipcMain.handle('flow:get-projects', async () => {
  const res = await fetch('http://localhost:3847/api/projects');
  return res.json();
});

// preload.js
contextBridge.exposeInMainWorld('flow', {
  getProjects: () => ipcRenderer.invoke('flow:get-projects')
});
```

### Timer/Pomodoro
```javascript
// Session timer avec tracking
const session = {
  task_id: taskId,
  duration: 25 * 60, // 25 min pomodoro
  type: 'pomodoro',
  started_at: new Date().toISOString()
};
```

## Regles

1. Le serveur Express demarre automatiquement au lancement Electron
2. MCP server ecoute sur port 3848 — ne pas changer (configure dans Claude)
3. SQLite local — pas de migration externe
4. Le frontend communique via IPC, jamais directement au serveur
5. Les quetes et XP sont locales — pas de sync cloud
