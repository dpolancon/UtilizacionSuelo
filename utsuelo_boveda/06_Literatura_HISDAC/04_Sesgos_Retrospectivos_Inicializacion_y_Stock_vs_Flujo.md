---
id: LIT-004
tipo: discusion
estado_trabajo: borrador
acuerdo_equipo: no_consultado
autor_nota: asistente
fuentes_locales:
  - "literature/LeykUhl2018.pdf"
  - "literature/Uhl_etal2021.pdf"
  - "[[Documento de trabajo - Fuente inicial]]"
actualizado: 2026-11-27
---

# Sesgos Retrospectivos, Inicialización ($SUN_{t_0}$) y Avenidas Metodológicas

> **Propósito:** Utilizar la taxonomía de sesgos retrospectivos de [[01_Ficha_Leyk_Uhl_2018_HISDAC]] y [[02_Ficha_Uhl_etal_2021_Evolucion_200_Anios]] para fundamentar la inicialización de $SUN_{t_0}$, precisar nuestra **Avenida 4** (micro-descomposición predial dentro de [[F01_Formalizacion_SUN-FUN]] y [[F02_Formalizacion_SUN-FUN]]) y dejar documentadas las **avenidas alternativas** para comparaciones metodológicas futuras.

---

## 1. Lo que enseñan Leyk & Uhl sobre reconstruir stocks hacia atrás

De la lectura conjunta de `LeykUhl2018.pdf` (pp. 5, 7, 10) y `Uhl_etal2021.pdf` (pp. 120–123, 128, 134–136, 150) se desprenden cuatro lecciones directas para [[SUN y FUN]]:

1. **Separar stock acumulado de diferencias en ventanas móviles:**
   - En HISDAC-US, los stocks (`BUI`, `BUPR`, `BUPL`, `BUA`) se definen **siempre como series acumuladas desde el origen hasta $T$** (`built-year <= T`, Uhl et al., 2021, p. 125), mientras que las **ventanas móviles** (p. ej., intervalos móviles de 30 años en Uhl et al., 2021, p. 150) se usan exclusivamente para visualizar *flujos de cambio reciente*, nunca como reemplazo del nivel del stock.
   - Esto respalda distinguir formalmente en nuestro trabajo el **Stock de Utilización Observado ($SUN_t$)** (usado implícitamente en la Tabla 3 del documento base) del **Flujo Acumulado de Ventana $W$ ($FAC_t^W = \sum_{k=0}^{W-1} FUN_{t-k}$)** (usado en las Figuras 5–6 del documento base y definido como «flujo acumulado» en su nota 15, p. 5).

2. **Separar el stock contemporáneo total del stock retrospectivo fechado:**
   - Uhl et al. (2021, p. 121 y Sec. 4.4.3 p. 137) publican una **capa contemporánea (`circa 2016`)** que incluye propiedades edificadas *sin* año de construcción, separada de las **series fechadas (`1810–2015`)**.
   - En el SII (`2026_2`), esto permite no perder de vista las `6.763,6 ha` en RM (`81.482,2 ha` nacionales) de predios no agrícolas con destino distinto de eriazo (`dest != W`) que carecen de líneas con año válido (notas 18 y 19, pp. 5–6 del documento base): forman parte del uso contemporáneo observable, aunque no puedan fecharse en la serie anual $FUN_t$.

3. **El dilema del Mecanismo 3 de Uhl et al. (2021, p. 128) trasladado a la superficie predial $A_i$:**
   - Uhl et al. (2021, p. 128) advierten que proyectar atributos actuales hacia el primer año registrado puede generar **error de comisión retrospectiva** (si una estructura actual mucho más densa hereda una fecha antigua) o **error de omisión retrospectiva** (si reedificaciones recientes borran u opacan el peso de estructuras previas).
   - Trasladado a nuestro modelo de dos niveles ([[F02_Formalizacion_SUN-FUN]]) en el `27,5 %` de predios de la RM que poseen líneas de distintos años (`32.025 ha` con $\kappa=0$):
     - **Asignar el 100 % de $A_i$ en la primera línea $y_i^{\min}$** (adaptación predial de `FBUY`/`BUA`, menos sensible al reemplazo parcial según Uhl et al., 2021, p. 128) evita subestimar la presencia temprana del predio, pero asume que ninguna fracción del paño estaba subutilizada en $y_i^{\min}$.
     - **Asignar $a_{i\ell} = A_i b_{i\ell}/B_i$ proporcionalmente** modera el peso de primeras edificaciones pequeñas (argumento de subutilización revelada *ex post* en p. 8 del documento base), pero introduce el **sesgo *look-back* $\beta_{i,t} \ge 0$** cuando el denominador $B_i$ crece en décadas posteriores.

---

## 2. Avenida 4 (Desarrollo formal prioritario): Descomposición micro-predial en $t_0$

Siguiendo la continuidad con [[F01_Formalizacion_SUN-FUN]] y [[F02_Formalizacion_SUN-FUN]], para cualquier corte inicial $t_0 \in \{1940,\; 1946,\; 1980\}$ y umbral $\kappa \in \{0,\; 0{,}01,\; 0{,}05\}$, definimos sobre cada predio elegible $i \in \mathcal{P}_\kappa$ su año de primera edificación observada $y_i^{\min} = \min_{\ell \in L_i} y_{i\ell}$. Entonces la superficie total de los predios ya incorporados en o antes de $t_0$ se descompone exactamente en dos términos no negativos:

