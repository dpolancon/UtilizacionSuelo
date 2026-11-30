---
id: SES-000
tipo: indice_cierres_sesion
tags:
  - gobernanza
  - cierres-sesion
  - continuidad
  - protocolo-agentes
estado_trabajo: vigente
acuerdo_equipo: decision_usuario
autor_nota: asistente
creado: 2026-11-29
actualizado: 2026-11-30
---

# Índice y Protocolo Estandarizado de Cierres de Sesión

> [!important] Regla de arranque para todo agente del proyecto
> Antes de ejecutar cualquier tarea sustantiva en `UtilizacionSuelo`, **lee la nota de cierre más reciente** (primera fila de la tabla siguiente) junto con [[07 - Continuidad y cierres de sesion]], [[00_Interfaz_Reunion_IP]] y el último bloque `reset_boundary` de `passports/material_passport.yaml`. Esta obligación está anclada tanto en `00_Gobernanza/` como en la regla raíz `AGENTS.md` del repositorio.

---

## 1. Registro cronológico inverso de sesiones (más reciente arriba)

| Sesión | Nota de cierre | Fecha | Passport activo | Estado / Foco principal |
|---|---|---|---|---|
| **S03** | [[S03_2026-11-30_Suite_Pedagogica_Beamer_V1_V2_V3]] | 2026-11-30 | `d772ec460380` (`v0.5-s03-pedagogical-suite-ready`) | Suite pedagógica extendida (60 min) en LaTeX/Beamer: tres narrativas comparativas (`v1_equilibrada.pdf`, `v2_exhaustiva.pdf`, `v3_pausada.pdf`, puntaje 100 `ship`) + guiones sincronizados (`script_v1`–`v3`, `45,1`–`45,4 min`), `EC-08`/`EC-09`/`APR-010` en `cable-a-tierra-utsuelo` y `slides_sochigeo_2026/` preservado intacto. |
| **S02** | [[S02_2026-11-29_Consolidacion_F03_LS_y_Slides_SOCHIGEO]] | 2026-11-29 | `a890b1ee2a3e` (`v0.4-s02-sochigeo-ready`) | Acuerdos `A-001`–`A-008` cerrados, `F01`–`F03` consolidadas, series `LS_t(\kappa)` + auditoría Tabla 1 y ponencia Beamer SOCHIGEO (`sochigeo_2026_utsuelo.pdf` + `script.pdf`) compilada y verificada. |
| **S01** | [[S01_2026-11-29_Reconciliacion_HISDAC_ReunionIP_y_Skill]] | 2026-11-29 | `84e30bdd5df1` (`v0.3-ip-meeting-ready`) | Replicación SII `2026_2`, corpus cerrado HISDAC-US, mesa `D1`–`D8` (marcas parciales IP), skill `cable-a-tierra-utsuelo` e infraestructura de cierres de sesión. |

*(Al cerrar una nueva sesión `S02`, `S03`, ..., insertar siempre la nueva fila **en la parte superior** de esta tabla).*

---

## 2. Convención de nombres y plantilla oficial

- **Formato de nombre:** `SXX_YYYY-MM-DD_Resumen_Corto.md` (con `XX` correlativo de dos dígitos: `S01`, `S02`, `S03`..., sin tildes ni espacios en el nombre de archivo para evitar fricciones en scripts y enlaces).
- **Plantilla obligatoria:** [[PLANTILLA_Cierre_de_Sesion]] (`SES-TPL`).
- **ID en frontmatter:** `SES-001`, `SES-002`, `SES-003`...

---

## 3. Protocolo estandarizado de cierre (5 pasos)

Al solicitar el usuario el cierre de una sesión (o al concluir un bloque mayor de trabajo):

1. **Crear la nota `SXX_YYYY-MM-DD_Resumen_Corto.md`** en `utsuelo_boveda/08_Cierres_de_Sesion/` copiando exactamente la estructura de 8 secciones de [[PLANTILLA_Cierre_de_Sesion]] (enlazando `sesion_anterior` al cierre previo).
2. **Actualizar esta tabla índice** (Sección 1 arriba), colocando la sesión recién cerrada en la primera fila.
3. **Sincronizar la gobernanza y la navegación de la bóveda:**
   - Registrar decisiones sustantivas, cambios de reglas o nuevos artefactos clave en [[06 - Registro de decisiones y pendientes]].
   - Actualizar [[Estado y proximos pasos]] (y [[INICIO]] si cambia el punto de entrada prioritario).
   - Si hubo nuevos aprendizajes o ejemplos reutilizables, proponer o ejecutar el refinamiento de `.agents/skills/cable-a-tierra-utsuelo/`.
4. **Respetar el Material Passport (`passports/material_passport.yaml`):**
   - Registrar en el frontmatter de `SXX` el `hash` del último `reset_boundary` vigente.
   - Nunca mutar entradas previas de `reset_boundary[]`; solo añadir una entrada nueva (`kind: boundary` o `kind: resume`) cuando efectivamente se avance de etapa en `/academic-pipeline`.
5. **Verificación previa a entregar el cierre:**
   - Comprobar que todos los `[[wikilinks]]` nuevos resuelvan sin enlaces rotos (`0` rotos en toda la bóveda).
   - Separar explícitamente *hechos verificados*, *marcas/decisiones confirmadas con el IP* y *asuntos aún abiertos* (sin inventar acuerdos).

---

## 4. Vínculos de gobernanza relacionados

- Regla constitutiva: [[07 - Continuidad y cierres de sesion]] (`GOB-007`)
- Punto de entrada de gobernanza: [[00 - Leer primero]] (`GOB-000`)
- Ciclo de trabajo y versiones: [[04 - Ciclo de trabajo y versiones]] (`GOB-004`)
- Registro de decisiones: [[06 - Registro de decisiones y pendientes]] (`GOB-006`)
- Estado general de la bóveda: [[Estado y proximos pasos]] · [[INICIO]]
