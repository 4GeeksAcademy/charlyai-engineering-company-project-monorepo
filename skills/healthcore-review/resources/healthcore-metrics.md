# HealthCore — Métricas Clínicas y Operativas

Métricas específicas para la red de clínicas ambulatorias HealthCore. Usar en skills de análisis y dashboards de `uis/backoffice`.

---

## Métricas de Operación Clínica

| Métrica | Fórmula | Notas |
|---------|---------|-------|
| **Tasa de ocupación** | `(citas realizadas / capacidad total del día) * 100` | Por clínica y día |
| **Tiempo de espera promedio** | `sum(tiempo entre llegada e inicio consulta) / count(citas)` | En minutos |
| **Tasa de no-show** | `(citas no presentadas / citas agendadas) * 100` | Por clínica, mes y especialidad |
| **Duración promedio de consulta** | `sum(duración consultas) / count(consultas)` | En minutos, por especialidad |
| **Pacientes por hora por clínico** | `count(pacientes atendidos) / horas trabajadas` | Por clínico y turno |

## Métricas de Población

| Métrica | Fórmula | Notas |
|---------|---------|-------|
| **Pacientes activos** | Pacientes con ≥1 cita en los últimos 12 meses | Por clínica |
| **Pacientes nuevos** | Pacientes con primera cita en el período | Por mes y clínica |
| **Tasa de retención** | `(pacientes con ≥2 citas / pacientes con 1 cita) * 100` | Por período de 6 meses |
| **Pacientes por clínico** | `count(pacientes asignados) / count(clínicos)` | Promedio por sede |

## Métricas Financieras

| Métrica | Fórmula | Notas |
|---------|---------|-------|
| **Ingreso por consulta** | `sum(facturado) / count(consultas)` | Promedio, puede incluir seguros |
| **Tasa de facturación rechazada** | `(facturas rechazadas / total facturas) * 100` | Por aseguradora y período |
| **Costo por paciente atendido** | `costos operativos clínica / pacientes atendidos` | Por clínica y mes |
| **Tiempo promedio de cobro** | Días desde factura hasta pago recibido | Por aseguradora |

## Cumplimiento

| Métrica | Fórmula | Notas |
|---------|---------|-------|
| **Tasa de auditoría HIPAA** | `(controles cumplidos / total controles) * 100` | Evaluación mensual |
| **Incidentes de seguridad** | Conteo de accesos no autorizados o brechas | Reporte trimestral obligatorio |
| **Tiempo de respuesta a incidentes** | Horas desde detección hasta resolución | SLA: < 24h |

---

> **Uso:** Estas métricas alimentan dashboards en `uis/backoffice`, skills de análisis y reportes automáticos.
> **Formato ID:** Pacientes `HC-P-XXXXXXXX`, Clínicas `HC-C-XXXX`, Citas `HC-A-XXXXXXXX`.