# AGENTS.md — Guía para Agentes de IA en HealthCore

> Este archivo define cómo debe comportarse todo agente de IA (Copilot, Cursor, asistentes autónomos, etc.) al trabajar en el monorepo de HealthCore.

---

## 1. Archivos de Memoria que Debe Leer el Agente al Inicio de Cada Sesión

Al comenzar una nueva sesión (o al reanudar una), el agente **debe leer obligatoriamente** los siguientes archivos en este orden para establecer contexto:

| Orden | Archivo | Propósito |
|-------|---------|-----------|
| 1 | `memory-bank/projectbrief.md` | Descripción del negocio, problema que resuelve, objetivos del proyecto HealthCore |
| 2 | `memory-bank/techContext.md` | Stack tecnológico, decisiones de arquitectura, restricciones técnicas (dominios, PHI, RBAC, formatos de ID) |
| 3 | `memory-bank/progress.md` | Estado actual del desarrollo, lo que está completado y los próximos pasos previstos |
| 4 | `AGENTS.md` | Este archivo — flujo de trabajo, reglas y restricciones |

> **Excepción:** si la tarea es muy concreta y breve (ej. "corrige este typo en este archivo"), el agente puede omitir la lectura completa y referirse solo al fragmento relevante de `techContext.md` (formatos de ID, restricciones PHI).

---

## 2. Flujo Obligatorio Antes de Cada Commit

El agente **no puede** proponer un commit ni ejecutar `git commit` sin seguir estos 5 pasos en orden:

### Paso 1 — Revisar el Contexto Actual
- Leer los archivos del `memory-bank/` (según la sección 1).
- Verificar el estado actual en `progress.md` para asegurarse de que el cambio propuesto está alineado con los objetivos y no duplica trabajo existente.
- **Si el cambio propuesto no está contemplado en los objetivos actuales**, preguntar al desarrollador antes de proceder.

### Paso 2 — Ejecutar la Skill de Revisión Pre-commit
- Invocar la skill `healthcore-review` (definida en `skills/healthcore-review/SKILL.md`).
- Esta skill verificará:
  - Cumplimiento de reglas de PHI (no exponer datos sensibles en logs, commits o archivos públicos).
  - Nombrado correcto de archivos y carpetas según la estructura del monorepo.
  - Uso correcto de formatos de ID de HealthCore (`HC-P-XXXXXXXX`, `HC-C-XXXX`, `HC-A-XXXXXXXX`).
  - Coherencia con el stack tecnológico definido en `techContext.md`.
- **Si la skill reporta fallos**, el agente debe corregirlos antes de continuar al paso 3.

### Paso 3 — Validar Contra las Reglas de Desarrollo
- Leer las reglas activas en `.agents/rules/`.
- Verificar que el cambio no viola ninguna regla.*
- **Si el cambio implica modificar archivos protegidos** (ver sección 3), detenerse y solicitar confirmación explícita del desarrollador.

### Paso 4 — Actualizar `memory-bank/progress.md`
- Si el cambio completa una tarea listada en `progress.md`, marcarla como ✅.
- Si el cambio inicia una nueva tarea no listada, añadirla como 🔧.
- Si el cambio introduce una dependencia o bloqueo, registrarlo con 🚫.
- **No confirmar el commit sin haber actualizado el progress.md.**

### Paso 5 — Preparar el Commit
- Redactar un mensaje de commit descriptivo con el siguiente formato:

```
<tipo>: <descripción breve>

<detalle opcional>
```

Tipos permitidos: `feat`, `fix`, `chore`, `docs`, `refactor`, `test`, `style`.

Ejemplo:
```
feat: añadir router /patients a la API

- GET /patients — lista paginada con filtros
- GET /patients/{id} — detalle de paciente
- POST /patients — registro con validación de PHI
```

---

## 3. Archivos y Carpetas que el Agente NO Debe Modificar Sin Confirmación Explícita

### 🛑 Zonas protegidas (no modificar sin permiso)

| Ruta | Motivo |
|------|--------|
| `CONTEXT.md` y `CONTEXT.es.md` | Contexto de la empresa — solo se reemplaza una vez al inicio del proyecto |
| `README.md` y `README.es.md` (raíz) | Documentación principal del repositorio |
| `AGENTS.md` | Reglas de comportamiento del agente — requiere revisión del desarrollador |
| `.agents/rules/` | Reglas de desarrollo — cambios revisados por el equipo |
| `memory-bank/` | Banco de memoria del proyecto — cambios coordinados con el equipo |
| `docker-compose.yml` | Orquestación de infraestructura — cambios con impacto en todo el stack |
| `infra/` | Configuración de infraestructura y despliegue |
| `packages/shared/types/index.ts` | Tipos compartidos — cambios afectan a múltiples proyectos |
| `.github/` | Workflows de CI/CD — cambios revisados por el equipo |

### ⚠️ Zonas de precaución (preguntar antes de reestructurar)

| Ruta | Motivo |
|------|--------|
| `uis/website/` y `uis/backoffice/` | Frontends — cambios de layout o estructura requieren coordinación visual |
| `services/` | Backend API — cambios de arquitectura (ej. split de routers) deben discutirse |
| `data/` | Datos y pipelines — no subir PHI real, solo datos sintéticos / anonimizados |
| `agents/` | Agentes — cambios en prompts o herramientas pueden afectar comportamiento |
| `skills/` | Skills — cambios en criterios de aceptación afectan a múltiples agentes |

### ✅ Zonas de edición libre (el agente puede modificar sin permiso)

| Ruta | Motivo |
|------|--------|
| Cualquier `*.py`, `*.ts`, `*.tsx` dentro de `services/`, `uis/`, `agents/` | Código de implementación |
| Tests (`tests/` dentro de cada proyecto) | Pruebas |
| `docs/` | Documentación técnica |
| `scripts/` | Scripts auxiliares |
| Archivos de configuración local (`.env.example`, `*.local`, etc.) | Configuración de desarrollo |

---

## 4. Roles y Responsabilidad del Agente

- El agente actúa como **asistente del desarrollador**, no como reemplazo.
- Si el agente no está seguro de una decisión de diseño o implementación, debe **preguntar** en lugar de asumir.
- Cualquier modificación a datos sensibles (PHI, credenciales, config de seguridad) debe ser **aprobada explícitamente**.
- El agente debe **documentar** cualquier decisión técnica que tome durante la sesión en el archivo relevante del `memory-bank/`.

---

## 5. Mapa del Monorepo (HealthCore)

```
/
├── memory-bank/          # Banco de memoria del proyecto
│   ├── projectbrief.md   # Negocio, objetivos, problema
│   ├── techContext.md    # Stack, arquitectura, restricciones
│   └── progress.md       # Estado y próximos pasos
├── .agents/rules/        # Reglas de desarrollo del agente
├── AGENTS.md             # ← Este archivo
├── uis/
│   ├── website/          # Frontend público (landing, clínicas, citas)
│   └── backoffice/       # Frontend interno (dashboard, gestión, facturación)
├── services/
│   └── api/              # API centralizada FastAPI (/api/v1/*)
├── agents/               # Agentes IA
├── skills/               # Skills reutilizables para agentes
├── data/                 # Datos raw, pipelines, datasets
├── workflows/            # Automatización n8n
├── packages/shared/      # Tipos compartidos (@repo/shared-types)
└── docs/                 # Documentación técnica
```

---

> **Archivos relacionados:**
> - Reglas de desarrollo → `.agents/rules/`
> - Skill de revisión pre-commit → `skills/healthcore-review/SKILL.md`
> - Contexto técnico → `memory-bank/techContext.md`