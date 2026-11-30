# Banco de Ejemplos Canónicos · `cable-a-tierra-utsuelo`

> **Propósito:** Colección viva de ejemplos mínimos (*toy examples*) aritméticamente verificables para ilustrar la metodología y los resultados del proyecto *Utilización de Suelo No Agrícola en Chile*.  
> **Regla de mantenimiento:** Al agregar nuevos casos, continuar la numeración correlativa (`EC-08`, `EC-09`, ...), respetar los 4 bloques del protocolo de `SKILL.md` y separar siempre los números ilustrativos de las cifras reales de `outputs/`.

---

## EC-01 · Contabilidad `LN_t = LU_t + LA_t`, umbral `\kappa` y subcuenta de suelo subutilizado `LS(\kappa)`

- **Actualizado:** 2026-11-29 · **Notas origen:** `utsuelo_boveda/04_Formalizacion/F01_Formalizacion_SUN-FUN.md`, `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` (D4).

### 1. La pregunta en simple
Cuando aplicamos un umbral mínimo de constructibilidad ($\kappa = 0{,}01$ o $0{,}05$) para descartar lotes casi vacíos con una estructura minúscula, ¿desaparece ese terreno de la ciudad o pasa a formar parte del suelo disponible?

### 2. Ejemplo mínimo verificable *(ilustrativo: 3 predios no agrícolas, ya netos de BNUP)*

| Predio | Descripción | Terreno $A_i$ ($\text{m}^2$) | Construido $B_i$ ($\text{m}^2$) | $\text{FAR}_i = B_i/A_i$ | Estado con $\kappa=0$ | Estado con $\kappa=0{,}01$ | Estado con $\kappa=0{,}05$ |
|---|---|---:|---:|---:|---|---|---|
| P1 | Sitio eriazo (`W`) | 1.000 | 0 | 0,000 | $LV_W$ | $LV_W$ | $LV_W$ |
| P2 | Terreno grande con galpón chico | 10.000 | 200 | 0,020 | $LU$ | $LU$ | **$LS(0{,}05)$** |
| P3 | Predio consolidado | 1.000 | 600 | 0,600 | $LU$ | $LU$ | $LU$ |
| **Total** | **Suelo útil neto ($LN$)** | **12.000** | **800** | — | $LU=11.000$ | $LU=11.000$ | $LU=1.000$ |

Al evaluar la razón de utilización $u = LU / LN$ con $\kappa = 0{,}05$:
- **Bajo D4-A ($LN$ fijo y $LA(\kappa) = LV_W + LS(\kappa)$):** $LU = 1.000$, $LA(0{,}05) = 1.000 + 10.000 = 11.000$, $LN = 12.000 \Rightarrow u = 1.000 / 12.000 = \mathbf{8{,}33\,\%}$.
- **Bajo D4-B (excluyendo P2 del denominador $LN(\kappa)$):** $LU = 1.000$, $LN(0{,}05) = 2.000 \Rightarrow u = 1.000 / 2.000 = \mathbf{50{,}00\,\%}$.

### 3. Intuición territorial / económica
Mantener $LN$ fijo (**D4-A**) evita la ilusión óptica de que la ciudad "está más llena" solo porque borramos del denominador los lotes subutilizados; en cambio, visibiliza la subcuenta $LS(\kappa)$ como una reserva real de suelo subutilizado con potencial de densificación o desarrollo futuro.

### 4. Puente al dato real y límite
- **Dato real SII `2026_2` (`outputs/summary_sii_2026_2.json`):** En la RM, $LN$ (`L1_noag_total`) es **`122.963,2 ha`** (`31.177,6 ha` de sitios eriazos `W`, `85.023,2 ha` con líneas construidas y `6.763,6 ha` con destino no-`W` sin líneas). El umbral $\kappa = 0{,}01$ mueve **`9.985,4 ha`** (`4.275` unidades) hacia $LS(0{,}01)$, y $\kappa = 0{,}05$ mueve **`27.764,2 ha`** (`42.444` unidades) hacia $LS(0{,}05)$.
- **Límite del ejemplo:** El filtro se evalúa sobre el catastro vigente ($\text{FAR}_i$ actual), por lo que no observa si P2 tuvo en el pasado otro destino o una estructura demolida sin reemplazo.

