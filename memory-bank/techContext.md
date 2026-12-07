# HealthCore — Contexto Técnico

## Stack Tecnológico

| Capa               | Tecnología                            | Justificación                                                      |
| ------------------ | ------------------------------------- | ------------------------------------------------------------------ |
| **Backend API**    | Python 3.12+ / FastAPI                | Tipado fuerte, async nativo, documentación OpenAPI automática       |
| **ORM**            | SQLAlchemy 2.0 + Alembic             | Migraciones versionadas, soporte multi-DB, modelos declarativos    |
| **Base de Datos**  | PostgreSQL 16                         | JSONB para datos clínicos flexibles, cumplimiento HIPAA            |
| **Frontend Web**   | Next.js 15 (App Router)               | SSR, ISR, layout compartido, TypeScript                            |
| **UI Backoffice**  | Next.js 15 + shadcn/ui + Tailwind     | Componentes accesibles, tema consistente, desarrollo rápido        |
| **Agentes IA**     | LangChain / CrewAI + GPT-4o / Claude | Orquestación de agentes, memoria, herramientas                     |
| **ETL / Datos**    | Python + Pandas + SQLAlchemy          | Procesamiento de datos clínicos legacy                              |
| **Infraestructura**| Docker + docker-compose               | Entorno reproducible, mismo stack en dev y CI                      |
| **Automatización** | n8n                                   | Flujos visuales para recordatorios, alertas, facturación           |
| **Monitoreo**      | Prometheus + Grafana                  | Métricas de clínicas, tiempos de espera, ocupación                 |
| **Control de Versiones** | GitHub + GitHub Actions         | CI/CD, linting, tests automatizados                                |

## Decisiones de Arquitectura

### 1. Monorepo con separación por capas
El proyecto sigue la estructura del monorepo base: `uis/` para frontends, `services/` para backend, `agents/` para agentes, `data/` para datos. No se mezclan responsabilidades. Esto permite que distintos equipos trabajen en paralelo.

### 2. API centralizada (no microservicios)
Una sola aplicación FastAPI en `services/api/` expone todos los endpoints de dominio. Se organiza por **routers**:
- `/patients` — registro, historial, búsqueda
- `/clinics` — sedes, horarios, servicios
- `/appointments` — agendamiento, cancelación, disponibilidad
- `/billing` — facturación, seguros, pagos
- `/telemetry` — métricas, reportes, dashboards
- `/auth` — autenticación y roles (Patient, Clinician, Admin)

Se evita la fragmentación prematura en microservicios. Si un worker necesita ejecutarse aparte (ej. envío de recordatorios), se extrae como worker independiente en `services/`.

### 3. Frontend dual (website + backoffice) en un mismo monorepo
- **`uis/website`**: app pública. Layout corporativo. Rutas: `/` (landing), `/clinics` (buscador), `/appointments` (solicitud de cita), `/login`, `/register`.
- **`uis/backoffice`**: app interna con layout propio (sidebar, dashboard). Rutas: `/` (dashboard de KPI), `/patients`, `/clinicians`, `/appointments`, `/billing`, `/settings`.
Ambos proyectos son Next.js independientes, cada uno con su `package.json`, layout y lógica de autenticación.

### 4. Control de acceso basado en roles (RBAC)
Se definen tres roles:
- **Patient**: acceso solo a sus propios datos (historial, citas, facturación).
- **Clinician**: acceso a pacientes asignados, agenda, registro clínico.
- **Admin**: acceso total a clínicas, personal, facturación y telemetría.

### 5. Cumplimiento normativo desde el diseño (Privacy by Design)
- **HIPAA** (EE. UU.): cifrado en reposo y tránsito, auditoría de accesos, minimización de datos.
- **GDPR** (Reino Unido): consentimiento explícito, derecho al olvido, portabilidad de datos.
- **NHS Data Security**: controles de acceso, protección contra malware, recuperación ante desastres.

### 6. Telemetría como ciudadano de primera clase
Toda acción relevante (creación de cita, cancelación, registro de paciente, facturación) emite un evento de telemetría. Estos eventos alimentan dashboards en `uis/backoffice` y las skills de análisis de agente.

## Restricciones Técnicas

### Datos
- **PHI (Protected Health Information)**: nunca se loggea en texto plano. Se usa seudonimización en logs y métricas.
- **Zonas horarias**: todas las fechas se almacenan en UTC. Las conversiones a zona local de la clínica se hacen en presentación.
- **IDs de paciente**: formato `HC-P-XXXXXXXX` (8 caracteres alfanuméricos).
- **IDs de clínica**: formato `HC-C-XXXX`.
- **IDs de cita**: formato `HC-A-XXXXXXXX`.

### API
- Todos los endpoints devuelven JSON.
- Paginación obligatoria en listados (`limit`/`offset` o cursor).
- Versionado por prefijo: `/api/v1/...`.
- Autenticación via JWT con expiración (access: 15 min, refresh: 7 días).

### Frontend
- `uis/website` y `uis/backoffice` son proyectos independientes. No comparten componentes de UI directamente; la lógica compartida (tipos, schemas) va en `packages/shared/`.
- El layout de `uis/website` es público; el layout de `uis/backoffice` requiere autenticación.

### Agentes
- Los agentes en `agents/` deben leer `AGENTS.md` y `memory-bank/` al inicio de cada sesión.
- No deben modificar archivos sin aprobación explícita (ver `.agents/rules/`).

---

> **Archivos relacionados:**
> - Descripción del negocio → [`projectbrief.md`](./projectbrief.md)
> - Estado del desarrollo → [`progress.md`](./progress.md)
> - Guía de agente y flujo de trabajo → [`/AGENTS.md`](../AGENTS.md)