# Guía de Intuiciones de Resultados Empíricos SII · `cable-a-tierra-utsuelo`

> **Propósito:** Proveer claves de lectura rápida e intuiciones económicas/territoriales sobre las cifras verificadas del Catastro SII `2026_2` (`outputs/summary_sii_2026_2.json` y `outputs/tables/*.csv`) y desactivar las 5 trampas de interpretación más frecuentes al presentar resultados al IP o en seminarios.

---

## 1. Mapa rápido de órdenes de magnitud (Catastro SII `2026_2`)

Fuente verificada: `outputs/summary_sii_2026_2.json`.

| Magnitud (hectáreas) | Gran Santiago (36 cód. SII) | RM Resto (18 cód. SII) | Región Metropolitana (54 cód. SII) | Nacional |
|---|---:|---:|---:|---:|
| Suelo útil neto no agrícola total (`L1_noag_total` / $LN$) | 62.182,4 | 60.780,8 | **122.963,2** | 1.670.967,3 |
| — Con líneas de construcción (`LU_con_lineas_total`, $\kappa=0$) | 48.237,9 | 36.785,3 | **85.023,2** | 513.099,3 |
| — Con destino no-`W` pero sin líneas (`NBY` / sin año) | 4.530,2 | 2.233,4 | **6.763,6** | 81.482,2 |
| — Sitios eriazos (`W`, `LV_eriazos_W_total`) | 9.414,5 | 21.763,2 | **31.177,6** | 1.076.400,3 |
| Subutilizado excluido por $\kappa=0{,}01$ (`Excl_k01_ha`) | 3.015,2 (`684` un.) | 6.970,2 (`3.591` un.) | **9.985,4** (`4.275` un.) | 223.009,8 |
| Subutilizado excluido por $\kappa=0{,}05$ (`Excl_k05_ha`) | 7.076,6 (`9.497` un.) | 20.687,5 (`32.947` un.) | **27.764,2** (`42.444` un.) | 332.393,3 |
| Suelo agrícola total (`Agricola_Total`, fuera de $LN$) | 146.667,2 | 1.280.246,9 | **1.426.914,1** | 54.520.887,5 |

**Lectura intuitiva inmediata:**
1. **Dos mitades casi iguales en $LN$, pero muy distintas en saturación:** Gran Santiago (`62,2 mil ha`) y el resto de la RM (`60,8 mil ha`) tienen casi el mismo stock total de suelo no agrícola neto, pero GS ya tiene el **`77,6 %`** con líneas construidas ($\kappa=0$) frente a **`60,5 %`** en el resto de la RM (y más del doble de sitios eriazos `W` están fuera del GS: `21,8 mil ha` vs. `9,4 mil ha`).
2. **El umbral $\kappa$ "muerde" principalmente fuera del GS:** El **`69,8 %`** del área excluida en $\kappa=0{,}01$ (`6.970 / 9.985 ha`) y el **`74,5 %`** en $\kappa=0{,}05$ (`20.688 / 27.764 ha`) provienen del resto de la RM (parcelaciones, terrenos semi-rurales y grandes lotes industriales de baja ocupación inicial).

---

## 2. Claves interpretativas por fenómeno

### A. Desplazamiento del margen extensivo fuera del Gran Santiago (`tabla2_fun_decadas_gs_rm.csv`)
- Entre `1960–69` y `1990–99`, el Gran Santiago concentró entre el **`69 %`** y el **`88 %`** del flujo anual de utilización de suelo de la RM ($\kappa=0{,}01$).
- En `2020–25`, esa razón cae a **`0,31`** (`429,0 ha/año` en GS vs. `1.490,8 ha/año` en toda la RM).
- **Intuición para presentar:** El crecimiento en superficie (extensión horizontal) migró masivamente a las comunas periurbanas de la RM, mientras el GS compite cada vez más en **intensidad sobre suelo ya utilizado** (verticalización, renovación y densificación intra-predial).

