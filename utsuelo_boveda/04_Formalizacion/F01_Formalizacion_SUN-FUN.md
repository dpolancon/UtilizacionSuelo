---
title: "Formalización SUN-FUN — Nota 1: convenciones y notación (v3, acuerdos post-reunión IP)"
tags: [formalizacion, SUN, FUN, suelo, urbanismo]
status: acordado-IP-S02
actualizado: 2026-11-29
---

# Formalización SUN-FUN — Nota 1 (v3)

## Estructura de dos niveles

- **Nivel 1 — predio** ($i\in\mathcal{P}_\kappa$): unidad de análisis del mercado, elegibilidad y exclusión (`D1-A`, `D2-A`).
- **Nivel 2 — línea de construcción** ($\ell\in L_i$): unidad interna de asignación temporal y micro-fundación stock-flujo (`D1-B`).

## Convenciones

- $t$: año calendario.
- $\mathcal{P}$: predios no agrícolas en el catastro (`BRORGA2441N`), consolidando copropiedades de `área = 0` sobre su rol matriz `9xxxx` (`D2-A`).
- $\mathcal{P}_\kappa=\{i\in\mathcal{P}: B_i/A_i\ge\kappa\}$: universo de análisis bajo el umbral $\kappa$ evaluado en el catastro de corte.
- $A_i$: superficie del terreno $i$ ya descontado de BNUP (suelo comercializable **efectivo**, p. 1).
- $L_i$: líneas de construcción del predio $i$.
- $b_{i\ell}$: superficie construida de la línea $\ell$.
- $y_{i\ell}$: año de construcción de la línea $\ell$.
- $B_i=\sum_{\ell\in L_i}b_{i\ell}$.

## Corrección de errata y partición contable (`D4-A`)

El documento indica $LN=LU+LN$. Debe leerse:

$$
LN_t = LU_t + LA_t
$$

Bajo el acuerdo **`D4-A`** ($LN$ fijo respecto del potencial no agrícola total), al aplicar un umbral $\kappa > 0$:

$$
LN = LU_t(\kappa) + LA_t(\kappa), \qquad LA_t(\kappa) = LV_W + LS(\kappa) + \text{NBY}
$$

donde $LV_W$ corresponde a sitios eriazos (`W`), $LS(\kappa)$ es la subcuenta de **suelo subutilizado** ($0 < \text{FAR}_i < \kappa$) y $\text{NBY}$ agrupa predios con destino distinto de `W` sin líneas de construcción fechadas (ver [[F03_Inicializacion_y_Stock_Inicial]]).

## Parámetros

| Símbolo | Valor | Rol |
|---|---|---|
| $W$ | 40 u 80 años | ventana móvil de acumulación para $FAC_t^{W}$ |
| $\tau_{vida}$ | 80 años | vida útil SII; acota confiabilidad hacia atrás frente a demoliciones |
| $\kappa$ | $0{,}01$ central; $\{0,\; 0{,}05\}$ sensibilidad | umbral de exclusión por FAR predial en catastro de corte (`D3-B`) |

$W$ y $\tau_{vida}$ son parámetros distintos: $\tau_{vida}$ acota la calidad del $FUN$; $W$ define la ventana móvil $FAC_t^{W}$. No son alternativas excluyentes.

## Micro-fundación stock-flujo (nivel línea)

$$
f_{i\ell,t}=a_{i\ell}\,\mathbf{1}\{y_{i\ell}=t\},\qquad
s_{i\ell,t}=a_{i\ell}\,\mathbf{1}\{y_{i\ell}\le t\}
$$

$$
s_{i\ell,t}=s_{i\ell,t-1}+f_{i\ell,t},\qquad
s_{i\ell,T_{\mathrm{cat}}}=a_{i\ell}\quad (T_{\mathrm{cat}}\in\{2024,\; 2026\})
$$

## Ancla predial

$$
f_{i,t}=\sum_{\ell\in L_i}f_{i\ell,t},\qquad
s_{i,t}=\sum_{\ell\in L_i}s_{i\ell,t}
$$

$$
s_{i,t}=s_{i,t-1}+f_{i,t},\qquad
s_{i,T_{\mathrm{cat}}}=A_i
$$

## Agregación al sistema

$$
FUN_t=\sum_{i\in\mathcal{P}_\kappa}f_{i,t},\qquad
SUN_t^{\mathrm{obs}}=\sum_{i\in\mathcal{P}_\kappa}s_{i,t}
$$

$$
SUN_t^{\mathrm{obs}}=SUN_{t-1}^{\mathrm{obs}}+FUN_t
$$

## Ventana móvil $W$ ($FAC_t^{W}$, nota 15 p. 5)

$$
FAC_t^{W}=\sum_{i\in\mathcal{P}_\kappa}\sum_{\ell:\,t-W<y_{i\ell}\le t}a_{i\ell}
=\sum_{k=0}^{W-1}FUN_{t-k}
$$

$$
FAC_t^{W}=FAC_{t-1}^{W}+FUN_t-FUN_{t-W}
$$

## Versión neta de demoliciones ($\varphi_t, \Phi_t$)

$$
\delta_{i\ell,t}=a_{i\ell}\,\mathbf{1}\{\ell\text{ demolida en }t\}
$$

$$
\varphi_{i\ell,t}=f_{i\ell,t}-\delta_{i\ell,t},\qquad
\phi_{i\ell,t}=\phi_{i\ell,t-1}+\varphi_{i\ell,t}
$$

$$
\varphi_t=FUN_t-D_t,\qquad D_t=\sum_{i\in\mathcal{P}_\kappa}\sum_{\ell\in L_i}\delta_{i\ell,t}
$$

$$
\Phi_t=\sum_{i\in\mathcal{P}_\kappa}\sum_{\ell\in L_i}\phi_{i\ell,t}
$$

## Identidad puente

$$
FAC_t^{W}=\Phi_t-\Phi_{t-W}+\sum_{k=0}^{W-1}D_{t-k}
$$

## Nomenclatura (`D6-D`)

- $FUN_t$: flujo de utilización observado sobre suelo **efectivo** (descontando BNUP).
- $SUN_t^{\mathrm{obs}}$: stock de utilización acumulado observado sobre suelo **efectivo** (ex-BNUP, Tabla 3).
- $FAC_t^{W}$: flujo acumulado de ventana móvil $W$ años (ex-BNUP, nota 15 p. 5; Figuras 5–6).
- $\varphi_t$: flujo **neto** de utilización (descontando demoliciones $D_t$).
- $\Phi_t$: stock **neto** de utilización (descontando demoliciones acumuladas).

Convención acordada (`D6-D`): se conservan las siglas observadas $SUN_t$, $FUN_t$ y $FAC_t^{40}$ aclarando que miden suelo comercializable **«efectivo» (ex-BNUP)**, y se reserva **«neto (de demoliciones)»** exclusivamente para $\varphi_t$ y $\Phi_t$.