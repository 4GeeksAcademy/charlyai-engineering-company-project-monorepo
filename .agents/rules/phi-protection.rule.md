# Regla: Protección de Información de Salud Protegida (PHI)

## Alcance de Aplicación

- **Tipo:** Siempre activa (se aplica a todas las sesiones y operaciones del agente).
- **Patrón de archivo:** Todos los archivos del monorepo (`**/*`).
- **Activación:** Automática al inicio de cada sesión y antes de cada commit.

## Descripción

HealthCore maneja **Protected Health Information (PHI)** de pacientes en EE. UU. y Reino Unido. Esta regla garantiza que ningún agente de IA exponga, loggee, commitée o transfiera datos sensibles sin las protecciones adecuadas. El incumplimiento puede resultar en violaciones de HIPAA, GDPR y NHS Data Security.

## Reglas Específicas

### R1 — Nunca incluir PHI en logs o mensajes de commit
- Los logs de la aplicación, mensajes de commit, comentarios en PRs y salida de consola **no deben contener** nombres reales de pacientes, direcciones, números de seguro social, NHS numbers, diagnósticos específicos o cualquier identificador que pueda rastrearse a una persona real.
- ✅ Correcto: `"Procesado paciente HC-P-A3B2C1D8"`
- ❌ Incorrecto: `"Procesado paciente John Doe, SSN: 123-45-6789"`

### R2 — Usar datos sintéticos o seudonimizados en desarrollo
- Todos los datos en `data/raw/`, `data/process/` y seeds de base de datos **deben ser sintéticos** o estar seudonimizados.
- Los identificadores reales de pacientes se reemplazan por IDs del formato `HC-P-XXXXXXXX`.
- ❌ No está permitido usar datasets reales de pacientes aunque estén en CSV anónimo sin verificación.

### R3 — Cifrado en reposo y tránsito
- La base de datos PostgreSQL debe configurarse con cifrado en reposo.
- Todas las conexiones a la API deben usar HTTPS/TLS.
- Los tokens JWT no deben contener PHI en el payload.

### R4 — Control de acceso por rol
- El endpoint `/api/v1/patients/{id}` debe verificar que el usuario autenticado tenga rol `Patient` (solo sus propios datos), `Clinician` (pacientes asignados) o `Admin`.
- Si no hay autenticación, devolver `401 Unauthorized`.

### R5 — Auditoría de accesos
- Toda lectura o escritura de datos de pacientes debe registrarse en una tabla de auditoría con: `userId`, `patientId`, `action`, `timestamp`.
- La tabla de auditoría nunca debe exponerse en endpoints públicos.

### R6 — Derecho al olvido (GDPR)
- El endpoint `DELETE /api/v1/patients/{id}` debe anonimizar los datos del paciente (no eliminar registros de auditoría), conservando solo el ID y una marca de "cuenta eliminada".

## Checklist de Verificación (para usar en revisión pre-commit)

- [ ] ¿El código que toca datos de pacientes verifica autenticación y rol?
- [ ] ¿Los logs y prints evitan PHI?
- [ ] ¿Los mensajes de commit mencionan solo IDs de HealthCore, no nombres reales?
- [ ] ¿Los datos de prueba son sintéticos o están seudonimizados?
- [ ] ¿Los endpoints sensibles tienen rate limiting?
- [ ] ¿Se ha añadido auditoría de acceso donde sea necesario?

## Referencias

- HIPAA Privacy Rule (45 CFR § 164)
- GDPR Artículos 5, 17, 32
- NHS Data Security and Protection Toolkit
- `memory-bank/techContext.md` — sección "Cumplimiento normativo"

---

> **Archivo relacionado:** `AGENTS.md` sección 2 (Paso 1 y 3) referencia esta regla antes de cada commit.