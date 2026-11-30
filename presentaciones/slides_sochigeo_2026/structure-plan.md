# Plan Estructural de Ponencia Beamer · Congreso SOCHIGEO (Diciembre 2026)

> **Estado:** Aprobado con ajustes del usuario (S02): eliminado el enfoque margen extensivo/intensivo de resultados actuales e incorporados los dos ejes de futuras investigaciones (`D5-C` + panel longitudinal multi-catastro SII de demoliciones).
> **Skill rectora:** `econ-slides` + `cable-a-tierra-utsuelo` (Modo C) + `latex-compilation` (`ARS_CLAIM_AUDIT=1`).

---

## 1. Parámetros de la Ponencia (`Phase 0 — Intake`)

- **Postura y género:** Ponencia de autores (*Author presentation*), congreso académico nacional.
- **Evento y fecha:** Congreso **SOCHIGEO** (*Sociedad Chilena de Geografía*), diciembre de 2026.
- **Presupuesto de tiempo:** **20 min totales** = **15,4 min de exposición planificada** (77 % del reloj: apertura + 11 láminas de contenido) + **~4,6 min de preguntas** (23 % reservado).
- **Audiencia:** Geógrafos urbanos, economistas regionales y especialistas en estudios territoriales.
- **Autores en portada:** Ivo Gasic, Clemente Larraín y Nestor Garza *(sin afiliaciones inventadas ni subtítulos restrictivos, siguiendo `econ-slides` Regla 2)*.
- **Tema Beamer:** `econ-slides-house` (`11pt`, `aspectratio=169`), idioma español (`babel`), figuras en `../outputs/figures/` y tablas nativas sintéticas.

---

## 2. Ledgers de Integridad, Énfasis y Color (`Phase 1`)

### 2.1 Emphasis Ledger
1. **Mensaje principal (*Primary takeaway*):** El flujo anual de suelo no agrícola efectivo ($FUN_t$) en la Región Metropolitana sigue cercano a `1.500 ha/año` (`1.490,8 ha/año` en `2020–25`), pero su localización se desplazó masivamente fuera del Gran Santiago (la razón `GS/RM` cayó de `0,88` en `1960–69` a `0,31` en `2020–25` bajo $\kappa=0{,}01$), mientras el GS alcanza `72,73 %` de utilización sobre su potencial neto $LN$.
2. **Soporte 1 (Contabilidad predial `D1`–`D4` y `D6-D`):** Jerarquía de dos niveles sobre suelo comercializable **efectivo (ex-BNUP)** con consolidación `BUPL-predial` (`9xxxx`), filtro central $\kappa=0{,}01$ y denominador $LN$ fijo (`122.963,2 ha` en RM) que visibiliza `9.985,4 ha` ($\kappa=0{,}01$) a `27.764,2 ha` ($\kappa=0{,}05$) de suelo subutilizado $LS(\kappa)$ (`64,6 %–67,5 %` rural no agrícola).
3. **Soporte 2 (Reconciliación temporal `D5-A`, `D6-D`):** Distinguir el stock acumulado observado ($SUN_t^{\mathrm{obs}}$) de la ventana móvil de 40 años ($FAC_t^{40}$, cuya cobertura cae en GS de `85,7 %` a `61,5 %`), y acotar la activación escalonada en predios multi-año mediante $R_{1980}^{\mathrm{intra}} = 3.794{,}3\text{ ha}$ (`12,38 %` del flujo pos-1980 en GS).
4. **Límite de frontera (*Boundary audit*) y Futuras Investigaciones:** Un corte único transversal (`SII 2026-2`) no observa demoliciones totales ni sobrescrituras pasadas ($LU \to LV$, $LU \to LU$). Por acuerdo con el IP, (i) la separación entre margen extensivo e intensivo (`D5-C`) **no** se adopta aquí y queda como **futura investigación**, junto con (ii) el ensamblaje de **todas las bases históricas disponibles del SII** para identificar dinámicas refinadas de demoliciones ($\Phi_t, \varphi_t$) y (iii) el módulo espacial `1×1 km` + `IPU` (`[DEPENDENCIA EXTERNA]`).