---

## EC-02 · `SUN_t^{\mathrm{prop}}` vs. `SUN_t^{\mathrm{prim}}` (`FBUY`) y el residuo `R_{t_0}^{\mathrm{intra}}(\kappa)`

- **Actualizado:** 2026-11-29 · **Notas origen:** `utsuelo_boveda/04_Formalizacion/F02_Formalizacion_SUN-FUN.md`, `utsuelo_boveda/06_Literatura_HISDAC/06_Avenida_4_frente_a_HISDAC_Analisis_Critico.md`, `00_Interfaz_Reunion_IP.md` (D5).

### 1. La pregunta en simple
Si un mismo predio tiene construcciones levantadas en distintos años, ¿cuánto de su terreno $A_i$ debemos considerar ya utilizado en un año histórico $t_0$?

### 2. Ejemplo mínimo verificable *(ilustrativo: 1 predio multi-año)*
Predio de $A_i = 1.000\text{ m}^2$ con dos líneas de construcción sobrevivientes ($B_i = 1.000\text{ m}^2$, $\text{FAR}_i = 1{,}00$):
- Línea 1: $b_{i1} = 200\text{ m}^2$ construida en **1970** $\Rightarrow a_{i1} = 1.000 \times (200/1.000) = 200\text{ m}^2$.
- Línea 2: $b_{i2} = 800\text{ m}^2$ construida en **2010** $\Rightarrow a_{i2} = 1.000 \times (800/1.000) = 800\text{ m}^2$.

Al evaluar el stock en **$t_0 = 1980$**:

| Estimador | Regla conceptual | Suelo contabilizado en 1980 | Flujo adicional en 2010 |
|---|---|---:|---:|
| $SUN_{1980}^{\mathrm{prop}}$ | Proporcional a lo ya construido ($a_{i1}$) | **200 m²** (20 %) | **+800 m²** |
| $SUN_{1980}^{\mathrm{prim}}$ | Todo el terreno desde la 1.ª línea ($y_i^{\min}=1970$) | **1.000 m²** (100 %) | **0 m²** (solo sube FAR) |
| **Diferencia $R_{1980}^{\mathrm{intra}}$** | $SUN_{1980}^{\mathrm{prim}} - SUN_{1980}^{\mathrm{prop}}$ | **800 m²** | — |

Además, el **sesgo *look-back* en 1970** es $\beta_{i,1970} = f_{i,1970}^{\text{ex-ante}} - f_{i,1970} = 1.000 - 200 = \mathbf{800\text{ m}^2}$: la ampliación de 2010 "encogió hacia atrás" el suelo que se habría asignado a 1970 si hubiéramos observado el catastro en 1970.

### 3. Intuición territorial / económica
- $SUN^{\mathrm{prop}}$ preserva la identidad $\Delta SUN_t = FUN_t$ y evita inflar el pasado en paños grandes casi vacíos, pero sufre **omisión retrospectiva** cuando predios ya ocupados se amplían después.
- $SUN^{\mathrm{prim}}$ captura el **margen extensivo** (cuándo dejó de ser terreno vacío), pero sufre **comisión retrospectiva** si un galpón mínimo de 1970 hace contar todo un lote gigante desde 1970 (advertencia de Leyk & Uhl, 2018, p. 9).
- $R_{t_0}^{\mathrm{intra}}$ mide exactamente cuánta superficie predial fue "activada después de $t_0$" en terrenos que ya tenían alguna edificación previa a $t_0$.

### 4. Puente al dato real y límite
- **Dato real SII `2026_2` (`outputs/summary_sii_2026_2.json`, $\kappa=0{,}01, t_0=1980$):** En Gran Santiago, $SUN_{1980}^{\mathrm{prop}} = \mathbf{14.573{,}3\text{ ha}}$ y $SUN_{1980}^{\mathrm{prim}} = \mathbf{18.367{,}6\text{ ha}}$, lo que implica $R_{1980}^{\mathrm{intra}} = \mathbf{3.794{,}3\text{ ha}}$ (`12,38 %` del flujo pos-1980). En la RM, $SUN_{1980}^{\mathrm{prop}} = \mathbf{17.791{,}6\text{ ha}}$, $SUN_{1980}^{\mathrm{prim}} = \mathbf{22.399{,}2\text{ ha}}$ y $R_{1980}^{\mathrm{intra}} = \mathbf{4.607{,}6\text{ ha}}$ (`8,05 %`).
- **Límite del ejemplo:** Si la edificación de 1970 fue totalmente demolida y reemplazada desde cero en 2010, el catastro 2026-2 solo registra $y_i^{\min}=2010$ y **ambos** estimadores marcan $0\text{ m}^2$ en 1980.

