# Registro de Aprendizajes y Especializaciones · `cable-a-tierra-utsuelo`

> **Propósito:** Bitácora viva y específica del repositorio `UtilizacionSuelo` donde se consolidan aprendizajes conceptuales, correcciones empíricas, especializaciones metodológicas y el estado de acuerdos del equipo (`D1`–`D8`) que refinan esta skill.  
> **Regla de gobernanza (`utsuelo_boveda/00_Gobernanza/`):** Distinguir siempre *procedencia*, *verificación* y *adopción de equipo*. No borrar entradas anteriores cuando cambie un criterio; marcar el estatus como `reemplazado_por: APR-XXX`.

---

## Esquema de estados de gobernanza
- `verificado_repo`: hecho empírico o estructural verificado directamente en código/datos/PDF del repositorio.
- `acordado_IP`: decisión con marca y respaldo explícito del IP en `00_Interfaz_Reunion_IP.md` o `06 - Registro de decisiones y pendientes.md`.
- `marcado_pendiente_cierre`: opción marcada en `00_Interfaz_Reunion_IP.md` cuyo campo `Acuerdo / Observación IP` aún figura pendiente de cierre formal.
- `en_discusion`: alternativa metodológica abierta o estacionada para trabajo futuro.

---

## Aprendizajes fundacionales y especializaciones vigentes

### APR-001 · Utilización del suelo (transiciones de estado) vs. depreciación del suelo
- **Fecha:** 2026-11-27 · **Categoría:** Corrección conceptual · **Estado:** `verificado_repo` (corrección explícita del usuario)
- **Fuente:** `passports/stage1_scoping_brief.md`, `utsuelo_boveda/06_Literatura_HISDAC/04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo.md`.
- **Aprendizaje:** El proyecto estudia **utilización del suelo** (transiciones entre suelo vacante $LV$ y suelo utilizado $LU$ mediadas por flujos de construcción y demolición de estructuras), **no** depreciación del suelo. Separar siempre demolición sin reemplazo ($LU \to LV$, $-D_t^{\text{out}}$) de reedificación con sobrescritura ($LU \to LU$, $R_t$).
- **Impacto en la skill:** Moldea `EC-05` y la Trampa 1 de `guia_intuiciones_resultados_sii.md`.

### APR-002 · Continuo urbano–extensión–rural (`U/E/R`) sin confundir rural con agrícola
- **Fecha:** 2026-11-27 · **Categoría:** Especialización de dominio · **Estado:** `verificado_repo` (definición explícita del usuario)
- **Fuente:** `utsuelo_boveda/06_Literatura_HISDAC/03_Unidades_Copropiedad_y_Continuo_Urbano_Rural.md`, `outputs/summary_sii_2026_2.json`.
- **Aprendizaje:** El universo de interés es el **suelo no agrícola completo** (`BRORGA2441N`) a lo largo del continuo espacial `U`–`E`–`R` (especialmente relevante cuando se construyan mapas continuos de densificación). Nunca equiparar «rural» con «agrícola».
- **Impacto en la skill:** Moldea `EC-06` y la Trampa 2 de `guia_intuiciones_resultados_sii.md`.

### APR-003 · Trampa de códigos comunales SII (`BRORGA2441`) y escalas de superficie agrícola
- **Fecha:** 2026-11-27 · **Categoría:** Forense de datos SII · **Estado:** `verificado_repo`
- **Fuente:** `scripts/run_sii_2026_2_empirical.py`, `outputs/summary_sii_2026_2.json`.
- **Aprendizaje:** (1) La columna 1 de `BRORGA2441` usa **códigos comunales internos del SII**, no códigos CUT del INE: la RM abarca 4 direcciones regionales (`13xxx`–`16xxx`) con **54 códigos para 52 comunas** (Santiago se divide en `13101`, `13134`, `13135`) y Gran Santiago corresponde a **36 códigos** (prefijos `131/141/151/161` + `16301` Puente Alto + `16401` San Bernardo; `16302` es Pirque). (2) En `BRORGA2441AL` (`col 6 == '0000'`), la superficie en `col 5` viene en hectáreas con 2 decimales implícitos (`/ 100.0 = ha`).
- **Impacto en la skill:** Incorporado en la Trampa 5 de `guia_intuiciones_resultados_sii.md`.