### 2.2 Color Ledger (Okabe–Ito semántico)
- `cAccentA` (`#0072B2` azul): **Gran Santiago (`GS`)** y estimador central $SUN_t^{\mathrm{obs}}$ / $\kappa=0{,}01$.
- `cAccentB` (`#D55E00` naranja-bermellón): **Región Metropolitana (`RM` / `RM_RESTO`)** y subcuenta subutilizada $LS_t(\kappa)$.
- `cAccentC` (`#009E73` verde-azulado): **Cota micro-predial (`prim` / $y_i^{\min}$)** y `RM_RESTO`.
- `cAccentD` (`#E69F00` ámbar): **Ventana móvil ($FAC_t^{40}$) / cota neta de reedificación $\hat{\Phi}_t(\lambda)$**.
- Texto normal negro + citas/notas técnicas en gris (`\graycite{}`). Cero contrastes rojo-vs-verde.

### 2.3 Claim–Evidence Ledger (100 % verificado en `outputs/`, `ARS_CLAIM_AUDIT=1`)
| Afirmación planificada | Evidencia exacta en `outputs/` | Estado |
|---|---|---|
| RM suma `3.727.627` roles no agrícolas; `LN = 122.963,2 ha` (`62.182,4 ha` GS; `60.780,8 ha` RM Resto) | `outputs/summary_sii_2026_2.json` (`RM_roles_total`, `L_bars`) | `supported` |
| `32,9 %` de `LU` con líneas en RM (`27.998,1 / 85.023,2 ha`) está en área rural no agrícola (`R`) | `outputs/summary_sii_2026_2.json` (`LU_con_lineas_total - LU_con_lineas_UE`) | `supported` |
| Razón `GS/RM` del `FUN` ($\kappa=0{,}01$) cae de `0,88` (`1960–69`) y `0,69` (`1990–99`) a `0,31` (`2020–25`), con `FUN_RM = 1.490,77 ha/año` | `outputs/tables/tabla2_fun_decadas_gs_rm.csv` | `supported` |
| Subcuenta $LS(0{,}01)=9.985,4\text{ ha}$ (`64,62 %` en `R`) y $LS(0{,}05)=27.764,2\text{ ha}$ (`67,53 %` en `R`); sensibilidad $u_{2026}$ sube `+5,39 pp` (`61,02 % -> 66,42 %`) y `+13,58 pp` (`46,57 % -> 60,15 %`) | `outputs/tables/d4_subcuenta_LS_y_sensibilidad_LN.csv` | `supported` |
| Graduación histórica en RM: `1.870` predios (`3.290,8 ha`, $\kappa=0{,}01$) y `15.706` (`5.658,5 ha`, $\kappa=0{,}05$) | `outputs/tables/d4_subcuenta_LS_y_sensibilidad_LN.csv` | `supported` |
| En GS ($\kappa=0{,}01$), $FAC_{2023}^{40}=28.121,4\text{ ha}$ vs. $SUN_{2023}^{\mathrm{obs}}=44.400,1\text{ ha}$; $\theta_t^{40}$ cae de `85,7 %` (1980) a `61,5 %` (2025) | `outputs/tables/series_anuales_1940_2025.csv` | `supported` |
| Bodega y Almacenaje duplica su peso en RM de `3,91 %` (1980) a `8,04 %` (2025), mientras Habitacional baja de `73,10 %` a `71,12 %` | `outputs/tables/tabla3_sun_destinos_1980_2023_2025.csv` | `supported` |
| En GS ($t_0=1980, \kappa=0{,}01$), crecimiento logarítmico `1980–2023` pasa de `1,114` (`SUN_prop`) a `0,888` (`SUN_prim`), con $R_{1980}^{\mathrm{intra}} = 3.794,3\text{ ha}$ (`12,38 %` flujo pos-1980) | `outputs/tables/sensibilidad_inicializacion_SUN_t0.csv` | `supported` |
| Discrepancia Tabla 1 p. 6: `40.384` faltantes reales vs. `3.421` impresos (`36.963` omitidos) y `310.886` frente al texto de p. 6 | `outputs/tables/d7_auditoria_tabla1_y_roles_rm.csv` | `supported` (`A6` + mención en `Futuras investigaciones`) |
| Mapas $1\times 1\text{ km}$ y panel longitudinal multi-catastro SII | No disponibles en `data/` | `excluded` (en `Futuras investigaciones`) |