---

## EC-03 · Predios de 1 sola línea vs. multi-línea y efecto «todo o nada» de `\kappa`

- **Actualizado:** 2026-11-29 · **Notas origen:** `utsuelo_boveda/06_Literatura_HISDAC/03_Unidades_Copropiedad_y_Continuo_Urbano_Rural.md`, `00_Interfaz_Reunion_IP.md` (D3).

### 1. La pregunta en simple
¿En cuántos predios realmente importa elegir entre regla proporcional (`prop`) y primera edificación (`prim`), y cómo afecta $\kappa$ a los predios con una sola línea de construcción?

### 2. Ejemplo mínimo verificable *(ilustrativo: 3 predios tipo de $A = 1.000\text{ m}^2$ cada uno)*

| Tipo de predio | Líneas $(b,\; y)$ | $\text{FAR}_i$ | $SUN_{1980}^{\mathrm{prop}}$ | $SUN_{1980}^{\mathrm{prim}}$ | $R_{1980}^{\mathrm{intra}}$ | ¿Entra con $\kappa=0{,}01$ / $0{,}05$? |
|---|---|---:|---:|---:|---:|---|
| **Tipo A (1 sola línea)** | $(40\text{ m}^2,\; 1975)$ | 0,04 | 1.000 m² | 1.000 m² | **0 m²** | Sí ($1.000$) / **No ($0$)** |
| **Tipo B (varias líneas, mismo año)** | $(150,\; 1975) + (150,\; 1975)$ | 0,30 | 1.000 m² | 1.000 m² | **0 m²** | Sí / Sí |
| **Tipo C (varias líneas, distintos años)** | $(100,\; 1975) + (300,\; 2005)$ | 0,40 | 250 m² | 1.000 m² | **750 m²** | Sí / Sí |

### 3. Intuición territorial / económica
En los predios de **una sola línea** (y en los de varias líneas del mismo año), el 100 % del terreno se asigna al único año existente: allí no existe ninguna diferencia entre `prop` y `prim`, ni sesgo *look-back* intra-predial. Sin embargo, para esos predios el filtro $\kappa$ opera como un **interruptor binario (todo o nada)**: si su única construcción es pequeña respecto al lote, $\kappa$ expulsa el 100 % del predio.

### 4. Puente al dato real y límite
- **Dato real SII `2026_2` (`utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` D3 y `06_Avenida_4_frente_a_HISDAC_Analisis_Critico.md`):** En la RM, el **`56,0 %`** de las unidades activas (`34,1 %` del área) tiene 1 sola línea y el **`16,5 %`** (`28,2 %` del área) tiene varias líneas del mismo año $\Rightarrow$ en el **`72,5 %`** de los predios (`62,3 %` del área) $R^{\mathrm{intra}} = 0$ exactamente. Además, el **`86,7 %`** de los predios excluidos por $\kappa=0{,}01$ y el **`72,9 %`** en $\kappa=0{,}05$ son de 1 sola línea.
- **Límite del ejemplo:** Un predio con 1 sola línea en el catastro actual puede haber tenido líneas previas ya demolidas; "1 línea hoy" no garantiza ausencia de historia constructiva anterior.

---

## EC-04 · Copropiedades y `Rol Bien Común` (`9xxxx`, `BUPL` vs. `BUPR`)

- **Actualizado:** 2026-11-29 · **Notas origen:** `utsuelo_boveda/06_Literatura_HISDAC/03_Unidades_Copropiedad_y_Continuo_Urbano_Rural.md`, `00_Interfaz_Reunion_IP.md` (D2).

### 1. La pregunta en simple
En el SII los departamentos en edificio registran `superficie_terreno = 0` porque el suelo figura en un rol separado de «bien común» (`9xxxx`). ¿Cómo sumamos sus $\text{m}^2$ construidos sin perder el edificio ni contar el terreno 20 veces?