### APR-004 · Unidad predial, copropiedades (`D2-A`) y sensibilidad a `\kappa` (`D1`, `D3`, `D4`)
- **Fecha:** 2026-11-29 · **Categoría:** Decisiones metodológicas (Bloque I) · **Estado:** `acordado_IP` *(consolidado y ampliado en `APR-008`)*
- **Fuente:** `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` (líneas 35–74).
- **Aprendizaje / Especialización:**
  - **D1 (`D1-A` y `D1-B` marcados):** Equivalencia condicional predio vs. línea bajo asignación proporcional; queda estacionada en `D1-C` la prueba de robustez dinámica donde el predio ingresa al universo cuando la sumatoria acumulada de sus líneas supera $\kappa$.
  - **D2 (`D2-A` acordado):** Consolidar líneas de copropiedad sobre el paño matriz `9xxxx` (`BUPL-predial`) porque el prorrateo (`D2-B`) puede acarrear doble contabilidad.
  - **D3 (`D3-B` marcado, observación pendiente):** Especificación central $\kappa=0{,}01$ en figuras principales y bandas $\kappa=0$ y $\kappa=0{,}05$ en tablas resumen.
  - **D4 (`D4-A` y `D4-C` acordados):** Mantener $LN$ fijo con especial interés en la dinámica de la subcuenta de **suelo subutilizado** $LS(\kappa)$ dentro de $LA(\kappa) = LV_W + LS(\kappa)$, estimando en paralelo la razón sobre $LN(\kappa)$ como análisis de sensibilidad.
- **Impacto en la skill:** Reflejado en `EC-01`, `EC-03` y `EC-04`. Al presentar ejemplos de `D4`, mostrar siempre el rol de $LS(\kappa)$ y el contraste de sensibilidad `D4-A` vs. `D4-B`.

### APR-005 · Arquitectura de la Avenida 4 (`D5-A`) y agenda futura margen extensivo/intensivo (`D5-C`)
- **Fecha:** 2026-11-29 · **Categoría:** Formalización Avenida 4 (Bloque II) · **Estado:** `acordado_IP`
- **Fuente:** `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` (líneas 79–87).
- **Aprendizaje / Especialización:** Se adopta **`D5-A`**: mantener $SUN_t^{\mathrm{prop}}(\kappa)$ como estimador principal (preservando $\Delta SUN_t = FUN_t$) y reportar $SUN_t^{\mathrm{prim}}(\kappa)$ y $R_{t_0}^{\mathrm{intra}}(\kappa)$ como cota superior micro-predial y medida de activación intra-predial pos-$t_0$. Separar formalmente stock y flujos en margen extensivo e intensivo (`D5-C`) implica un cambio metodológico respecto al documento de trabajo y queda explícitamente como **agenda de investigación futura** (destacar en la presentación).
- **Impacto en la skill:** Reflejado en `EC-02` y `EC-07`; nunca presentar `D5-C` como el estimador central actual sino como extensión futura.

### APR-006 · Alerta terminológica `D6-D`: inversión «efectivo» vs. «neto»
- **Fecha:** 2026-11-29 · **Categoría:** Convención terminológica · **Estado:** `acordado_IP` *(consolidado en `APR-008`; reemplaza la convención v2 de `F01`)*
- **Fuente:** `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` (líneas 90–98) vs. `utsuelo_boveda/04_Formalizacion/F01_Formalizacion_SUN-FUN.md` (líneas 116–123).
- **Aprendizaje / Especialización:** En `F01` (v2) se reservaba «neto» para descuento de BNUP y «efectivo» ($\varphi_t, \Phi_t$) para demoliciones. En `00_Interfaz_Reunion_IP.md`, la opción marcada **`D6-D`** invierte esa convención: reserva **«efectivo»** para BNUP y **«neto»** ($\varphi_t, \Phi_t$) para demoliciones, manteniendo separadas $SUN_t$ (stock acumulado), $FAC_t^{40}$ (ventana móvil de 40 años) y las `6.764 ha` sin fecha (`NBY`).
- **Impacto en la skill:** Hasta que `F01` y `GOB-006` se actualicen formalmente, al usar adjetivos «neto» o «efectivo» en ejemplos o diapositivas explicitar entre paréntesis a qué descuento se refiere (BNUP vs. demoliciones) para evitar ambigüedad.

