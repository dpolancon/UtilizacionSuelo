---
id: SES-XXX
tipo: cierre_sesion
sesion_num: XX
fecha: YYYY-MM-DD
sesion_anterior: "[[SXX_YYYY-MM-DD_Anterior]]"
passport_hash_activo: "<12-hex-hash>"
passport_version: "<version_label>"
etapa_pipeline: "<stage-actual -> next-stage>"
estado_decisiones_ip: "<resumen breve D1-D8>"
siguiente_paso_prioritario: "<acción concreta de arranque para S(XX+1)>"
tags:
  - cierre-sesion
  - continuidad
  - gobernanza
estado_trabajo: cerrado
autor_nota: asistente
---

# Cierre de Sesión SXX · YYYY-MM-DD · <Título breve>

> [!abstract] Contexto de arranque en 30 segundos (para el agente de la próxima sesión)
> - **Dónde quedamos:** `<1–2 líneas con el estado exacto>`.
> - **Qué cambió en esta sesión:** `<1–2 líneas con los hitos principales>`.
> - **Por dónde partir al retomar:** `<acción #1 concreta y archivo/hash exacto>`.

---

## 1. Resumen ejecutivo

`<3–5 líneas sintetizando el objetivo trabajado, los resultados verificados y el estado en que queda el proyecto al cierre.>`

---

## 2. Hitos completados y artefactos producidos / modificados

| Tipo | Ruta / Nota | Qué se hizo | Estado de verificación |
|---|---|---|---|
| Bóveda / Código / Datos / Skill | `ruta/al/archivo` o `[[Nota]]` | Descripción concisa | Verificado / Borrador |

---

## 3. Decisiones, acuerdos y cambios de estado (`D1`–`D8` y `00_Gobernanza/`)

> Distinguir estrictamente **acuerdo confirmado del IP**, **marca preliminar pendiente de cierre**, **decisión organizativa del usuario** y **propuesta abierta del asistente**.

- **Decisiones metodológicas (`D1`–`D8`):** `<cambios respecto a la sesión anterior o estado vigente en [[00_Interfaz_Reunion_IP]]>`
- **Cambios de gobernanza:** `<entradas añadidas en [[06 - Registro de decisiones y pendientes]]>`

---

## 4. Aprendizajes, correcciones conceptuales y refinamientos de skills

- **Aprendizajes / correcciones clave de esta sesión:**
  - `<aprendizaje verificable y por qué importa para futuras sesiones>`
- **Estado de `.agents/skills/cable-a-tierra-utsuelo/`:**
  - `<nuevos EC-XX / APR-XXX añadidos o propuestos>`

---

## 5. Estado del Material Passport, pipeline y repositorio

- **Passport activo (`passports/material_passport.yaml`):** `hash: <...>` · `version_label: <...>` · `stage: <...>` → `next: <...>`.
- **Flags vigentes:** `ARS_PASSPORT_RESET=1`, `ARS_CLAIM_AUDIT=1`.
- **Estado Git / archivos locales:** `<indicar si hay cambios sin commitear, scripts ejecutados con exit 0, o insumos externos faltantes>`.

---

## 6. Bloqueos, alertas y preguntas abiertas

- `<Alerta terminológica, discrepancia de datos, insumo faltante o decisión pendiente que el siguiente agente NO debe pasar por alto.>`

---

## 7. Cola priorizada para la próxima sesión (`S(XX+1)`)

1. **[Prioridad 1]** `<tarea inmediata y criterio de término>`
2. **[Prioridad 2]** `<tarea siguiente>`
3. **[Prioridad 3]** `<tarea posterior>`

---

## 8. Checklist de higiene al cierre

- [ ] Índice [[00_Indice_y_Protocolo_Cierre_Sesion]] actualizado con esta sesión arriba.
- [ ] Cambios sustantivos anotados en [[06 - Registro de decisiones y pendientes]].
- [ ] [[Estado y proximos pasos]] sincronizado con la situación real.
- [ ] Cero enlaces `[[...]]` rotos en `utsuelo_boveda/`.
- [ ] Separación estricta entre hechos verificados, acuerdos del IP y propuestas abiertas.
