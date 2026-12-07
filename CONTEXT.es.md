# HealthCore — Contexto de la Empresa

Red de clínicas ambulatorias con operaciones en EE. UU. y Reino Unido.

---

## Modelo de Dominio

### Clínicas (`HC-C-XXXX`)
- **id**: `HC-C-XXXX` (ej. `HC-C-0012`)
- **name**: Nombre comercial de la clínica
- **address**: Dirección física (calle, ciudad, estado/provincia, país)
- **country**: `US` o `UK`
- **phone**: Teléfono principal
- **services**: Lista de servicios ofrecidos (consulta general, pediatría, diagnóstico por imagen, laboratorio, etc.)
- **schedule**: Horarios por día de la semana
- **status**: `active` | `inactive`

### Pacientes (`HC-P-XXXXXXXX`)
- **id**: `HC-P-XXXXXXXX` (ej. `HC-P-A3B2C1D8`)
- **firstName**, **lastName**: Nombre y apellido
- **dob**: Fecha de nacimiento
- **gender**: `male` | `female` | `other`
- **phone**: Teléfono de contacto
- **email**: Correo electrónico
- **address**: Dirección (solo para facturación y envío de resultados)
- **insurance**: Información del seguro (provider, policy number)
- **country**: `US` o `UK`
- **nhsNumber**: NHS number (Reino Unido, si aplica)
- **ssnLast4**: Últimos 4 del SSN (EE. UU., solo para facturación)
- **status**: `active` | `inactive` | `deleted` (anonimizado por GDPR)

### Clínicos (médicos, enfermeros, técnicos)
- **id**: `HC-CL-XXXXXXXX`
- **firstName**, **lastName**
- **specialty**: `general_practitioner` | `pediatrician` | `radiologist` | `nurse` | `lab_technician` | etc.
- **licenseNumber**: Número de licencia profesional
- **country**: `US` o `UK`
- **clinicIds**: Lista de clínicas donde trabaja
- **schedule**: Horarios por clínica y día

### Citas (`HC-A-XXXXXXXX`)
- **id**: `HC-A-XXXXXXXX` (ej. `HC-A-9B8C7D6E`)
- **patientId**: `HC-P-XXXXXXXX`
- **clinicId**: `HC-C-XXXX`
- **clinicianId**: `HC-CL-XXXXXXXX`
- **date**: Fecha y hora (UTC)
- **duration**: Duración en minutos
- **status**: `scheduled` | `confirmed` | `completed` | `cancelled` | `no_show`
- **serviceType**: Tipo de servicio solicitado
- **notes**: Notas internas (sin PHI visible en logs)
- **createdAt**, **updatedAt**

### Facturación
- **id**: `HC-B-XXXXXXXX`
- **appointmentId**: `HC-A-XXXXXXXX`
- **patientId**: `HC-P-XXXXXXXX`
- **clinicId**: `HC-C-XXXX`
- **amount**: Monto total
- **insuranceClaim**: Datos del reclamo al seguro
- **status**: `pending` | `submitted` | `paid` | `rejected` | `cancelled`
- **dueDate**: Fecha de vencimiento
- **paidAt**: Fecha de pago

### Eventos de Telemetría
- **id**: `HC-T-XXXXXXXX`
- **eventType**: `appointment_created` | `appointment_cancelled` | `no_show` | `patient_registered` | `billing_submitted` | `billing_paid` | `login`
- **timestamp**: UTC
- **clinicId**: `HC-C-XXXX`
- **actorId**: ID del usuario que ejecutó la acción
- **actorRole**: `patient` | `clinician` | `admin`
- **metadata**: JSON con datos contextuales (nunca PHI en texto plano)

---

## Restricciones de Campos

| Campo               | Restricción                                        |
| ------------------- | ------------------------------------------------- |
| patient.email       | Único por paciente                                |
| patient.phone       | Formato E.164 (+1234567890)                        |
| appointment.date    | Siempre en UTC                                    |
| appointment.status  | Solo los valores enumerados                       |
| billing.amount      | Decimal(10,2), >= 0                               |
| ids                 | Formato `HC-{TIPO}-{CARACTERES}` siempre mayúsculas |

## Restricciones Normativas

### HIPAA (EE. UU.)
- PHI nunca en logs, mensajes de commit o respuestas públicas
- Cifrado en reposo (PostgreSQL transparent encryption)
- Auditoría de accesos a PHI
- Autenticación y control de acceso obligatorio

### GDPR (Reino Unido)
- Derecho al olvido: DELETE anonimiza, no elimina físicamente
- Consentimiento explícito para almacenar datos
- Portabilidad de datos (exportación JSON a solicitud)

### NHS Data Security
- Controles de acceso basados en roles
- Protección contra malware y ransomware
- Recuperación ante desastres con RPO < 1 hora

---

## Arquitectura del Monorepo

```
/uis/website        → Frontend público (landing, clínicas, citas online)
/uis/backoffice     → Frontend interno (dashboard, gestión, facturación)
/services/api/      → API centralizada FastAPI (/api/v1/*)
/agents/            → Agentes IA
/skills/            → Skills reutilizables
/data/              → Datos y pipelines ETL
/workflows/         → Automatización n8n
/packages/shared/   → Tipos TypeScript compartidos
```

---

> **Contexto detallado:**
> - Negocio y objetivos → `memory-bank/projectbrief.md`
> - Stack y arquitectura → `memory-bank/techContext.md`
> - Estado actual → `memory-bank/progress.md`
> - Guía de agente → `AGENTS.md`
> - Reglas → `.agents/rules/`
> - English version → `CONTEXT.md`