### 2. Ejemplo mínimo verificable *(ilustrativo: 1 edificio en copropiedad)*
Edificio de **20 departamentos** construidos en **2015** ($60\text{ m}^2$ cada uno $\Rightarrow B_{\text{total}} = 1.200\text{ m}^2$) sobre un terreno matriz (`Rol Bien Común` `9xxxx`) de $A_{\text{BC}} = 1.000\text{ m}^2$.

| Tratamiento | Terreno contabilizado | Construido $B$ | $\text{FAR}$ resultante | Resultado |
|---|---:|---:|---:|---|
| Sin vincular `9xxxx` (solo roles con $A>0$) | 0 m² (o sin líneas) | 0 m² | indefinido | Se pierde el edificio vertical. |
| Asignar $A_{\text{BC}}$ a cada depto (error de doble conteo) | $20 \times 1.000 = 20.000\text{ m}^2$ | 1.200 m² | 0,06 | **Inflación 20× del suelo.** |
| **Consolidación `D2-A` (`BUPL-predial`)** | **1.000 m²** | **1.200 m²** | **1,20** | **Contabilidad exacta del sitio físico.** |

### 3. Intuición territorial / económica
Un edificio en altura ocupa **un solo paño físico de ciudad** ($1.000\text{ m}^2$), no veinte terrenos. Consolidar todas las líneas de los departamentos sobre el rol matriz `9xxxx` (en línea con `BUPL` > `BUPR` de Uhl et al., 2021) mide correctamente tanto el suelo utilizado ($1.000\text{ m}^2$) como la intensidad real del sitio ($\text{FAR} = 1{,}20$) y evita la doble contabilidad.

### 4. Puente al dato real y límite
- **Dato real SII `2026_2` (`utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` D2):** En la RM la consolidación `D2-A` ya está implementada en `scripts/run_sii_2026_2_empirical.py` y marcada como acordada con el IP para evitar doble contabilidad; adicionalmente se identificaron **`10.259` roles mixtos** (`1.213,6 ha`) con terreno individual $>0$ y vínculo simultáneo a bien común (típicos de condominios horizontales).
- **Límite del ejemplo:** Si un condominio se construye en dos etapas (Torre 1 en 2010 y Torre 2 en 2020 sobre el mismo `Rol Bien Común`), al consolidar al paño matriz reaparece la regla proporcional intra-predial entre torres.

---

## EC-05 · Ventana móvil `FAC_t^{40}` vs. Stock acumulado `SUN_t^{\mathrm{obs}}` (utilización ≠ depreciación)

- **Actualizado:** 2026-11-29 · **Notas origen:** `utsuelo_boveda/04_Formalizacion/F01_Formalizacion_SUN-FUN.md`, `00_Interfaz_Reunion_IP.md` (D6).

### 1. La pregunta en simple
¿Por qué la serie de ventana móvil de 40 años (`FAC_t^{40}`, Figuras 5–6 del borrador) es cada vez más pequeña que el stock acumulado (`SUN_t^{\mathrm{obs}}`, Tabla 3), y por qué eso **no** significa que el suelo se deprecie?

### 2. Ejemplo mínimo verificable *(ilustrativo: 1 edificio vivo durante 50 años)*
Un predio de $A = 1.000\text{ m}^2$ recibe un edificio de $800\text{ m}^2$ en **1975**, que permanece en pie y plenamente utilizado hasta **2025**.

| Año de evaluación $t$ | Edad del edificio | Stock acumulado $SUN_t^{\mathrm{obs}}$ | Ventana móvil $FAC_t^{40}$ ($t-39$ a $t$) | Cobertura $\theta_t^{40} = FAC_t^{40}/SUN_t^{\mathrm{obs}}$ |
|---|---:|---:|---:|---:|
| **2010** | 35 años | **1.000 m²** | **1.000 m²** (ventana 1971–2010) | 100 % |
| **2025** | 50 años | **1.000 m²** | **0 m²** (ventana 1986–2025) | **0 %** |

