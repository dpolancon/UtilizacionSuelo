# Plan Maestro · Suite Pedagógica Beamer (`V1`, `V2`, `V3` · 60 min)

> **Propósito:** Diseñar y comparar tres versiones de una presentación de **60 minutos totales** (`~46,5 min` exposición + `~13,5 min` preguntas) que combina **máximo rigor formal** (`F01`–`F03`) con **alta pedagogía en tres tiempos** (`Diccionario de variables → Ecuaciones íntegras con spotlight → Cable a Tierra`) para audiencias de ciencias sociales, estudios urbanos y geografía.
> **Preservación:** El mazo corto de congreso en `../slides_sochigeo_2026/` (`20 min`) permanece intacto.

---

## 1. Parámetros de la Suite (`Phase 0`)

- **Postura y género:** Presentación de autores en formato taller / cátedra metodológica interdisciplinaria (`Author presentation`, 60 min totales).
- **Reloj auditado (`check_script.py --slot-minutes 60`, `135 wpm`):**
  - Ventana legal de habla preparada: `45,0–48,0 min` (`75–80 %` de 60 min).
  - Reserva de preguntas y discusión: `12,0–15,0 min` (`20–25 %`).
- **Comparativa estructural de las tres versiones:**
  1. **`V1` — Equilibrada (`v1_equilibrada.tex` + `script_v1.tex`):** `23` láminas centrales + `8` apéndices (`A1`–`A8`). Cinco dípticos formales en el cuerpo principal; $\hat{\Phi}_t(\lambda)$, $\beta_{i,t}/\rho_t$, `D1-C` y Tabla 1 + `IPU` en apéndice 1-a-1.
  2. **`V2` — Exhaustiva (`v2_exhaustiva.tex` + `script_v2.tex`):** `27` láminas centrales + `6` apéndices (`A1`–`A6`). Promueve al tronco principal dos dípticos formales completos adicionales para la cota de reedificación $\hat{\Phi}_t(\lambda)$ y el sesgo *look-back* $\beta_{i,t}, \rho_t$.
  3. **`V3` — Pausada / Predial (`v3_pausada.tex` + `script_v3.tex`):** `20` láminas centrales + `9` apéndices (`A1`–`A9`, ~2,3 min/lámina). Formula el tronco principal en nivel predial y agregado manteniendo íntegro el diccionario inicial, y delega la notación con indicadoras por línea individual ($f_{i\ell,t}, s_{i\ell,t}, \delta_{i\ell,t}$) al apéndice `A6`.

---

## 2. Ledgers de Integridad, Énfasis y Color (`Phase 1`)

### 2.1 Emphasis Ledger
1. **Mensaje principal (*Primary takeaway*):** El flujo anual efectivo de suelo no agrícola en la Región Metropolitana sigue cerca de `1.500 ha/año` (`1.490,8 ha/año` en `2020–25`), pero la participación del Gran Santiago cayó de `0,88` (`1960–69`) a `0,31` (`2020–25`), mientras el GS alcanza `72,73 %` de utilización sobre su potencial neto $LN$.
2. **Soporte 1 (Contabilidad predial `D1`–`D4`, `D6-D`):** Jerarquía de dos niveles sobre suelo comercializable **efectivo (ex-BNUP)** con consolidación `9xxxx` (`BUPL-predial`), filtro $\kappa=0{,}01$ y potencial fijo $LN$ (`122.963,2 ha`) que visibiliza `9.985,4 ha` ($\kappa=0{,}01$) a `27.764,2 ha` ($\kappa=0{,}05$) de suelo subutilizado $LS(\kappa)$.
3. **Soporte 2 (Temporalidad y activación intra-predial `D5-A`, `D6-D`):** Separación formal entre stock acumulado observado ($SUN_t^{\mathrm{obs}}$), ventana móvil de 40 años ($FAC_t^{40}$, cobertura en GS cae de `85,7 %` a `61,5 %`), objetos **netos de demoliciones** ($\varphi_t, \Phi_t$) y cota micro-predial $SUN_t^{\mathrm{prim}}$ ($R_{1980}^{\mathrm{intra}} = 3.794{,}3\text{ ha}$, `12,38 %` del flujo pos-1980 en GS).
4. **Frontera y Futuras Investigaciones (`APR-009`):** Sin encuadrar los resultados actuales como «margen extensivo vs. intensivo». Quedan explícitamente en **Futuras investigaciones**: (i) formalización separada de margen extensivo e intensivo (`D5-C`), (ii) panel longitudinal con **todas las bases históricas disponibles del Catastro SII** para demoliciones y reedificaciones, y (iii) grilla $1\times 1\text{ km}$ con índice `IPU` y auditoría de Tabla 1 (`[DEPENDENCIA EXTERNA]`).

