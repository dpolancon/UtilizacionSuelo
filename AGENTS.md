# Reglas del Repositorio · `UtilizacionSuelo` (Contexto Obligatorio de Agentes)

Este archivo se carga automáticamente en toda sesión de agente ejecutada dentro de `C:\ReposGitHub\UtilizacionSuelo`. Su finalidad es asegurar continuidad verificada entre sesiones y respeto estricto a la gobernanza de `utsuelo_boveda/`.

## 1. Protocolo obligatorio de arranque (leer antes de actuar)

Al iniciar cualquier sesión en este repositorio, lee en este orden antes de editar archivos, ejecutar código o redactar propuestas:

1. `utsuelo_boveda/00_Gobernanza/00 - Leer primero.md` y `utsuelo_boveda/00_Gobernanza/07 - Continuidad y cierres de sesion.md`.
2. `utsuelo_boveda/08_Cierres_de_Sesion/00_Indice_y_Protocolo_Cierre_Sesion.md` y **la nota de cierre más reciente** (`SXX_*.md`, primera fila de la tabla índice).
3. `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` (estado vivo de decisiones `D1`–`D8`) y `passports/material_passport.yaml` (último bloque `reset_boundary` activo).

## 2. Reglas de higiene epistémica y dominio del proyecto

- **Separación gobernanza (`00_Gobernanza/`):** distinguir siempre *procedencia*, *verificación* y *adopción de equipo*. Nunca presentar propuestas del asistente ni casillas con `_pendiente en reunión_` como acuerdos cerrados del IP.
- **Utilización del suelo ≠ depreciación del suelo:** el proyecto estudia transiciones de estado ($LV \leftrightarrow LU$) inducidas por flujos de construcción y demolición, no depreciación del suelo.
- **Continuo no agrícola (`U/E/R`) ≠ agrícola:** el universo de estudio es el suelo no agrícola completo (`BRORGA2441N`) a lo largo del continuo urbano–extensión–rural; no confundir rural con agrícola.
- **Forense SII (`BRORGA2441`):** los códigos comunales de la columna 1 son códigos internos del SII (`13xxx`–`16xxx`, 54 códigos en RM / 36 en GS), **no** códigos CUT del INE; en `BRORGA2441AL` (`col 6 == '0000'`), la superficie en `col 5` está en hectáreas con 2 decimales implícitos (`/ 100.0`).
- **Cero fabricación y trazabilidad de passport:** toda cifra empírica debe citar un archivo verificado en `outputs/` o `utsuelo_boveda/`. Bajo `ARS_PASSPORT_RESET=1`, nunca mutar entradas previas de `reset_boundary[]` en `passports/material_passport.yaml`.
- **Skill específica del repositorio:** activar `.agents/skills/cable-a-tierra-utsuelo/` cuando se requieran ejemplos concretos (1–3 predios), intuiciones de resultados SII o registrar nuevos aprendizajes/especializaciones del proyecto.

## 3. Protocolo obligatorio de cierre de sesión

Cuando el usuario indique cerrar la sesión (o al concluir un hito mayor), seguir íntegramente `utsuelo_boveda/08_Cierres_de_Sesion/00_Indice_y_Protocolo_Cierre_Sesion.md`:
1. Crear `SXX_YYYY-MM-DD_Resumen_Corto.md` usando `PLANTILLA_Cierre_de_Sesion.md`.
2. Insertar la nueva sesión en la primera fila de `00_Indice_y_Protocolo_Cierre_Sesion.md`.
3. Actualizar `utsuelo_boveda/00_Gobernanza/06 - Registro de decisiones y pendientes.md` y `utsuelo_boveda/00_Inicio/Estado y proximos pasos.md`.
4. Verificar `0` enlaces `[[...]]` rotos en `utsuelo_boveda/`.
