---
title: "Formalización SUN-FUN — Nota 2: asignación predial, jerarquía y reconciliación p.5–p.6 (v3)"
tags: [formalizacion, SUN, FUN, asignacion-predial, jerarquia]
status: acordado-IP-S02
actualizado: 2026-11-29
---

# Formalización SUN-FUN — Nota 2 (v3)

## Asignación estática (catastro de corte $T_{\mathrm{cat}}\in\{2024,\; 2026\}$)

Para $i\in\mathcal{P}$ (consolidando copropiedades de `área = 0` sobre su rol matriz `9xxxx` según `D2-A`), $A_i$ terreno efectivo ex-BNUP, $L_i$ líneas, $b_{i\ell}$ superficie construida, $B_i=\sum_{\ell\in L_i}b_{i\ell}$:

$$
a_{i\ell}=A_i\,\frac{b_{i\ell}}{B_i},\qquad \sum_{\ell\in L_i}a_{i\ell}=A_i
$$

## Asignación dinámica

$$
B_i(t)=\sum_{\ell\in L_i:\,y_{i\ell}\le t}b_{i\ell}
$$

$$
f_{i,t}=A_i\,\frac{B_i(t)-B_i(t-1)}{B_i}=\sum_{\ell:\,y_{i\ell}=t}a_{i\ell}
$$

Propiedades:

$$
\sum_t f_{i,t}=A_i,\qquad f_{i,t}=0\ \text{si } t<\min_\ell y_{i\ell}\ \text{o}\ t>2024
$$

$$
FUN_t=\sum_{i\in\mathcal{P}_\kappa}f_{i,t}
$$

## Reconciliación p. 5 vs. p. 6

Dos afirmaciones del paper parecen incompatibles:

- **p. 5**: “se considera como ‘utilizado’ todo terreno que esté asociado a algún predio con estructuras útiles”.
- **p. 6, ejemplo numérico**: el terreno de 5.000 m² se asigna como 500, 1.500 y 3.000 m² en $T$, $T+1$, $T+2$.

La primera sugiere que el terreno entero se utiliza desde la primera línea; la segunda, que se utiliza proporcionalmente al avance de la construcción.

Bajo la jerarquía de dos niveles, ambas se sostienen simultáneamente porque operan en niveles distintos:

- **Elegibilidad (nivel predio, p. 5)**: el predio completo entra al universo $\mathcal{P}_\kappa$ desde que tiene al menos una línea útil. Todo su terreno $A_i$ es elegible.
- **Asignación temporal (nivel línea, p. 6)**: la cuota que *entra al flujo* en cada $t$ se distribuye proporcionalmente al avance de la construcción.

Dicho de otro modo: **p. 5 define el universo; p. 6 define el timing dentro del universo**. No hay contradicción una vez que se distingue elegibilidad de asignación temporal.

## Filtro FAR (dos niveles, `D1-A` + `D1-B`)

**Nivel 1 — filtro predial global (`D1-A`):**

$$
\mathcal{P}_\kappa=\{i\in\mathcal{P}: B_i/A_i\ge\kappa\}
$$

**Nivel 2 — asignación proporcional e identidad por línea (`D1-B`):** $a_{i\ell}=A_i b_{i\ell}/B_i$.

El paper enuncia el filtro sobre líneas (p. 6), pero bajo la regla proporcional el FAR es constante dentro del predio:

$$
\frac{b_{i\ell}}{a_{i\ell}}=\frac{B_i}{A_i}
$$

Se adopta la jerarquía de dos niveles (`A-001`): el filtro formal se define sobre el predio en el catastro de corte ($\mathcal{P}_\kappa$, coherente con la unidad de análisis declarada en p. 4 y los ejemplos de p. 6) y se exhibe inmediatamente su equivalencia algebraica condicional con la regla por línea. La prueba dinámica donde el predio ingresa en el año $t^*$ en que $\sum_{\tau\le t}b_{i\ell}/A_i \ge \kappa$ (`D1-C`) queda estacionada como robustez futura (ya computada exploratoriamente en `FUN_dynFAR` de `outputs/tables/series_anuales_1940_2025.csv`).

## Sesgo look-back

$$
\beta_{i,t}=f_{i,t}^{\text{ex-ante}}-f_{i,t}
=A_i\,\Delta B_i(t)\left(\frac{1}{B_i(t)}-\frac{1}{B_i}\right)
$$

$\beta_{i,t}\ge 0$; igualdad solo si $B_i(t)=B_i$; $\beta_{i,2024}=0$.

$$
\beta_t=\sum_{i\in\mathcal{P}_\kappa}\beta_{i,t},\qquad
\rho_t=\frac{\beta_t}{FUN_t^{\text{ex-ante}}}
$$

## Discrepancia documental y auditoría forense de Tabla 1 (`D7-D`)

En la Tabla 1 del documento base (p. 6):
- Suma impresa de localizados: $2.470.844\text{ (ArcGIS)} + 654.387\text{ (My Maps)} + 47.431\text{ (Ajuste manual)} = 3.172.662$ (`98,74 %` de `3.213.046`).
- El complemento no localizado exacto es $3.213.046 - 3.172.662 = \mathbf{40.384}$ registros (`1,26 %`), pero la fila `Faltantes` imprime `3.421` (`0,11 %`) manteniendo la etiqueta `1,26%`. La suma impresa resulta $3.176.083$, dejando una omisión neta de **$36.963$ registros** (`1,15 %`).
- Adicionalmente, el total de Tabla 1 (`3.213.046`) difiere en **`310.886` registros** respecto de los `3.523.932` predios no agrícolas reportados en el texto de p. 6.
- **Consecuencia analítica (verificada en `outputs/tables/d7_auditoria_tabla1_y_roles_rm.csv`):** el error de Tabla 1 afecta únicamente al inventario de geocodificación (`[DEPENDENCIA EXTERNA]` para los mapas $1\times 1\text{ km}$ de Figuras 9–11), sin alterar las series agregadas no espaciales (`FUN`, `SUN`, `FAC^{40}`), aunque exige auditar la posible subcobertura periférica o rural en futuros mapas.

## Decisiones cerradas en S02 (antes pendientes)

- [x] **Cuantificación de exclusiones por $\kappa$ (`D3-B`, `D4-A`):** En SII `2026_2` (`outputs/summary_sii_2026_2.json`), $\kappa=0{,}01$ excluye `4.275` unidades (`9.985,4 ha`) en RM (`684` / `3.015,2 ha` en GS) y $\kappa=0{,}05$ excluye `42.444` unidades (`27.764,2 ha`) en RM (`9.497` / `7.076,6 ha` en GS).
- [x] **Benchmark *ex-ante* y $\beta_t, \rho_t$:** Se conservan como diagnóstico formal del sesgo *look-back* en esta nota y en `outputs/tables/series_anuales_1940_2025.csv` (respaldando el desarrollo de [[F03_Inicializacion_y_Stock_Inicial]]).
- [x] **Tratamiento de Tabla 1 (`D7-D`):** Reportar la auditoría contable explícita (`40.384` faltantes reales vs. `3.421` impresos; `36.963` omitidos) y sus consecuencias espaciales cuando se incorpore la tabla geocodificada.

Relacionadas: [[F01_Formalizacion_SUN-FUN]] · [[F03_Inicializacion_y_Stock_Inicial]] · [[Predio_vs_Lineas]].