### 2.2 Color Ledger (Okabe–Ito semántico)
- `cEff` / `cGS` (`#0072B2`, azul): suelo comercializable efectivo ocupado ($A_i, a_{i\ell}, FUN_t, SUN_t^{\mathrm{obs}}$) y Gran Santiago (`GS`).
- `cSub` / `cRM` (`#D55E00`, bermellón): umbral $\kappa$, subcuenta subutilizada $LS_t(\kappa)$ y Región Metropolitana (`RM`).
- `cPrim` (`#009E73`, verde-azulado): primera edificación ($y_i^{\min}, SUN_t^{\mathrm{prim}}$), activación intra-predial $R_{t_0}^{\mathrm{intra}}$ y `RM Resto`.
- `cNet` / `cWindow` (`#E69F00`, ámbar): ventana móvil ($FAC_t^{40}$) y objetos netos de demoliciones ($\delta_{i\ell,t}, D_t, \varphi_t, \Phi_t, \hat{\Phi}_t(\lambda)$).
- `cHighlight` (magenta): foco transitorio exclusivo en `overlayarea` (`\only<2|handout:0>`, `\only<3|handout:1>`).

### 2.3 Claim–Evidence Ledger (`ARS_CLAIM_AUDIT=1`)
| Afirmación | Fuente verificada | Estado |
|---|---|---|
| `3.727.627` roles RM (`4.925.268` líneas válidas); `LN = 122.963,2 ha` (`62.182,4` GS; `60.780,8` RM Resto); `NBY = 6.763,6 ha` RM | `outputs/summary_sii_2026_2.json` | `supported` |
| `32,9 %` de `LU` con líneas en RM (`27.998,1 / 85.023,2 ha`) está en área rural no agrícola (`R`) | `outputs/summary_sii_2026_2.json` | `supported` |
| `72,5 %` de predios RM (`56,0 %` 1 línea + `16,5 %` mismo año) tiene $R^{\mathrm{intra}}=0$; `86,7 %` de excluidos $\kappa=0{,}01$ son uni-línea | `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md`, `F03` | `supported` |
| $LS(0{,}01)=9.985,4\text{ ha}$ (`64,62 %` en `R`), $LS(0{,}05)=27.764,2\text{ ha}$ (`67,53 %` en `R`); sensibilidad $+13{,}58\text{ pp}$ (`46,57 % -> 60,15 %`); `15.706` predios graduados | `outputs/tables/d4_subcuenta_LS_y_sensibilidad_LN.csv` | `supported` |
| `FUN` RM `1.490,8 ha/año` (`2020–25`), GS `429,0 ha/año`; razón `GS/RM` cae de `0,88` (`1960–69`) y `0,69` (`1990–99`) a `0,31` (`2020–25`) | `outputs/tables/tabla2_fun_decadas_gs_rm.csv` | `supported` |
| Bodega y almacenaje sube de `3,91 %` (1980) a `8,04 %` (2025) en RM; Habitacional baja de `73,10 %` a `71,12 %` | `outputs/tables/tabla3_sun_destinos_1980_2023_2025.csv` | `supported` |
| En GS ($\kappa=0{,}01$), $FAC_{2023}^{40}=28.121,4\text{ ha}$ vs. $SUN_{2023}^{\mathrm{obs}}=44.400,1\text{ ha}$; $\theta_t^{40}$ cae de `85,7 %` (1980) a `61,5 %` (2025) | `outputs/tables/series_anuales_1940_2025.csv` | `supported` |
| En GS ($t_0=1980, \kappa=0{,}01$), `ln_crec` cae de `1,114` (`prop`) a `0,888` (`prim`), $R_{1980}^{\mathrm{intra}}=3.794{,}3\text{ ha}$ (`12,38 %`), $\hat{\Phi}_{1980}(0{,}7\%)=20.132{,}3\text{ ha}$ (`+38,1 %`) | `outputs/tables/sensibilidad_inicializacion_SUN_t0.csv` | `supported` |
| Discrepancia Tabla 1 p. 6: `40.384` faltantes reales vs. `3.421` impresos (`36.963` omitidos) | `outputs/tables/d7_auditoria_tabla1_y_roles_rm.csv` | `supported` (Apéndice) |
| Mapas $1\times 1\text{ km}$ y panel longitudinal multi-catastro SII | No disponibles en `data/` | `excluded` (en `Futuras investigaciones`) |

---

## 3. Inventario de Exhibiciones (Source-First)

Todas las figuras se reutilizan directamente desde `../outputs/figures/` sin recrear gráficos artificiales:
- `fig09_d4_subcuenta_LS_y_tasas_u.png` (Bloque 2: $LS_t(\kappa)$ y sesgo de denominador).
- `fig04_fun_gs_vs_rm.png` (Bloque 3: flujo regional GS vs. RM).
- `fig05_sun_gs_vs_rm_w40_vs_obs.png` (Bloque 4: ventana móvil 40 años vs. stock acumulado).
- `fig06_ln_growth_sensitivity.png` (Bloque 5: crecimiento logarítmico bajo 4 inicializaciones).
- `fig01_fun_rm_far_filters.png`, `fig07_fun_gs_total_vs_hab.png`, `fig08_fun_gs_no_hab_destinos.png`, `fig_diag_sesgos_y_potencial.png` (Apéndice interactivo; `fig_diag_sesgos_y_potencial.png` sube al cuerpo principal en `V2`).
