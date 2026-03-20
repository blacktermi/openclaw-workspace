# Skill: Kaui — SaaS Multi-Tenant Delivery Management

## Architecture

```
Kaui/
  client/              → React frontend (Vite)
    src/
      components/      → UI composants
      pages/           → Routes
      hooks/           → React hooks
      stores/          → Zustand state
      App.tsx
  server/              → Express backend
    src/
      controllers/     → Route handlers
      middleware/       → Auth, tenant isolation
      routes/          → Express routes
      services/        → Business logic
      prisma/
        schema.prisma  → Multi-tenant schema
        migrations/
      server.ts        → Entry point
  package.json
```

## Multi-Tenancy

### Strategie: Schema-based isolation
```typescript
// Chaque tenant a son propre contexte Prisma
// Middleware extrait le tenant depuis le JWT ou subdomain

function tenantMiddleware(req, res, next) {
  const tenantId = req.user?.tenantId || extractFromSubdomain(req);
  if (!tenantId) return res.status(401).json({ error: 'Tenant required' });
  req.tenantId = tenantId;
  next();
}

// Toutes les queries filtrent par tenantId
const orders = await prisma.order.findMany({
  where: { tenantId: req.tenantId, ...filters }
});
```

### Schema Prisma (tables cles)
```prisma
model Tenant {
  id        String   @id @default(uuid())
  name      String
  slug      String   @unique  // subdomain
  plan      Plan     @default(FREE)
  users     User[]
  orders    Order[]
  drivers   Driver[]
  customers Customer[]
  settings  TenantSettings?
}

model User {
  id        String   @id @default(uuid())
  email     String
  role      Role     // ADMIN, MANAGER, DISPATCHER, DRIVER
  tenantId  String
  tenant    Tenant   @relation(fields: [tenantId], references: [id])
}

model Order {
  id          String      @id @default(uuid())
  reference   String
  status      OrderStatus
  customer    Customer    @relation(...)
  driver      Driver?     @relation(...)
  items       OrderItem[]
  tenantId    String
  tenant      Tenant      @relation(fields: [tenantId], references: [id])
  pickupAddr  String
  deliveryAddr String
  scheduledAt DateTime?
  deliveredAt DateTime?
}

model Driver {
  id        String   @id @default(uuid())
  name      String
  phone     String
  status    DriverStatus  // AVAILABLE, BUSY, OFFLINE
  location  Json?         // { lat, lng }
  tenantId  String
  tenant    Tenant   @relation(fields: [tenantId], references: [id])
}
```

## API Routes

```
# Auth
POST /api/auth/register     → Creer tenant + admin
POST /api/auth/login        → JWT token
POST /api/auth/invite       → Inviter utilisateur

# Orders
GET    /api/orders           → Liste (filtres, pagination)
POST   /api/orders           → Creer commande
PATCH  /api/orders/:id       → Modifier
PATCH  /api/orders/:id/status → Changer statut
POST   /api/orders/:id/assign → Assigner livreur

# Drivers
GET    /api/drivers          → Liste livreurs
PATCH  /api/drivers/:id/status → Changer disponibilite
GET    /api/drivers/:id/location → Position GPS

# Customers
GET    /api/customers        → Liste clients
POST   /api/customers        → Ajouter client

# Analytics
GET    /api/analytics/dashboard → Stats globales
GET    /api/analytics/drivers   → Performance livreurs
GET    /api/analytics/revenue   → Revenus par periode

# Settings
GET    /api/settings         → Config tenant
PATCH  /api/settings         → Modifier config
```

## Frontend Pages

- `/dashboard` — Vue d'ensemble (commandes actives, stats, carte)
- `/orders` — Gestion commandes (tableau, filtres, actions)
- `/orders/new` — Nouvelle commande
- `/drivers` — Gestion livreurs (statut, position)
- `/customers` — Base clients
- `/analytics` — Rapports et graphiques
- `/settings` — Configuration tenant

## Fonctionnalites Cles

1. **Suivi temps reel** — WebSocket pour positions livreurs et statuts commandes
2. **Attribution automatique** — Algorithme nearest-driver disponible
3. **Notifications** — Push/SMS aux clients (statut commande)
4. **Zones de livraison** — GeoJSON pour definir les zones et tarifs
5. **Multi-plan** — FREE (limite), PRO, ENTERPRISE avec features progressives

## Stack

- Frontend: React + TypeScript + Vite + TailwindCSS + Zustand
- Backend: Express + TypeScript + Prisma + PostgreSQL
- Temps reel: Socket.io
- Auth: JWT + bcrypt
- Maps: Leaflet ou Google Maps API
- Deploy: PM2 + Nginx reverse proxy

## Regles

1. TOUJOURS filtrer par tenantId — jamais de fuite de donnees inter-tenant
2. Validation Zod sur toutes les entrees API
3. Rate limiting par tenant (pas global)
4. Les drivers ne voient que leurs propres commandes
5. Soft delete sur commandes et clients (pas de suppression physique)
6. Logs d'audit pour actions sensibles (changement statut, assignation)