---

## 3. Mapa Diapositiva por Diapositiva (Portada + 11 Centrales + 6 Apéndice)

- **Portada `[plain]`** *(0,5 min de apertura hablada)*
- **1. ¿Cuánto suelo entra al mercado urbano y cómo evoluciona?** *(1,3 min)* — Motivación: cobertura satelital vs. catastro predial ex-BNUP; utilización ($LV \leftrightarrow LU$) vs. depreciación.
- **2. Este trabajo** *(1,4 min)* — Síntesis de resultados (`FUN` desplazado fuera del GS, `72,7 %` utilizado en GS, contabilidad $LN + LS(\kappa)$ y reconciliación $SUN_t$ vs. $FAC_t^{40}$).
- **3. Hoja de ruta** *(0,3 min)* — 4 paradas de la exposición.
- **4. El catastro SII opera en dos niveles sobre el continuo no agrícola** *(1,4 min)* — Continuo `U/E/R` (`32,9 %` en `R`), copropiedades `9xxxx` (`D2-A`), filtro $\mathcal{P}_\kappa$ (`D1-A/B`) y convención `D6-D` («efectivo» vs. «neto»). Nav: `A1` y `A6`.
- **5. Mantener el potencial fijo visibiliza suelo subutilizado** *(1,8 min)* — `fig09_d4_subcuenta_LS_y_tasas_u.png` + **Caja Cable a Tierra #1** (`D4-A` vs. `D4-C`). Nav: `A4`.
- **6. El flujo de utilización se desplazó fuera del Gran Santiago** *(1,6 min)* — `fig04_fun_gs_vs_rm.png` + `tabla2` (`GS/RM` de `0,88` a `0,31`; `1.490,8 ha/año` en RM). Nav: `A2`.
- **7. Una ventana móvil de 40 años subestima el stock acumulado** *(1,7 min)* — `fig05_sun_gs_vs_rm_w40_vs_obs.png` ($\theta_t^{40}$ en GS cae de `85,7 %` a `61,5 %`) + **Caja Cable a Tierra #2**.
- **8. El suelo logístico duplica su participación entre 1980 y 2025** *(1,4 min)* — Tabla nativa quirúrgica de `tabla3_sun_destinos_1980_2023_2025.csv` (Top 6 destinos RM). Nav: `A3`.
- **9. La activación en predios multi-año explica 12,4 % del flujo pos-1980** *(1,7 min)* — `fig06_ln_growth_sensitivity.png` (`1,114` vs. `0,888`; $R_{1980}^{\mathrm{intra}} = 3.794,3\text{ ha}$ como revelación *ex-post* de subutilización previa) + **Caja Cable a Tierra #3**. Nav: `A5`.
- **10. Futuras investigaciones** *(1,3 min)* — Los dos ejes discutidos con el IP (`D5-C` margen extensivo/intensivo + panel longitudinal con **todas las bases históricas del SII** para dinámica refinada de demoliciones) más módulo espacial `1×1 km` + `IPU` (`[DEPENDENCIA EXTERNA]`).
- **11. Conclusión** *(1,0 min)* — Cierre limpio en 3 puntos + implicación, sin botones.
- **Apéndice (`A1`–`A6`):** `A1` Dotaciones $L_1\dots L_4$ y `NBY`; `A2` Filtros $\kappa$ (`fig01` + Tabla 2); `A3` Destinos en GS (`fig07`–`fig08`); `A4` Diagnósticos formales y graduación (`fig_diag_sesgos_y_potencial.png`); `A5` Matriz de inicialización (`1940, 1946, 1980`); `A6` Auditoría forense de Tabla 1 (`40.384` faltantes reales / `36.963` omitidos) y diseño `1×1 km` + `IPU`.