### B. Brecha entre `SUN_prop` y `SUN_prim` al inicializar en $t_0 \in \{1940, 1946, 1980\}$ (`sensibilidad_inicializacion_SUN_t0.csv`)
- En **$t_0 = 1980$ ($\kappa=0{,}01$)**:
  - **GS:** `SUN_obs` = `14.573,3 ha` ($u_{1980} = 23{,}44\,\%$ de $LN$) vs. `SUN_FBUY` = `18.367,6 ha` ($29{,}54\,\%$). La brecha intra-predial $R_{1980}^{\mathrm{intra}} = 3.794{,}3\text{ ha}$ representa el **`12,38 %`** de todo el flujo pos-1980.
  - **RM:** `SUN_obs` = `17.791,6 ha` ($14{,}47\,\%$) vs. `SUN_FBUY` = `22.399,2 ha` ($18{,}22\,\%$). Brecha $R_{1980}^{\mathrm{intra}} = 4.607{,}6\text{ ha}$ (**`8,05 %`** del flujo pos-1980).
- **Intuición para presentar:** En el GS consolidado el peso de las ampliaciones/densificaciones sobre predios pre-1980 es más fuerte (`12,4 %`) que en la RM total (`8,1 %`), por eso el crecimiento logarítmico 1980–2023 en GS es más sensible a la regla de inicialización (`1,114` en `SUN_obs` vs. `0,888` en `SUN_FBUY`) que en la RM (`1,404` vs. `1,179`).

### C. Por qué `FAC_t^{40}` se despega de `SUN_t^{\mathrm{obs}}` después de 1980
- En 1980, casi todo el stock sobreviviente había sido construido después de 1940, así que la ventana de 40 años cubría **`85,7 %`** del stock observado en GS (`84,2 %` en RM).
- Hacia 2023–2025, las grandes cohortes constructivas de 1950–1983 (aún vivas) salen de la ventana móvil de 40 años y la cobertura cae a **`63,3 %`** (2023) y **`61,5 %`** (2025) en GS (`72,6 %` en RM 2023).
- **Intuición para presentar:** Una ventana móvil fija pierde representatividad como medida de *stock* a medida que la ciudad envejece con estructuras durables; en cambio, sigue siendo útil como termómetro de **renovación y expansión de mediano plazo (últimos 40 años)**.

### D. Rol del suelo con destino no-`W` sin líneas de construcción (`6.763,6 ha` en RM)
- Representa el **`5,5 %`** de $LN$ en la RM (`4.530,2 ha` en GS + `2.233,4 ha` en RM Resto): terrenos tributariamente ocupados (estacionamientos, canchas, equipamiento descubierto, bienes sin línea fechada) que no tienen año de construcción (`NBY` en terminología HISDAC-US).
- **Intuición para presentar:** Reportarlos en una cuenta aparte transparente evita inflar artificialmente el año de corte o esconder un 5,5 % del suelo no agrícola.

---

## 3. Cinco trampas de interpretación que debes desactivar

1. **Confundir utilización del suelo con depreciación del suelo:** El suelo no se deprecia; lo que cambia es su *estado de utilización* ($LV \leftrightarrow LU$) producto de flujos de construcción y demolición de estructuras.
2. **Confundir «rural» con «agrícola»:** En la RM hay `27.998,1 ha` de suelo *rural no agrícola* con líneas construidas (`32,9 %` de todo el `LU` con líneas). Ruralidad es una categoría espacial (`U/E/R`), no sinónimo de uso agrícola.
3. **Leer `SUN_obs` en 1940 (`2.807 ha` en RM) como la mancha urbana real de 1940:** Es solo el suelo de 1940 cuyas edificaciones **sobrevivieron sin reemplazo total hasta 2026**. Todo lo construido en 1940 y demolido/reedificado después queda sobrescrito en el año de la nueva estructura.
4. **Comparar tablas con distinto $\kappa$ sin advertirlo:** En el documento base v1, la Tabla 2 usa $\kappa=0$ mientras la Figura 5 y la Tabla 3 usan $\kappa=0{,}01$; presentar siempre $\kappa$ explícito (con $\kappa=0{,}01$ central y bandas $\kappa=0$ y $0{,}05$ según `D3-B`) evita falsas contradicciones.
5. **Cruzar códigos comunales SII con códigos CUT del INE:** El SII usa códigos internos (`13xxx`–`16xxx` en RM: `54` códigos para `52` comunas, con Santiago dividido en `13101`, `13134`, `13135`; y `16301` = Puente Alto mientras `16302` = Pirque). Un cruce directo por CUT corrompe silenciosamente las agregaciones GS vs. RM.
