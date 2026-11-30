---
id: FOR-003
title: "Formalización SUN-FUN — Nota 3: Inicialización, Avenida 4, Subcuenta LS(kappa) y Reconciliación"
tags:
  - formalizacion
  - inicializacion
  - avenida-4
  - subutilizacion
  - SII-2026-2
estado_trabajo: consolidado_S02
acuerdo_equipo: acordado_con_IP
actualizado: 2026-11-29
---

# Formalización SUN-FUN — Nota 3: Inicialización ($SUN_{t_0}$), Avenida 4 y Subcuenta $LS(\kappa)$

> [!info] Rol de esta nota
> Consolida los acuerdos `A-001`–`A-008` de la reunión con el IP (ver [[00_Interfaz_Reunion_IP]] y [[06 - Registro de decisiones y pendientes]]) sobre la base empírica verificada del Catastro SII `2026_2` (`outputs/summary_sii_2026_2.json` y `outputs/tables/*.csv`). Se articula directamente con [[F01_Formalizacion_SUN-FUN]] y [[F02_Formalizacion_SUN-FUN]].

---

## 1. Objeto de estudio y el problema de inicialización en catastros transversales

El proyecto mide **transiciones de estado físico-tributario de utilización del suelo** ($LV \leftrightarrow LU$, sobre suelo comercializable **efectivo** ex-BNUP), **no** depreciación del recurso suelo (el suelo es un activo natural no producido AN.211; la depreciación y la vida útil $\tau_{\text{vida}}=80$ años corresponden a las estructuras AN.112). Al reconstruir series históricas $t \in [t_0, T_{\mathrm{cat}}]$ ($t_0 \in \{1940, 1946, 1980\}$) desde un único corte transversal ($T_{\mathrm{cat}}=2026$), surgen dos sesgos estructurales opuestos por ausencia de un registro histórico de estructuras demolidas:

1. **Demolición sin reemplazo ($LU \to LV$, flujo de salida $D_t^{\mathrm{out}}$):** un predio construido en $t_1$ cuya estructura fue demolida antes de $T_{\mathrm{cat}}$ sin reedificación aparece hoy como sitio eriazo (`W`), sin huella de su ocupación pasada.
2. **Demolición con reedificación ($LU \to LU$, reemplazo $R_t$):** la nueva construcción en $t_2 > t_1$ **sobrescribe** el año original $t_1$ (*year-built overwriting bias*). En consecuencia, la inducción hacia atrás desde el catastro vigente:
   $$
   SUN_t^{\mathrm{obs}}(\kappa) = LU_{T_{\mathrm{cat}},\kappa} - \sum_{\tau = t+1}^{T_{\mathrm{cat}}} FUN_\tau(\kappa)
   $$
   es exacta en $T_{\mathrm{cat}}$, pero **subestima el stock neto histórico verdadero $\Phi_t$** conforme retrocede $t$ (pues $SUN_t^{\mathrm{obs}}$ asume $R_\tau = 0$ para $\tau > t$). Bajo una tasa anual de reemplazo $\lambda$ sobre el stock (calibrada en $\lambda \approx 0{,}007/\text{año}$ según las revisiones de 2018–2024 de Sección 2.2), la cota ajustada por reedificación es:
   $$
   \hat{\Phi}_t(\lambda) = \min\!\left(LU_{T_{\mathrm{cat}},\kappa},\; \frac{SUN_t^{\mathrm{obs}}(\kappa)}{(1-\lambda)^{T_{\mathrm{cat}}-t}}\right).
   $$

---

## 2. Reconciliación terminológica y contable (`D6-D`): $SUN_t^{\mathrm{obs}}$, $FAC_t^{40}$ y `NBY`

Para resolver la ambigüedad entre la Figura 5 (ventana móvil de 40 años) y la Tabla 3 (stock acumulado total) del documento de trabajo, y fijar la convención terminológica **`D6-D`**:

