# Skill: revisión pre-commit para HealthCore

## Objetivo Único

Verificar que todo cambio propuesto para commit en el monorepo de HealthCore cumple con las reglas de protección de datos clínicos (PHI), la estructura del monorepo, las convenciones de nombres de HealthCore y el stack tecnológico definido, **antes de que el cambio sea confirmado**.

Esta skill es ejecutada por el agente en el **Paso 2 del flujo pre-commit** definido en `AGENTS.md`.

---

## Inputs Documentados

La skill recibe los siguientes inputs del agente:

| Input | Tipo | Descripción | Fuente |
|-------|------|-------------|--------|
| `changed_files` | `list[str]` | Lista de rutas de archivos modificados, añadidos o eliminados | `git diff --name-only` (staged o working tree) |
| `diff_content` | `str` | Contenido del diff (`git diff`) para inspeccionar cambios línea por línea | `git diff` |
| `commit_message` | `str` | Mensaje de commit propuesto (borrador o final) | Agente / desarrollador |
| `phi_rules` | `str` | Contenido de `.agents/rules/phi-protection.rule.md` | Archivo en disco |
| `structure_rules` | `str` | Contenido de `.agents/rules/monorepo-structure.rule.md` | Archivo en disco |
| `tech_context` | `str` | Contenido de `memory-bank/techContext.md` (secciones relevantes) | Archivo en disco |

---

## Procedimiento de Revisión

La skill ejecuta las siguientes comprobaciones en orden. Si alguna falla, se reporta como error y se detiene el flujo hasta que se corrija.

### 1. Verificar PHI en el diff

**Criterio:** Ninguna línea del diff debe contener PHI (nombres reales, direcciones, SSN, NHS numbers, diagnósticos específicos con datos personales).

**Reglas:**
- [ ] Buscar patrones de SSN (`XXX-XX-XXXX`) o NHS number (`XXX-XXX-XXXX`) en el diff
- [ ] Buscar líneas que parezcan nombres completos de personas en contexto de datos
- [ ] Buscar direcciones físicas completas
- [ ] Confirmar que los IDs de paciente usan el formato `HC-P-XXXXXXXX`
- [ ] Confirmar que los IDs de clínica usan el formato `HC-C-XXXX`
- [ ] Confirmar que los IDs de cita usan el formato `HC-A-XXXXXXXX`

### 2. Verificar el mensaje de commit

**Criterio:** El mensaje de commit sigue el formato definido en `AGENTS.md` sección 2.5.

**Reglas:**
- [ ] El mensaje comienza con un tipo válido: `feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, `test:`, `style:`
- [ ] La descripción es concisa (< 72 caracteres en la primera línea)
- [ ] El cuerpo (si existe) explica el qué y el por qué, no el cómo
- [ ] No contiene PHI

### 3. Verificar ubicación de archivos nuevos

**Criterio:** Los archivos nuevos siguen la estructura del monorepo definida en `.agents/rules/monorepo-structure.rule.md`.

**Reglas:**
- [ ] Archivo frontend público → `uis/website/`
- [ ] Archivo frontend interno → `uis/backoffice/`
- [ ] Archivo de API/backend → `services/`
- [ ] Archivo de agente → `agents/`
- [ ] Archivo de skill → `skills/`
- [ ] Archivo de datos → `data/`
- [ ] No hay carpetas paralelas inventadas en la raíz

### 4. Verificar coherencia con el stack tecnológico

**Criterio:** Los cambios usan las tecnologías definidas en `techContext.md`.

**Reglas:**
- [ ] Backend Python → usa FastAPI (no Flask, Django)
- [ ] Frontend → usa Next.js (no Vue, no SPA vanilla)
- [ ] Base de datos → PostgreSQL (no MySQL, no SQLite en producción)
- [ ] Agentes → LangChain o CrewAI (no frameworks no listados)
- [ ] Si se usa alguna tecnología nueva, está documentada y aprobada

### 5. Verificar actualización de `progress.md`

**Criterio:** Si el cambio completa una tarea, `progress.md` debe reflejarlo (Paso 4 del flujo).

**Reglas:**
- [ ] Si el cambio completa una tarea existente, `progress.md` tiene una ✅
- [ ] Si el cambio añade funcionalidad no listada, se añadió una nueva fila 🔧
- [ ] El estado en `progress.md` es coherente con el alcance del cambio

---

## Output / Reporte

La skill produce un reporte estructurado con el siguiente formato:

```markdown
## Reporte de Revisión Pre-commit

### Resultado: ✅ APROBADO / ❌ RECHAZADO

### 1. Verificación PHI: ✅ / ❌
- [detalle si falla]

### 2. Mensaje de commit: ✅ / ❌
- [detalle si falla]

### 3. Ubicación de archivos: ✅ / ❌
- [detalle si falla]

### 4. Stack tecnológico: ✅ / ❌
- [detalle si falla]

### 5. Progress.md: ✅ / ❌ / N/A
- [detalle si falla]

### Resumen
- [lista de acciones correctivas si el resultado es RECHAZADO]
```

---

## Criterios de Aceptación (Verificables)

| ID | Criterio | Cómo se verifica |
|----|----------|------------------|
| CA1 | La skill detecta cualquier mención de PHI en el diff de código | Inspección de patrones SSN, NHS number, nombres, direcciones |
| CA2 | La skill valida el formato del mensaje de commit | Regex: `^(feat|fix|chore|docs|refactor|test|style): ` |
| CA3 | La skill rechaza archivos colocados en ubicaciones incorrectas | Comparación de ruta con tabla de directorios válidos |
| CA4 | La skill verifica uso de FastAPI en backend y Next.js en frontend | Inspección de imports y configuración de proyecto |
| CA5 | La skill confirma que `progress.md` refleja el cambio si aplica | Lectura y validación de estado en `progress.md` |
| CA6 | La skill produce un reporte legible y accionable | El reporte indica exactamente qué falló y cómo corregirlo |
| CA7 | La skill usa los formatos de ID específicos de HealthCore | Regex: `HC-(P|C|A)-` seguido del patrón correcto |

---

## Ejemplo de Uso

```python
# Pseudocódigo de invocación (el agente ejecuta esta lógica)
from skills.healthcore_review import run_precommit_review

report = run_precommit_review(
    changed_files=["uis/website/app/page.tsx", "services/api/routers/patients.py"],
    diff_content="...",
    commit_message="feat: añadir página de inicio de HealthCore",
    phi_rules=read_file(".agents/rules/phi-protection.rule.md"),
    structure_rules=read_file(".agents/rules/monorepo-structure.rule.md"),
    tech_context=read_file("memory-bank/techContext.md")
)

print(report)
# → Reporte de Revisión Pre-commit
# → Resultado: ✅ APROBADO
```

---

> **Integración:** Esta skill es invocada por el agente en el **Paso 2** del flujo definido en `AGENTS.md`. No debe omitirse.
>
> **Archivos relacionados:**
> - `AGENTS.md` — flujo pre-commit completo
> - `.agents/rules/phi-protection.rule.md` — reglas de PHI
> - `.agents/rules/monorepo-structure.rule.md` — reglas de estructura
> - `memory-bank/techContext.md` — stack y convenciones