### 3. Intuición territorial / económica
En 2025 el edificio **no fue demolido ni el suelo quedó vacío** ($LU \to LV$ no ocurrió); tampoco "se depreció el suelo". Simplemente la construcción cumplió más de 40 años y salió por el borde izquierdo de la ventana móvil. Por eso `FAC_t^{40}` mide **actividad constructiva/utilización reciente de los últimos 40 años**, mientras `SUN_t^{\mathrm{obs}}` mide el **stock acumulado de suelo actualmente ocupado** por estructuras sobrevivientes.

### 4. Puente al dato real y límite
- **Dato real SII `2026_2` (`outputs/summary_sii_2026_2.json`, $\kappa=0{,}01$):** En la RM en 2023, $SUN_{2023}^{\mathrm{obs}} = \mathbf{72.413{,}4\text{ ha}}$ frente a $FAC_{2023}^{40} = \mathbf{52.599{,}1\text{ ha}}$ (`19.814,3 ha` corresponden a stock anterior a 1984 aún en pie). En Gran Santiago, la cobertura $\theta_t^{40}$ cae desde **`85,7 %`** en 1980 (`12.485,4 / 14.573,3`) a **`63,3 %`** en 2023 (`28.121,4 / 44.400,1`) y **`61,5 %`** en 2025.
- **Límite del ejemplo:** El stock observado `SUN_t^{\mathrm{obs}}` tampoco observa las edificaciones de 1975 que sí fueron demolidas y convertidas hoy en sitio eriazo `W` (para eso se requiere contrastar catastros históricos de distintas fechas).

---

## EC-06 · Continuo urbano–extensión–rural (`U/E/R`) dentro del universo **no agrícola**

- **Actualizado:** 2026-11-29 · **Notas origen:** `utsuelo_boveda/06_Literatura_HISDAC/03_Unidades_Copropiedad_y_Continuo_Urbano_Rural.md`, `outputs/summary_sii_2026_2.json`.

### 1. La pregunta en simple
Si nuestro universo de estudio es el **suelo no agrícola**, ¿por qué incluimos predios ubicados en área rural (`R`) y por qué no debemos confundir «rural» con «agrícola»?

### 2. Ejemplo mínimo verificable *(ilustrativo: 3 predios ubicados físicamente en zona `R`)*

| Predio | Registro SII | Uso real | Terreno $A_i$ | Construido $B_i$ | $\text{FAR}_i$ | ¿Pertenece a nuestro universo no agrícola? |
|---|---|---|---:|---:|---:|---|
| **R1** | `BRORGA2441A` (Agrícola) | Fundo de frutales | 200.000 m² (20 ha) | — | — | **No** (suelo agrícola). |
| **R2** | `BRORGA2441N` (No agrícola, `R`) | Parcela habitacional (`H`) | 5.000 m² | 200 m² | 0,04 | **Sí** (entra en $\kappa=0{,}01$; pasa a $LS$ en $\kappa=0{,}05$). |
| **R3** | `BRORGA2441N` (No agrícola, `R`) | Centro logístico (`L`/`I`) | 10.000 m² | 4.000 m² | 0,40 | **Sí** (entra en los tres umbrales $\kappa$). |

### 3. Intuición territorial / económica
En Chile, buena parte de la expansión residencial de baja densidad (parcelaciones), la infraestructura logística y los parques industriales ocurre en suelos **rurales normativamente (`R`) pero no agrícolas tributaria y funcionalmente**. Excluir lo rural borraría el borde de expansión metropolitana; la frontera relevante es **no agrícola vs. agrícola**, analizando el continuo `U → E → R` (y en el futuro, densificación continua en mapas).

### 4. Puente al dato real y límite
- **Dato real SII `2026_2` (`outputs/summary_sii_2026_2.json`):** En la RM, el suelo agrícola total suma **`1.426.914,1 ha`**, mientras el suelo no agrícola con líneas suma **`85.023,2 ha`**: de ellas, **`57.025,1 ha`** (`67,1 %`) están en `U/E` y **`27.998,1 ha`** (`32,9 %`) están en área rural no agrícola (`R`).
- **Límite del ejemplo:** Una parcela rural puede permanecer tributando como agrícola (`BRORGA2441A`) durante años aunque de facto funcione como residencia; el catastro SII solo refleja el cambio cuando se reclasifica al rol no agrícola.

---

## EC-07 · Intuición de dos divergencias empíricas clave en RM y Gran Santiago

