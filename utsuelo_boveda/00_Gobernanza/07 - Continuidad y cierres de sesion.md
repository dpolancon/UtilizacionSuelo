---
id: GOB-007
tipo: gobernanza
estado: vigente
version: "1.0"
creado: 2026-11-29
actualizado: 2026-11-29
---

# Continuidad entre sesiones y cierres estandarizados

## Propósito

Garantizar que **cualquier agente o colaborador que retome el proyecto `UtilizacionSuelo`** arranque siempre con el contexto verificado de las sesiones previas, sin reconstruir decisiones desde cero ni confundir propuestas con acuerdos del equipo.

Esta regla opera de manera acoplada en **dos niveles**:
1. **Nivel bóveda (`utsuelo_boveda/`):** carpeta [[00_Indice_y_Protocolo_Cierre_Sesion|08_Cierres_de_Sesion]] y esta norma `GOB-007`.
2. **Nivel repositorio (descubrimiento automático de agentes):** archivo raíz `AGENTS.md` en `C:\ReposGitHub\UtilizacionSuelo\AGENTS.md`, cargado automáticamente al iniciar cualquier sesión de agente en este workspace.

---

## Protocolo obligatorio de arranque (para todo agente)

Antes de editar archivos, correr scripts o redactar notas sustantivas, todo agente debe leer en este orden:

1. **Gobernanza base:** [[00 - Leer primero]] y esta norma [[07 - Continuidad y cierres de sesion]].
2. **Último cierre de sesión:** abrir [[00_Indice_y_Protocolo_Cierre_Sesion]] y leer la nota `SXX_*.md` de la primera fila (sesión más reciente).
3. **Estado de decisiones y pipeline:** revisar [[00_Interfaz_Reunion_IP]] (estado vivo de `D1`–`D8`), [[06 - Registro de decisiones y pendientes]] y el último bloque `reset_boundary` en `passports/material_passport.yaml`.
4. **Skills locales del repositorio:** verificar las especializaciones vigentes en `.agents/skills/cable-a-tierra-utsuelo/` cuando la tarea involucre explicar formalizaciones, interpretar tablas SII o actualizar ejemplos/aprendizajes.

---

## Protocolo obligatorio de cierre de sesión

Al finalizar una sesión de trabajo (a pedido del usuario o al concluir un hito mayor), el agente debe ejecutar el procedimiento completo de [[00_Indice_y_Protocolo_Cierre_Sesion]]:

1. Crear `SXX_YYYY-MM-DD_Resumen_Corto.md` en `08_Cierres_de_Sesion/` a partir de [[PLANTILLA_Cierre_de_Sesion]], enlazando `sesion_anterior`.
2. Insertar la nueva sesión en la **primera fila** de la tabla índice en [[00_Indice_y_Protocolo_Cierre_Sesion]].
3. Registrar cambios sustantivos en [[06 - Registro de decisiones y pendientes]] y actualizar [[Estado y proximos pasos]] (y [[INICIO]] si cambia el acceso prioritario).
4. Consignar el `hash` vigente de `passports/material_passport.yaml` sin mutar entradas previas de `reset_boundary[]`.
5. Verificar `0` enlaces `[[...]]` rotos en toda `utsuelo_boveda/`.

---

## Higiene epistémica en notas de cierre

- **Sin acuerdos inventados:** distinguir siempre entre *acuerdo confirmado con el IP*, *casilla marcada pendiente de cierre*, *decisión organizativa del usuario* y *propuesta abierta del asistente*.
- **Sin datos fabricados:** toda cifra citada en un cierre debe existir en `outputs/` o en una nota verificada de `utsuelo_boveda/`.
- **Continuidad de historial:** las notas de cierre pasadas (`S01`, `S02`, ...) son registros históricos inmutables; las correcciones posteriores se documentan en la sesión siguiente señalando qué criterio se actualiza.