- **Suelo «efectivo» vs. «neto»:** Se conservan los símbolos observados $FUN_t$, $SUN_t^{\mathrm{obs}}$ y $FAC_t^{40}$ aclarando que miden **suelo comercializable «efectivo» (descontando BNUP)**, mientras **«neto (de demoliciones)»** se reserva exclusivamente para los objetos intertemporales $\varphi_t = FUN_t - D_t$ y $\Phi_t$.
- **Ventana móvil ($FAC_t^{40}$, nota 15 p. 5) vs. Stock acumulado ($SUN_t^{\mathrm{obs}}$):**
  $$
  FAC_t^{40}(\kappa) = \sum_{k=0}^{39} FUN_{t-k}(\kappa), \qquad \theta_t^{40}(\kappa) \equiv \frac{FAC_t^{40}(\kappa)}{SUN_t^{\mathrm{obs}}(\kappa)}.
  $$
  En el Gran Santiago ($\kappa = 0{,}01$), $FAC_t^{40}$ pasa de cubrir el **`85,67 %`** del stock observado en 1980 (`12.485,4` de `14.573,3 ha`) a cubrir solo el **`63,34 %`** en 2023 (`28.121,4` de `44.400,1 ha`) y **`61,5 %`** en 2025, porque cohortes edificadas en 1941–1985 siguen en pie pero superan los 40 años. $FAC_t^{40}$ mide **renovación y expansión reciente de 40 años**, no el stock total utilizado.
- **Cuenta separada `NBY` (*No Built-Year*):** Los terrenos con destino no-`W` que carecen de líneas de construcción fechadas (canchas, estacionamientos abiertos, instalaciones no tasadas por año, nota 19 p. 6) suman **`6.763,6 ha`** en RM (`4.530,2 ha` en GS; `2.233,4 ha` en RM Resto) y se reportan como cuenta aparte para no contaminar la serie temporal.

---

## 3. Arquitectura de la Avenida 4 (`D5-A`): $SUN_t^{\mathrm{prop}}$ vs. $SUN_t^{\mathrm{prim}}$

Siguiendo la crítica comparada de HISDAC-US ([[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]]) y el acuerdo **`D5-A`**:

1. **Estimador principal ($SUN_t^{\mathrm{prop}}(\kappa)$):** Mantiene la asignación proporcional $a_{i\ell} = A_i b_{i\ell}/B_i$ dentro del predio $i \in \mathcal{P}_\kappa$, preservando exactamente la identidad contable $\Delta SUN_t^{\mathrm{prop}} = FUN_t$.
2. **Cota superior micro-predial ($SUN_t^{\mathrm{prim}}(\kappa)$ / `FBUY`):** Asigna todo el terreno $A_i$ al año de su primera línea de construcción sobreviviente $y_i^{\min} = \min_{\ell \in L_i} y_{i\ell}$:
   $$
   SUN_t^{\mathrm{prim}}(\kappa) = \sum_{i \in \mathcal{P}_\kappa} A_i \, \mathbf{1}\{y_i^{\min} \le t\}.
   $$
3. **Medida de activación intra-predial pos-$t_0$:**
   $$
   R_{t_0}^{\mathrm{intra}}(\kappa) \equiv SUN_{t_0}^{\mathrm{prim}}(\kappa) - SUN_{t_0}^{\mathrm{prop}}(\kappa) = \sum_{i \in \mathcal{P}_\kappa:\, y_i^{\min} \le t_0} \left(A_i - s_{i,t_0}^{\mathrm{prop}}\right) \ge 0.
   $$

**Propiedad estructural clave:** En el **`72,5 %`** de los predios activos de la RM (`56,0 %` con 1 sola línea + `16,5 %` con varias líneas del mismo año; `62,3 %` del área), $SUN^{\mathrm{prop}} \equiv SUN^{\mathrm{prim}}$ y $R_{t_0}^{\mathrm{intra}} = 0$ exactamente. La brecha proviene íntegramente del `27,5 %` de predios multi-año (`37,7 %` del área).

