# HealthCore — Project Brief

## Descripción del Negocio

HealthCore es una **red de clínicas ambulatorias** con operaciones en **Estados Unidos y Reino Unido**. La red ofrece servicios de atención médica primaria, consultas especializadas, diagnóstico por imagen, análisis de laboratorio y programas de prevención. Cada clínica opera como una unidad independiente con su propio personal, equipamiento y horarios, pero comparte una infraestructura centralizada de datos, facturación, telemetría y gestión de pacientes.

HealthCore atiende a **tres perfiles de usuario**:

1. **Pacientes** — usuarios que asisten a consultas, se realizan exámenes y acceden a su historial médico.
2. **Personal clínico** — médicos, enfermeros, técnicos de laboratorio que gestionan citas, registros clínicos y resultados.
3. **Personal administrativo / operaciones** — gerentes de clínica, facturación, coordinadores de turnos que supervisan el rendimiento de las clínicas.

## Problema que Resuelve

El sector ambulatorio enfrenta múltiples desafíos operativos que HealthCore aborda:

- **Fragmentación de datos**: cada clínica mantiene registros en formatos dispares (papel, sistemas legacy, PDFs), lo que impide una visión unificada del paciente.
- **Ineficiencia en agendamiento**: las citas se gestionan de forma local sin visibilidad centralizada, generando tiempos muertos y sobrecarga en ciertas sedes.
- **Seguimiento post-consulta deficiente**: no existe un sistema automatizado que recuerde a los pacientes sus próximos exámenes o medicación.
- **Facturación lenta y propensa a errores**: los procesos de facturación son manuales entre clínicas y aseguradoras.
- **Falta de telemetría clínica**: los indicadores clave de operación (ocupación, tiempos de espera, tasa de no-show) no se miden sistemáticamente.
- **Cumplimiento normativo complejo**: operar en EE. UU. (HIPAA) y Reino Unido (GDPR + NHS Data Security) exige controles de acceso, auditoría y protección de datos rigurosos.

## Objetivos del Proyecto

### Fase 1 — Fundacional
- [ ] Centralizar los datos de pacientes, citas, clínicas y personal en una base de datos única.
- [ ] Desplegar una **API unificada (FastAPI)** en `services/` que exponga endpoints para pacientes (`/patients`), clínicas (`/clinics`), citas (`/appointments`), facturación (`/billing`) y telemetría (`/telemetry`).
- [ ] Construir el **frontend público** (`uis/website`) con información institucional, buscador de clínicas y solicitud de citas online.
- [ ] Construir el **backoffice administrativo** (`uis/backoffice`) para gestión interna: personal, turnos, facturación y dashboard de KPIs.
- [ ] Implementar autenticación y control de roles: Paciente, Clinician, Admin.

### Fase 2 — Inteligencia y Automatización
- [ ] Desarrollar un **agente de soporte** (`agents/support-agent`) que responda preguntas frecuentes de pacientes y derive casos complejos a humanos.
- [ ] Crear **skills de agente** reutilizables: revisión de cumplimiento normativo, análisis de telemetría, cálculo de indicadores.
- [ ] Implementar **flujos de trabajo automatizados** (n8n) para recordatorios de citas, alertas de no-show y facturación recurrente.

### Fase 3 — Escalabilidad
- [ ] Pipeline de datos ETL desde clínicas (`data/pipelines/`) para absorber registros legacy.
- [ ] Dashboard de telemetría en tiempo real con métricas por clínica, región y especialidad.
- [ ] Integración con sistemas externos (aseguradoras, laboratorios, NHS).

## Stack Tecnológico (visión general)

| Capa            | Tecnología                                              |
| --------------- | ------------------------------------------------------- |
| Backend API     | Python FastAPI, SQLAlchemy, PostgreSQL                   |
| Frontend        | Next.js (website + backoffice)                           |
| Agentes         | Python, LangChain / CrewAI, modelos GPT/Claude          |
| Datos           | PostgreSQL, Pandas, SQLAlchemy, scripts ETL             |
| Infraestructura | Docker, docker-compose, GitHub Actions                  |
| Monitoreo       | Prometheus + Grafana (telemetría)                       |
| Automatización  | n8n workflows                                           |

---

> **Archivos relacionados:**
> - Contexto técnico detallado → [`techContext.md`](./techContext.md)
> - Estado actual del desarrollo → [`progress.md`](./progress.md)
> - Guía de agente → [`/AGENTS.md`](../AGENTS.md)