- **Actualizado:** 2026-11-29 · **Notas origen:** `outputs/tables/sensibilidad_inicializacion_SUN_t0.csv`, `outputs/tables/tabla2_fun_decadas_gs_rm.csv`.

### 1. La pregunta en simple
¿Qué significan concretamente dos números llamativos de la corrida `2026_2`: (a) que el crecimiento logarítmico 1980–2023 en Gran Santiago cambie de `1,11` (`SUN_prop`) a `0,89` (`SUN_prim`), y (b) que la razón GS/RM de `FUN` caiga a `0,31` en 2020–2025?

### 2. Ejemplo mínimo verificable *(ilustrativo)*

**Parte 7a — Por qué `SUN_prop` crece más rápido que `SUN_prim` (2 predios de $1.000\text{ m}^2$ cada uno):**
- Predio 1: $200\text{ m}^2$ en 1970 + ampliación de $800\text{ m}^2$ en 2010.
- Predio 2: $1.000\text{ m}^2$ nuevos construidos en 2000.

| Estimador | Stock en 1980 | Stock en 2023 | Razón $2023/1980$ | Crecimiento logarítmico $\ln(S_{2023}/S_{1980})$ |
|---|---:|---:|---:|---:|
| $SUN^{\mathrm{prop}}$ | 200 m² | 2.000 m² | 10,0× | **2,303** |
| $SUN^{\mathrm{prim}}$ | 1.000 m² | 2.000 m² | 2,0× | **0,693** |

**Parte 7b — Qué significa una caída de la razón GS/RM de `0,69` a `0,30` (flujos anuales ilustrativos):**

| Década | Flujo GS ($\text{ha/año}$) | Flujo RM Resto ($\text{ha/año}$) | Flujo RM Total ($\text{ha/año}$) | Razón GS / RM |
|---|---:|---:|---:|---:|
| Años 1990 | 900 | 400 | 1.300 | **0,69** |
| 2020–2025 | 450 | 1.050 | 1.500 | **0,30** |

### 3. Intuición territorial / económica
- **En 7a:** Ambos estimadores terminan en prácticamente el mismo stock consolidado en 2023, pero `SUN_prop` arranca desde un **piso más bajo en 1980** porque las ampliaciones pos-1980 reducen la cuota histórica asignada a 1980. Así, una parte del "crecimiento de suelo" en `SUN_prop` refleja en realidad **densificación sobre predios que ya estaban ocupados en 1980**.
- **En 7b:** La caída de la razón GS/RM **no** significa que el desarrollo inmobiliario de la RM se haya frenado: el flujo total de la RM se mantiene alto, pero más de dos tercios del **nuevo suelo** (margen extensivo) se desplaza hoy hacia comunas periurbanas fuera del GS, mientras el GS consolidado absorbe crecimiento sobre todo vía **densificación vertical** (más $\text{m}^2$ construidos por cada hectárea ya utilizada).

### 4. Puente al dato real y límite
- **Datos reales SII `2026_2` ($\kappa = 0{,}01$):**
  - En `outputs/tables/sensibilidad_inicializacion_SUN_t0.csv` y `outputs/tables/series_anuales_1940_2025.csv`, el crecimiento logarítmico 1980–2023 en GS pasa de **`1,114`** (`SUN_obs`: `14.573,3 → 44.400,1 ha`) a **`0,888`** (`SUN_FBUY`: `18.367,6 → 44.619,7 ha`), mientras la RM completa supera `1,17` en ambos (`1,404` vs. `1,179`).
  - En `outputs/tables/tabla2_fun_decadas_gs_rm.csv`, la media anual del flujo GS cae de **`866,24 ha/año`** en 1990–99 (razón GS/RM = **`0,69`**) a **`429,02 ha/año`** en 2020–25 (razón = **`0,31`**), mientras la RM total sube de **`1.259,88`** a **`1.490,77 ha/año`**.
- **Límite del ejemplo:** La caída del `FUN` en el GS también incorpora el efecto mecánico de menor suelo vacante remanente (`9.414,5 ha` de sitios eriazos `W` en GS vs. `21.763,2 ha` en RM Resto) y posibles rezagos de inscripción catastral en los últimos 1–2 años.

---