| Escala ($\kappa=0{,}01,\; t_0=1980$) | $SUN_{1980}^{\mathrm{prop}}$ (ha) | $SUN_{1980}^{\mathrm{prim}}$ (ha) | $R_{1980}^{\mathrm{intra}}$ (ha) | % del flujo pos-1980 en predios pre-1980 | $\ln(S_{2023}/S_{1980})$ `prop` vs. `prim` |
|---|---:|---:|---:|---:|---|
| **Gran Santiago (GS)** | `14.573,3` | `18.367,6` | `3.794,3` | `12,38 %` | `1,114` vs. `0,888` |
| **Región Metropolitana (RM)** | `17.791,6` | `22.399,2` | `4.607,6` | `8,05 %` | `1,404` vs. `1,179` |
| **Nacional (NAC)** | `63.251,4` | `78.079,3` | `14.827,9` | `6,54 %` | `1,464` vs. `1,261` |

*(Fuente verificada: `outputs/summary_sii_2026_2.json` y `outputs/tables/sensibilidad_inicializacion_SUN_t0.csv`).*

---

## 4. Partición del potencial $LN$ y dinámica de la subcuenta $LS_t(\kappa)$ (`D4-A` + `D4-C`)

De acuerdo con **`D4-A`** y **`D4-C`**, el potencial de suelo útil efectivo no agrícola $LN$ (`L1_noag_total`) se mantiene fijo como denominador de referencia, descomponiéndose en cada año $t$:

$$
LN = LU_t(\kappa) + LV_W + LS(\kappa) + \text{NBY} \quad \Longrightarrow \quad u_t^{\mathrm{fijo}}(\kappa) = \frac{SUN_t^{\mathrm{obs}}(\kappa)}{LN}, \qquad u_t^{\mathrm{filt}}(\kappa) = \frac{SUN_t^{\mathrm{obs}}(\kappa)}{LN(\kappa)}
$$

donde $LN(\kappa) = LN - LS(\kappa)$. Al reconstruir la trayectoria anual $LS_t(\kappa)$ de los predios subutilizados ($0 < \text{FAR}_{2026} < \kappa$) en `outputs/tables/d4_subcuenta_LS_y_sensibilidad_LN.csv`, emergen tres hallazgos empíricos robustos:

1. **Concentración periurbana y rural no agrícola de $LS(\kappa)$:** En 2026 en la RM, bajo $\kappa=0{,}01$, $LS(0{,}01) = \mathbf{9.985{,}4\text{ ha}}$ (`64,62 %` en área rural no agrícola `R` y `69,8 %` fuera del GS); bajo $\kappa=0{,}05$, $LS(0{,}05) = \mathbf{27.764{,}2\text{ ha}}$ (`67,53 %` en `R` y `74,5 %` fuera del GS, `20.687,5 ha` en `RM_RESTO`).
2. **Sesgo de techo al excluir $LS(\kappa)$ del denominador (`D4-B` vs. `D4-A`):** Mantener $LN$ fijo sitúa la tasa de utilización de la RM en 2026 en **`61,02 %`** ($\kappa=0{,}01$) y **`46,57 %`** ($\kappa=0{,}05$), frente a **`66,42 %`** (`+5,39 pp`) y **`60,15 %`** (`+13,58 pp`) si se recorta el denominador a $LN(\kappa)$ (en `RM_RESTO` bajo $\kappa=0{,}05$ la brecha alcanza **`+13,67 pp`**: `26,48 %` vs. `40,15 %`).
3. **Graduación histórica desde subutilización hacia $\mathcal{P}_\kappa$:** En la RM, **`1.870` predios (`3.290,8 ha`)** bajo $\kappa=0{,}01$ y **`15.706` predios (`5.658,5 ha`)** bajo $\kappa=0{,}05$ comenzaron su historia constructiva con $B_i(y_i^{\min})/A_i < \kappa$ y posteriormente «graduaron» por nuevas edificaciones hasta superar $\kappa$ en 2026 (`10.970` predios / `3.442,3 ha` en el Gran Santiago bajo $\kappa=0{,}05$).