### APR-007 · Reproducción actualizada y reporte prolijo de discrepancias (`D7-D`) y alcance pendiente (`D8`)
- **Fecha:** 2026-11-29 · **Categoría:** Datos e insumos (Bloque III) · **Estado:** `acordado_IP` *(actualizado por `APR-008` en S02)*
- **Fuente:** `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` (líneas 103–122).
- **Aprendizaje / Especialización:** En `D7-D` se marca reproducir los gráficos con la base actualizada y reportar con mayor prolijidad la discrepancia numérica de Tabla 1 (`36.963` registros) analizando sus consecuencias. `D8` (audiencia, fecha y alcance exacto entre diapositivas y copia `v2`) permanece pendiente de confirmación.
- **Impacto en la skill:** Al preparar ejemplos en **Modo C (Beamer)**, evitar asumir una audiencia fija hasta que se cierre `D8`. *(Nota S02: `D8` quedó cerrado en `APR-008`: SOCHIGEO dic. 2026, 20 min totales, foco exclusivo en presentación respaldada por `F01`–`F03`.)*

### APR-008 · Consolidación post-reunión IP (`D1`–`D8`), dinámica de `LS_t(\kappa)` y auditoría de Tabla 1 (`S02`)
- **Fecha:** 2026-11-29 · **Categoría:** Decisión IP + Especialización metodológica · **Estado:** `acordado_IP`
- **Fuente:** `utsuelo_boveda/00_Gobernanza/06 - Registro de decisiones y pendientes.md` (`A-001`–`A-008`), `utsuelo_boveda/04_Formalizacion/F03_Inicializacion_y_Stock_Inicial.md`, `outputs/tables/d4_subcuenta_LS_y_sensibilidad_LN.csv`, `outputs/tables/d7_auditoria_tabla1_y_roles_rm.csv`.
- **Aprendizaje / Especialización:**
  1. **Nomenclatura definitiva (`D6-D`):** se conservan los símbolos observados $SUN_t$, $FUN_t$ y $FAC_t^{40}$ aclarando que miden **suelo comercializable «efectivo» (ex-BNUP)**, mientras **«neto (de demoliciones)»** se reserva exclusivamente para $\Phi_t$ y $\varphi_t = FUN_t - D_t$.
  2. **Dinámica de subutilización (`D4-A` + `D4-C`):** además de mantener $LN$ fijo con $LS(\kappa)$ dentro de $LA(\kappa) = LV_W + LS(\kappa)$, se mide la serie anual $LS_t(\kappa)$ (GS vs. RM Resto y U/E vs. R), el stock/flujo de predios que «graduaron» desde $\text{FAR}_t < \kappa$ hacia $\ge \kappa$, y la sensibilidad $u_t$ sobre $LN$ fijo vs. $LN(\kappa)$.
  3. **Auditoría forense de Tabla 1 (`D7-D`):** `2.470.844 + 654.387 + 47.431 = 3.172.662` (`98,74 %` de `3.213.046`). El residuo no localizado real es `40.384` (`1,26 %`), pero la tabla imprimió `3.421` (`0,11 %` etiquetado `1,26%`), omitiendo `36.963` registros (`1,15 %`). No altera las series agregadas no espaciales (`FUN`/`SUN`/`FAC^40`), pero introduce riesgo de subcobertura periférica en mapas $1\times 1\text{ km}$.
  4. **Ponencia SOCHIGEO (`D8-A`/`D8-B`):** diciembre 2026, `20 min` totales (`15 min` exposición + `5 min` preguntas), tono de ponencia de autores con 3 cajas **Modo C** (*1 predio, 2 fechas, 1 conclusión*).
