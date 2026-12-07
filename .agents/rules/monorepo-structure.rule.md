# Regla: Estructura del Monorepo y Ubicación de Código

## Alcance de Aplicación

- **Tipo:** Siempre activa.
- **Patrón de archivo:** Todos los archivos, especialmente al crear nuevos archivos o mover código (`**/*`).
- **Activación:** Automática al crear cualquier archivo nuevo en el repositorio.

## Descripción

El monorepo de HealthCore tiene una estructura definida donde cada carpeta de primer nivel tiene una responsabilidad única. Esta regla garantiza que el agente coloque cada nuevo archivo, aplicación o servicio en la ubicación correcta, sin inventar carpetas paralelas o mezclar responsabilidades.

## Directorios Válidos y su Propósito

| Carpeta | Qué va aquí | Qué NO va aquí |
|---------|-------------|----------------|
| `uis/website/` | Frontend público de HealthCore: landing page, buscador de clínicas, solicitud de citas, login de pacientes | Backoffice, dashboard interno |
| `uis/backoffice/` | Frontend interno: dashboard de KPIs, gestión de pacientes, gestión de personal, facturación, configuración | Página pública, landing page |
| `services/api/` | API centralizada FastAPI con routers por dominio (/patients, /clinics, /appointments, /billing, /telemetry, /auth) | Frontends, agentes, workers separados sin router |
| `services/workers/` | Workers independientes (recordatorios, facturación batch, procesamiento) que no necesitan ser parte de la API principal | La API principal va en `services/api/` |
| `agents/` | Agentes IA: support-agent, onboarding-agent, etc. Cada uno en su subcarpeta | Skills, MCPs, frontends |
| `skills/` | Skills reutilizables para agentes: cada skill es una carpeta con SKILL.md + scripts + recursos | Agentes completos, aplicaciones frontend |
| `data/raw/` | Datos brutos de origen (CSVs, JSONs, exports) | Código transformado, datos procesados |
| `data/pipelines/` | Scripts ETL/ELT | Datos en sí mismos |
| `data/process/` | Datos limpios, intermedios o finales | Código fuente |
| `workflows/` | Exportaciones n8n, configuraciones de automatización | Código de aplicación |
| `packages/shared/` | Tipos TypeScript compartidos (@repo/shared-types), schemas, interfaces que usan uis/ y services/ | Código de aplicación completo |
| `infra/` | Dockerfiles, configs de despliegue, Terraform, CI/CD | Código de aplicación |
| `docs/` | Documentación técnica, ADRs, diagramas de arquitectura | Código de aplicación |
| `scripts/` | Scripts auxiliares de una sola ejecución | Aplicaciones mantenidas |
| `memory-bank/` | Contexto de negocio y técnico del proyecto (projectbrief.md, techContext.md, progress.md) | Código, reglas de agente |

## Reglas Específicas

### R1 — No crear carpetas de aplicación paralelas no autorizadas
- ❌ No inventar carpetas como `healthcore-app/`, `core-api/`, `patient-portal/` en la raíz.
- ✅ Usar las carpetas existentes: `uis/`, `services/`, `agents/`, etc.

### R2 — Cada aplicación frontend va en `uis/`
- `uis/website` → app pública (Next.js, layout propio, ruta de entrada `/`)
- `uis/backoffice` → app interna (Next.js, layout con sidebar, ruta de entrada `/`)

### R3 — La API centralizada va en `services/api/`
- No crear APIs separadas fuera de `services/`.
- Los routers se organizan por dominio: `/api/v1/patients`, `/api/v1/clinics`, etc.

### R4 — Tipos compartidos van en `packages/shared/`
- Interfaces que usan tanto `uis/` como `services/` deben definirse aquí.
- No duplicar tipos en múltiples proyectos.

### R5 — Los agentes no modifican reglas sin aprobación
- Los archivos en `.agents/rules/` solo se modifican con confirmación explícita del desarrollador.
- Las reglas existentes no pueden ser desactivadas por el agente.

## Checklist de Verificación

- [ ] ¿El nuevo archivo está en la carpeta correcta según su propósito?
- [ ] ¿Hay alguna carpeta duplicada o paralela innecesaria?
- [ ] ¿Si es un tipo compartido, está en `packages/shared/` y no duplicado?
- [ ] ¿Si es frontend, está en `uis/website/` o `uis/backoffice/` según corresponda?

---

> **Archivo relacionado:** `AGENTS.md` sección 3 (archivos protegidos).