## EC-08 · De la obra por etapas al flujo `FUN_t`, ventana `FAC_t^{40}` e identidad puente con demoliciones (`\varphi_t, \Phi_t`)

- **Actualizado:** 2026-11-30 · **Notas origen:** `utsuelo_boveda/04_Formalizacion/F01_Formalizacion_SUN-FUN.md`, `F02_Formalizacion_SUN-FUN.md`, `F03_Inicializacion_y_Stock_Inicial.md` (`D6-D`).

### 1. La pregunta en simple
¿Cómo se reparte en el tiempo un lote construido en varias etapas, y cuál es la diferencia exacta entre el flujo efectivo observado ($FUN_t$), la ventana móvil ($FAC_t^{40}$) y el flujo verdadero **neto de demoliciones** ($\varphi_t$)?

### 2. Ejemplo mínimo verificable *(ilustrativo)*

**Parte 8a — Asignación predial por etapas (ejemplo p. 6: 1 predio de $A_i = 5.000\text{ m}^2$):**

| Año $t$ | Obra nueva $b_{i\ell}$ | Acumulado $B_i(t)$ | Cuota $b_{i\ell}/B_i$ | Flujo predial $f_{i,t}$ | Stock $s_{i,t}$ | $\text{FAR}(t)$ |
|---|---:|---:|---:|---:|---:|---:|
| $T=1990$ | $500\text{ m}^2$ | $500\text{ m}^2$ | $10\%$ | **$500\text{ m}^2$** | $500\text{ m}^2$ | 0,10 |
| $T+1=2000$ | $1.500\text{ m}^2$ | $2.000\text{ m}^2$ | $30\%$ | **$1.500\text{ m}^2$** | $2.000\text{ m}^2$ | 0,40 |
| $T+2=2015$ | $3.000\text{ m}^2$ | $5.000\text{ m}^2$ | $60\%$ | **$3.000\text{ m}^2$** | **$5.000\text{ m}^2 = A_i$** | 1,00 |

**Parte 8b — Efectivo (`SUN_obs`, `FAC^{40}`) vs. Neto de demoliciones (`\Phi_t`, `\varphi_t`), con 2 predios de $1.000\text{ m}^2$:**
- **P1:** edificio de $800\text{ m}^2$ construido en **1975**, vigente en **2025**.
- **P2:** galpón de $300\text{ m}^2$ construido en **1975**, demolido sin reemplazo en **2018** ($D_{2018}=1.000\text{ m}^2$, hoy sitio eriazo `W`).

| Año $t$ | $SUN_t^{\mathrm{obs}}$ (P1+P2) | $FAC_t^{40}$ (P1+P2) | Stock neto verdadero $\Phi_t$ | Demoliciones en ventana $\sum_{k=0}^{39}D_{t-k}$ | Identidad puente $\Phi_t-\Phi_{t-40}+\sum D$ |
|---|---:|---:|---:|---:|---:|
| **2010** | $1.000\text{ m}^2$ | $1.000\text{ m}^2$ | **$2.000\text{ m}^2$** | $0\text{ m}^2$ | — |
| **2025** | $1.000\text{ m}^2$ | **$0\text{ m}^2$** | **$1.000\text{ m}^2$** | **$1.000\text{ m}^2$** | $1.000 - 2.000 + 1.000 = \mathbf{0} = FAC_{2025}^{40}$ |

### 3. Intuición territorial / económica
- En **8a**, cada ampliación activa exactamente su peso constructivo sobre el lote, garantizando que $\sum_t f_{i,t} = A_i$ sin duplicar terreno.
- En **8b**, $FAC_{2025}^{40}=0$ ocurre por dos motivos distintos: en P1 el edificio envejeció 50 años sin desocuparse; en P2 hubo una demolición real ($LU\to LV$) invisible al catastro `2026-2` que reduce el stock neto verdadero $\Phi_t$ pero no queda registrada en $SUN_t^{\mathrm{obs}}$.

### 4. Puente al dato real y límite
- **Datos reales SII `2026_2` (`outputs/summary_sii_2026_2.json` y `outputs/tables/series_anuales_1940_2025.csv`):** La RM procesa **`4.925.268`** líneas con año válido (separando `50.273` líneas con año `0`). En 2023 ($\kappa=0{,}01$), $SUN_{2023}^{\mathrm{obs}} = \mathbf{72.413{,}4\text{ ha}}$ frente a $FAC_{2023}^{40} = \mathbf{52.599{,}1\text{ ha}}$ (`19.814,3 ha` previas a 1984 aún activas).
- **Límite del ejemplo:** $D_t$ y $\Phi_t$ requieren cruzar múltiples bases históricas del SII (eje proyectado en **Futuras investigaciones**).