- **Impacto en la skill:** Actualiza la nomenclatura de `EC-01`–`EC-07` y activa el **Modo C (Beamer)** para el mazo `slides_sochigeo_2026/`.

### APR-009 · Delimitación de resultados actuales frente a agenda futura: margen extensivo/intensivo y panel multi-catastro de demoliciones
- **Fecha:** 2026-11-29 · **Categoría:** Decisión IP + Especialización metodológica · **Estado:** `acordado_IP`
- **Fuente:** `utsuelo_boveda/00_Gobernanza/06 - Registro de decisiones y pendientes.md` (`A-005`, `A-006`), `utsuelo_boveda/04_Formalizacion/F03_Inicializacion_y_Stock_Inicial.md` (§5).
- **Aprendizaje / Especialización:** (1) En la versión actual **no** se adopta el enfoque de margen extensivo vs. intensivo (`D5-C`): los resultados de `FUN_t` y `SUN_t` describen el desplazamiento espacial del flujo de utilización efectiva (GS vs. RM Resto) y $R_{t_0}^{\mathrm{intra}}$ actúa como cota micro-predial / activación escalonada en predios multi-año. (2) Tanto la formalización de **margen extensivo vs. intensivo** (`D5-C`) como la integración de **todas las bases históricas disponibles del Catastro SII** (no solo un corte único) para identificar una dinámica de demoliciones más refinada ($\Phi_t, \varphi_t$) constituyen los dos ejes centrales de **futuras investigaciones**.
- **Impacto en la skill:** Evitar etiquetar los resultados actuales como "margen extensivo/intensivo" en explicaciones o diapositivas; ubicar explícitamente ambos ejes en la agenda de futuras investigaciones.

### APR-010 · Arquitectura pedagógica en tres tiempos y suite comparativa `V1/V2/V3` (60 min, `S03`)
- **Fecha:** 2026-11-30 · **Categoría:** Especialización metodológica · **Estado:** `verificado_repo` (decisión de diseño del usuario en `S03`)
- **Fuente:** `slides_pedagogico_2026/structure-plan.md`, `v1_equilibrada.tex`, `v2_exhaustiva.tex`, `v3_pausada.tex`.
- **Aprendizaje / Especialización:** Para audiencias de ciencias sociales, estudios urbanos y geografía con menor familiaridad algebraica, la exposición formal de `F01`–`F03` gana máxima claridad mediante una arquitectura en **tres tiempos** por bloque: (1) diccionario explícito de primitivas y mapa visual maestro antes de operar; (2) ecuaciones íntegras con `\underbrace` y spotlight progresivo Okabe–Ito en `overlayarea` (sin leer subíndices ni sumatorias en voz alta); y (3) lámina par con tabla aritmética **Cable a Tierra** conectada a cifras verificadas del SII `2026_2`. Se sistematizó además la triada de estudio de 60 min (`V1` equilibrada, `V2` exhaustiva con $\hat{\Phi}_t(\lambda)$ y $\beta_{i,t}$ en tronco, y `V3` pausada a nivel predial con indicadoras en apéndice), preservando intacto el corte SOCHIGEO de 20 min (`slides_sochigeo_2026/`).
- **Impacto en la skill:** Se añaden `EC-08` (etapas prediales + efectivo vs. neto de demoliciones) y `EC-09` (sesgo *look-back* + cota $\hat{\Phi}_t(\lambda)$) en `ejemplos_canonicos_metodologia.md`.

---

## Plantilla para futuros refinamientos

```markdown
### APR-XXX · Título breve del aprendizaje o especialización
- **Fecha:** YYYY-MM-DD · **Categoría:** [Corrección conceptual | Forense de datos | Decisión IP | Especialización metodológica] · **Estado:** [verificado_repo | acordado_IP | marcado_pendiente_cierre | en_discusion]
- **Fuente:** ruta en `utsuelo_boveda/`, `scripts/` u `outputs/`.
- **Aprendizaje / Especialización:** descripción concisa y accionable.
- **Impacto en la skill:** qué ejemplo (`EC-XX`), guía o modo se actualiza.
```