---

> [!example] Cable a tierra · Ejemplo mínimo de `F03` (`D4` + `D5-A`)
> Considere **2 predios** de $1.000\text{ m}^2$ cada uno (en $LN = 2.000\text{ m}^2$ fijo) observados en $t_0=1980$ y $2026$ bajo $\kappa = 0{,}05$:
> - **Predio A:** construye $200\text{ m}^2$ en 1970 y amplía $800\text{ m}^2$ en 2010 ($\text{FAR}_{2026}=1{,}00 \ge 0{,}05$). En 1980, $SUN_{1980}^{\mathrm{prop}} = 200\text{ m}^2$, $SUN_{1980}^{\mathrm{prim}} = 1.000\text{ m}^2$ y la activación intra-predial pos-1980 es $R_{1980}^{\mathrm{intra}} = 800\text{ m}^2$.
> - **Predio B:** construye un galpón de $30\text{ m}^2$ en 1995 ($\text{FAR}_{2026}=0{,}03 < 0{,}05$). Bajo `D4-A`, no desaparece de la ciudad: ingresa a la subcuenta de suelo subutilizado $LS(0{,}05) = 1.000\text{ m}^2$, manteniendo $u_{2026}^{\mathrm{fijo}} = 1.000/2.000 = 50\,\%$ (frente a $u_{2026}^{\mathrm{filt}} = 100\,\%$ si se excluyera del denominador).

---

## 5. Agenda de investigación futura (acordada con el IP)

1. **Separación formal de margen extensivo vs. margen intensivo de densificación (`D5-C`):** En la reunión con el IP **no** se optó por utilizar el enfoque de margen extensivo vs. intensivo en los resultados de la versión actual (donde $R_{t_0}^{\mathrm{intra}}$ opera estrictamente como cota micro-predial y medida de activación escalonada / revelación *ex-post* de subutilización). Desarrollar una formalización contable específica que separe stock extensivo de incorporación predial ($SUN_t^{\mathrm{prim}}$) y flujos de densificación intensiva ($\Delta\text{FAR}$ por líneas posteriores) queda planteado explícitamente como **futura investigación**.
2. **Panel longitudinal con todas las bases históricas disponibles del Catastro SII:** Superar el análisis apoyado en una única base catastral de corte (o en un contraste puntual entre dos fechas) integrando **todas las olas históricas disponibles del Catastro SII** enlazadas a nivel de rol y línea, con el fin de identificar directamente y de forma más refinada la dinámica de demoliciones sin reemplazo ($LU \to LV$, $D_t^{\mathrm{out}}$), demoliciones con reedificación/sobrescritura ($LU \to LU$, $R_t$) y rezagos de inscripción, avanzando hacia la estimación empírica de los verdaderos objetos **netos de demoliciones** ($\Phi_t, \varphi_t$).
3. **Módulo espacial $1\times 1\text{ km}$ con índice `IPU` y auditoría de Tabla 1 (`D7-D` `[DEPENDENCIA EXTERNA]`):** Una vez recibida la base geocodificada de roles, incorporar la auditoría completa de Tabla 1 (`40.384` faltantes reales / `36.963` omitidos) y la agregación **predio efectivo $\to$ grilla $1\times 1\text{ km}$** con el índice geométrico `IPU` ([[01_Ficha_Leyk_Uhl_2018_HISDAC]]).

Relacionadas: [[F01_Formalizacion_SUN-FUN]] · [[F02_Formalizacion_SUN-FUN]] · [[00_Interfaz_Reunion_IP]] · [[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]].