---

## EC-09 · Sesgo *look-back* micro-predial (`\beta_{i,t}, \rho_t`) y cota exponencial de reedificación (`\hat{\Phi}_t(\lambda)`)

- **Actualizado:** 2026-11-30 · **Notas origen:** `utsuelo_boveda/04_Formalizacion/F02_Formalizacion_SUN-FUN.md`, `F03_Inicializacion_y_Stock_Inicial.md` (§1).

### 1. La pregunta en simple
¿Cuánto distorsionan la reconstrucción hacia atrás (a) las ampliaciones posteriores sobre un mismo predio ($\beta_{i,t}$) y (b) la demolición con reedificación completa ($R_\tau$)?

### 2. Ejemplo mínimo verificable *(ilustrativo)*

**Parte 9a — Sesgo *look-back* por ampliación (1 lote $A_i = 1.000\text{ m}^2$):**
- Obra inicial en **1970**: $b_{i1} = 200\text{ m}^2 \Rightarrow$ si observáramos en 1970 (*ex-ante*), $f_{i,1970}^{\text{ex-ante}} = 1.000 \times (200/200) = \mathbf{1.000\text{ m}^2}$.
- Ampliación en **2010**: $+800\text{ m}^2 \Rightarrow B_i = 1.000\text{ m}^2$. Desde 2026 (*ex-post*), $f_{i,1970} = 1.000 \times (200/1.000) = \mathbf{200\text{ m}^2}$.
- **Sesgo exacto:** $\beta_{i,1970} = f_{i,1970}^{\text{ex-ante}} - f_{i,1970} = 1.000 \times 200 \times \left(\frac{1}{200}-\frac{1}{1.000}\right) = \mathbf{800\text{ m}^2} \ge 0$.

**Parte 9b — Cota exponencial de reedificación ($\lambda = 0{,}7\%/\text{año}$ entre $t_0=1980$ y $T_{\mathrm{cat}}=2026$):**
- Factor de supervivencia tras $46$ años: $(1 - 0{,}007)^{46} \approx 0{,}7239 \Rightarrow (1 - 0{,}007)^{-46} \approx \mathbf{1{,}38145}$ (`+38,1 %`).
- Cada $1.000\text{ m}^2$ observados en 1980 escalan a $\hat{\Phi}_{1980}(0{,}7\%) = \mathbf{1.381\text{ m}^2}$ (acotado por $LU_{T_{\mathrm{cat}},\kappa}$).

### 3. Intuición territorial / económica
- $\beta_{i,t} \ge 0$ captura cómo la densificación futura en un predio multi-año "comprime" la porción de lote atribuida al año antiguo.
- $\hat{\Phi}_t(\lambda)$ corrige hacia arriba el piso histórico asumiendo que cada año una fracción $\lambda$ de predios se demuele y reedifica sobrescribiendo su año original.

### 4. Puente al dato real y límite
- **Datos reales SII `2026_2` ($\kappa=0{,}01$, `outputs/tables/series_anuales_1940_2025.csv` y `sensibilidad_inicializacion_SUN_t0.csv`):** En 1980, la razón agregada $\rho_{1980} = \beta_{1980}/FUN_{1980}^{\text{ex-ante}}$ alcanza **`28,35 %`** en GS y **`28,00 %`** en RM (cayendo a `3,08 %` y `3,90 %` en 2023 y `0 %` en 2025). Por su parte, $\hat{\Phi}_{1980}(0{,}7\%)$ eleva el stock de 1980 en `+38,1 %`: de **`14.573,3`** a **`20.132,3 ha`** en GS y de **`17.791,6`** a **`24.578,1 ha`** en RM.
- **Límite del ejemplo:** $\hat{\Phi}_t(\lambda)$ supone una tasa $\lambda$ constante en el tiempo; identificar ondas históricas reales de renovación exige el panel longitudinal multi-catastro SII.
