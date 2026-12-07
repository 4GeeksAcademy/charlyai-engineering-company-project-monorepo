# HealthCore — Estado del Desarrollo

> **Última actualización:** 2026-12-07

## Leyenda
- ✅ Completado
- 🔧 En progreso
- ⬜ Pendiente
- 🚫 Bloqueado

---

## Fase 1 — Fundacional

### Infraestructura del Monorepo
| Tarea | Estado | Notas |
|-------|--------|-------|
| Estructura base del monorepo | ✅ | Directorios `uis/`, `services/`, `agents/`, `skills/`, `data/`, `docs/`, `workflows/`, `packages/`, `scripts/`, `infra/` creados |
| `memory-bank/` con contexto de negocio + técnico | ✅ | `projectbrief.md`, `techContext.md`, `progress.md` |
| `AGENTS.md` con flujo de trabajo | ✅ | 5 pasos obligatorios antes de cada commit |
| `.agents/` con reglas de desarrollo | ✅ | Reglas con alcance explícito |
| Skills de agente implementadas | ✅ | `healthcore-review` — skill de revisión pre-commit |
| `CONTEXT.md` reemplazado con HealthCore | ✅ | Dominio, restricciones normativas, arquitectura del monorepo |

### Base de Datos
| Tarea | Estado | Notas |
|-------|--------|-------|
| Modelo de datos (pacientes, clínicas, citas, personal) | ⬜ | Pendiente de definir esquemas en SQLAlchemy |
| Migraciones iniciales (Alembic) | ⬜ | Pendiente |
| Seed data para desarrollo | ⬜ | Pendiente de generar muestras |

### API — `services/api/`
| Tarea | Estado | Notas |
|-------|--------|-------|
| Proyecto FastAPI base | ⬜ | Pendiente de crear |
| Router `/patients` | ⬜ | Pendiente |
| Router `/clinics` | ⬜ | Pendiente |
| Router `/appointments` | ⬜ | Pendiente |
| Router `/billing` | ⬜ | Pendiente |
| Router `/telemetry` | ⬜ | Pendiente |
| Router `/auth` (JWT + RBAC) | ⬜ | Pendiente |

### Frontend — `uis/website`
| Tarea | Estado | Notas |
|-------|--------|-------|
| Proyecto Next.js base | ⬜ | Pendiente de crear |
| Layout público (landing, header, footer) | ⬜ | Pendiente |
| Página de inicio `/` | ⬜ | Pendiente |
| Buscador de clínicas `/clinics` | ⬜ | Pendiente |
| Solicitud de cita `/appointments` | ⬜ | Pendiente |
| Login / registro `/login`, `/register` | ⬜ | Pendiente |

### Frontend — `uis/backoffice`
| Tarea | Estado | Notas |
|-------|--------|-------|
| Proyecto Next.js base (layout interno con sidebar) | ⬜ | Pendiente de crear |
| Dashboard de KPIs `/` | ⬜ | Pendiente |
| Gestión de pacientes `/patients` | ⬜ | Pendiente |
| Gestión de personal `/clinicians` | ⬜ | Pendiente |
| Gestión de citas `/appointments` | ⬜ | Pendiente |
| Facturación `/billing` | ⬜ | Pendiente |
| Configuración `/settings` | ⬜ | Pendiente |

### Datos
| Tarea | Estado | Notas |
|-------|--------|-------|
| Datos raw de ejemplo (clínicas, pacientes) | ⬜ | Pendiente de añadir en `data/raw/` |
| Pipeline ETL básico | ⬜ | Pendiente en `data/pipelines/` |

---

## Fase 2 — Inteligencia y Automatización
| Tarea | Estado | Notas |
|-------|--------|-------|
| Agente de soporte al paciente | ⬜ | Pendiente en `agents/support-agent/` |
| Skill de revisión de cumplimiento (HIPAA/GDPR) | ⬜ | Pendiente |
| Flujo n8n: recordatorio de citas | ⬜ | Pendiente |
| Flujo n8n: alerta de no-show | ⬜ | Pendiente |
| Flujo n8n: facturación recurrente | ⬜ | Pendiente |

---

## Fase 3 — Escalabilidad
| Tarea | Estado | Notas |
|-------|--------|-------|
| Pipeline ETL completo | ⬜ | Pendiente |
| Dashboard de telemetría en tiempo real | ⬜ | Pendiente |
| Integración con aseguradoras | ⬜ | Pendiente |
| Integración con NHS (Reino Unido) | ⬜ | Pendiente |

---

## Próximos Pasos Previstos

1. **Definir esquemas SQLAlchemy** para Patient, Clinic, Appointment, Clinician, Billing.
2. **Crear proyecto FastAPI** en `services/api/` con configuración base (CORS, JWT, logging).
3. **Inicializar proyectos Next.js** en `uis/website` y `uis/backoffice` con layouts base.
4. **Implementar router `/auth`** con registro, login y middleware RBAC.
5. **Cargar datos semilla** en `data/raw/` y crear pipeline de ingesta inicial.
6. **Desplegar stack en local** con docker-compose (PostgreSQL + API + frontends).

---

> **Archivos relacionados:**
> - Visión completa del negocio → [`projectbrief.md`](./projectbrief.md)
> - Stack y decisiones técnicas → [`techContext.md`](./techContext.md)
> - Flujo de trabajo del agente → [`/AGENTS.md`](../AGENTS.md)