$$
\underbrace{SUN_{t_0}^{\mathrm{prim}}(\kappa)}_{\sum_{i \in \mathcal{P}_\kappa} A_i\,\mathbf{1}\{y_i^{\min} \le t_0\}}
\;=\;
\underbrace{SUN_{t_0}^{\mathrm{prop}}(\kappa)}_{\sum_{i \in \mathcal{P}_\kappa} \sum_{\ell:\, y_{i\ell} \le t_0} a_{i\ell}}
\;+\;
\underbrace{R_{t_0}^{\mathrm{intra}}(\kappa)}_{\sum_{i \in \mathcal{P}_\kappa:\, y_i^{\min} \le t_0} \sum_{\ell:\, y_{i\ell} > t_0} a_{i\ell}}
$$

- **Propiedades verificadas:**
  1. En el **72,5 %** de los predios de la RM (`1_linea` + `multi_mismo_anio`), $R_{i,t_0}^{\mathrm{intra}} \equiv 0$ y ambas medidas coinciden exactamente.
  2. En el cierre del catastro ($t = T_{\text{cat}} = 2026$), $R_{T_{\text{cat}}}^{\mathrm{intra}}(\kappa) = 0$ y ambas convergen a la misma ancla terminal exacta $LU_{2026}(\kappa) = \sum_{i \in \mathcal{P}_\kappa} A_i$.
  3. Entre $t_0$ y $T_{\text{cat}}$, todo el flujo acumulado pos-$t_0$ se separa limpiamente en **incorporación extensiva de nuevos predios** ($y_i^{\min} > t_0$) más **activación/densificación intra-predial** sobre predios ya iniciados ($R_{t_0}^{\mathrm{intra}}$, equivalente al `12,4 %` del flujo pos-1980 en Gran Santiago y `8,1 %` en RM para $\kappa=0{,}01$).

### Alternativa interna abierta para el IP (Decisión D4)
- **D4-A:** Conservar $SUN_t^{\mathrm{prop}}(\kappa)$ como serie principal (preservando intacta $\Delta SUN_t = FUN_t$ del documento base) y reportar $SUN_t^{\mathrm{prim}}(\kappa)$ y $R_{t_0}^{\mathrm{intra}}(\kappa)$ como cota superior micro-predial y medida de densificación sobre paños preexistentes.
- **D4-B:** Adoptar $SUN_t^{\mathrm{prim}}(\kappa)$ como stock de *suelo incorporado* (análogo predial de `BUA`/`FBUY`) y tratar las líneas posteriores $y_{i\ell} > y_i^{\min}$ como flujo de *intensificación edificatoria* ($\Delta \text{FAR}_{i,t}$), separando margen extensivo y margen intensivo.

---

## 3. Registro de Avenidas Alternativas para Comparación Metodológica Futura

De acuerdo con la orientación de investigación del usuario, se dejan documentadas aquí tres avenidas complementarias —no adoptadas como cierre principal actual— para futuros ejercicios comparativos de robustez:

1. **Avenida Alternativa A1/A2 — Cotas paramétricas de sobrescritura por reedificación ($\hat{\Phi}_t(\lambda)$):**
   - *Idea:* Calibrar una tasa anual de reemplazo con sobrescritura de fecha $\lambda$ (usando la comparación entre ediciones sucesivas del catastro SII 2018 vs. 2024 de los Gráficos 2a–2b, o 2024 vs. 2026-2) para acotar la pérdida por los Mecanismos 1 y 2 de Uhl et al. (2021, p. 128): $\hat{\Phi}_{t_0}(\lambda) = \min\!\left(LU_{T_{\text{cat}}},\; SUN_{t_0}^{\mathrm{obs}} / (1-\lambda)^{T_{\text{cat}}-t_0}\right)$.
   - *Cuándo activarla:* Cuando se disponga en el repositorio de múltiples cortes históricos del catastro SII (p. ej., 2014, 2018, 2024, 2026) que permitan estimar empíricamente $\lambda$ por comuna y destino en vez de suponerlo constante.
2. **Avenida Alternativa A3 — Modelos de imputación e integración con fuentes históricas externas:**
   - *Idea:* Siguiendo la agenda futura planteada en las conclusiones de Uhl et al. (2021, p. 138: estrategias de imputación y cruce con censos históricos de vivienda y mapas topográficos antiguos), contrastar `SUN` contra conteos comunales de viviendas en Censos chilenos (1940–2024) y permisos de edificación INE/MINVU pos-1990 (mencionado en p. 11 del documento base).
3. **Avenida Alternativa A5 — Ventanas móviles $FAC_t^W$ de ancho variable ($W \in \{30, 40, 80\}$):**
   - *Idea:* En línea con los intervalos móviles de 30 años del suplemento de Uhl et al. (2021, p. 150), conservar $FAC_t^W$ únicamente como indicador acotado de *dinamismo constructivo y renovación de mediano plazo*, evaluando explícitamente la caída de la razón $\theta_t^W = FAC_t^W / SUN_t^{\mathrm{obs}}$ en centros históricos frente a periferias.

Relacionadas: [[00_Indice_HISDAC_y_Decisiones_IP]] · [[Que significa neto]] · [[F01_Formalizacion_SUN-FUN]] · [[F02_Formalizacion_SUN-FUN]].
