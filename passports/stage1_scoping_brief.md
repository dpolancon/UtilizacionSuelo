# Encuadre Reconciliado (Sesión 1 — Etapa 1 Scoping v0.2): Uso del Suelo vs. Dinámica de Estructuras, Reconciliación Empírica SII 2026-2 y Avenidas para $SUN_{t_0}$

- **Fecha:** 2026-11-27
- **Versión:** `v0.2-stage1-reconciled`
- **Orquestador:** `academic-pipeline` v3.12.0 (`ARS_PASSPORT_RESET=1`, `ARS_CLAIM_AUDIT=1`)
- **Sub-skill activa:** `deep-research` v2.9.4 (Investigación focalizada de encuadre y reconciliación metodológica)

---

## 1. Distinción Conceptual Corregida: Uso del Suelo vs. Flujos de Estructuras y Demoliciones

El objeto de estudio del documento es la **utilización física del suelo** (*Land underlying buildings and structures*, AN.2111 en SCN 2008 y Eurostat–OCDE, 2015; cuentas físicas de activos de suelo en UN SEEA Central Framework, 2014), **no** la depreciación del suelo:
- **El suelo ($A_i$, activo natural no producido AN.211) no se deprecia ni se consume.** Lo que cambia en el tiempo es su **estado de utilización** mediante flujos de adición (conversión/incorporación de terrenos al uso bajo estructuras) y flujos de reducción (salida del uso hacia sitio eriazo $LV$ cuando se demuelen todas las estructuras sin reemplazo).
- **La depreciación y la vida útil ($\tau_{\text{vida}} = 80$ años en SII) pertenecen exclusivamente al capital construido ($B_i$, activo producido AN.112).** En economía urbana dinámica (Brueckner, 1980; Wheaton, 1982; Rosenthal & Helsley, 1994) y demografía de parques edificados (Aksözen et al., 2017), el envejecimiento estructural y el alza del valor del suelo gatillan dos flujos físicos distintos sobre las estructuras con efectos opuestos sobre el suelo:
  1. **Demolición sin reedificación ($LU \to LV$, flujo de salida $D_t^{\text{out}}$):** La estructura desaparece y el terreno sale efectivamente del stock utilizado (flujo negativo de utilización, p. 7 del *working paper*). En el catastro actual figura como sitio eriazo (`W`), perdiéndose el registro histórico tanto de su entrada pasada como de su salida.
  2. **Demolición con reedificación (*teardown / redevelopment*, $LU \to LU$, flujo de reemplazo $R_t$):** Se demuele una estructura edificada en $t_1$ y se levanta una nueva en $t_2 > t_1$ sobre el mismo terreno ya utilizado. En términos reales de uso del suelo, el predio permaneció utilizado desde $t_1$; pero en un catastro transversal tributario (SII en Chile; ZTRAX/HISDAC-US en EE. UU., Leyk & Uhl, 2018; Uhl et al., 2021), la estructura demolida deja de tributar y su fecha $t_1$ queda **sobrescrita** por $t_2$ (*year-built overwriting bias*).

---

## 2. Reconciliación Empírica sobre Catastro SII 2026-2: ¿Qué hizo exactamente el documento de trabajo?

Al cruzar los `3.727.627` roles no agrícolas de RM en `BRORGA2441N_NAC_2026_2` con las `4.925.268` líneas válidas ($y_{i\ell} > 0, b_{i\ell} > 0$) en `BRORGA2441NL_NAC_2026_2` (consolidando unidades en copropiedad `col 15 = 0` hacia su `Rol Bien Común 1` en `cols 9–11`), se identificó con exactitud qué fórmula genera cada tabla y figura del *working paper*:

| Exhibición en *Working Paper* (Catastro 2024) | Cifra PDF (RM) | Réplica SII 2026-2 (RM, con BC1) | Definición matemática exacta aplicada por los autores |
| :--- | :---: | :---: | :--- |
| **Tabla 2 (p. 13):** `FUN` 2000–09 / 2010–19 | `1.678,9` / `1.679,5` ha/año | `1.590,9` / `1.668,9` ha/año | **`FUN` sin filtro FAR ($\kappa = 0,00$)** |
| **Figura 5 y p. 12:** `SUN` 1980 | `15.800` ha | `14.984` ha ($1941\text{–}1980$)<br>`15.408` ha ($1940\text{–}1980$) | **Flujo acumulado de ventana móvil $W=40$ años con $\kappa = 0,01$**: $\sum_{k=0}^{39} FUN_{t-k}^{(\kappa=0,01)}$ |
| **Figura 5 y p. 12:** `SUN` 2023 | `54.374` ha | `52.599` ha ($1984\text{–}2023$) | **Flujo acumulado de ventana móvil $W=40$ años con $\kappa = 0,01$** |
| **Tabla 3 (p. 16):** `SUN` 1980 (por destinos) | `18.159` ha | `17.792` ha ($0 < y \le 1980$) | **Stock observado acumulado sin ventana ($SUN_{1980}^{\text{full}}$) con $\kappa = 0,01$** |
| **Tabla 3 (p. 16):** `SUN` 2023 (por destinos) | `73.616` ha | `72.413` ha ($0 < y \le 2023$) | **Stock observado acumulado sin ventana ($SUN_{2023}^{\text{full}}$) con $\kappa = 0,01$** |

*(La diferencia sistemática de -1,6 % a -5 % entre Catastro 2024 y Catastro 2026-2 corresponde exactamente a dos años adicionales de revisión retrospectiva por reedificaciones/demoliciones 2024–2026, consistente con los Gráficos 2a–2b del propio documento).*

### Por qué el documento usa ambas definiciones
1. **En Sección III (Figuras 5–6, dinámica agregada 1980–2023):** Los autores buscan un indicador de crecimiento relativo homogéneo en la edad máxima de las estructuras ($\le 40$ años) donde el riesgo acumulado de demolición previa sea bajo (p. 8 y p. 12).
2. **En Sección IV (Tabla 3, estructura por destinos en 1980 y 2023):** Si aplicaran la ventana de 40 años a 2023, excluirían `~19.814 ha` de suelo efectivamente utilizado hoy en la RM cuyas edificaciones datan de antes de 1984, distorsionando gravemente el peso relativo entre usos históricos centrales (vivienda, educación, salud, administración pública) y usos periféricos recientes (bodegaje). Por ello en Tabla 3 emplean $SUN_t^{\text{full}}$ ($y_{i\ell} \le t, \kappa=0,01$).

---

## 3. Diagnóstico Formal: Supuestos Implícitos y Sesgos de Signo Opuesto

Descomponiendo las demoliciones en salida a eriazo ($D_t^{\text{out}}$) y reemplazo/reedificación sobre suelo ya utilizado ($R_t$), los dos estimadores del documento descansan sobre supuestos distintos y generan **sesgos de signo opuesto** sobre la dinámica del stock:

1. **Stock observado completo ($SUN_t^{\text{full}} = \sum_{\tau \le t} FUN_\tau$, usado en Tabla 3):**
   - En el año de corte catastral $T_{\text{cat}}$, es **exacto para el suelo hoy utilizado con estructuras tasadas** ($SUN_{T_{\text{cat}}}^{\text{full}} = LU_{T_{\text{cat}},\kappa}$).
   - Hacia atrás ($t_0 = 1980$), supone implícitamente $R_\tau = 0$ para $\tau \in (1980, T_{\text{cat}}]$. Como la reedificación sobrescribe $t_1 \le 1980$ con $t_2 > 1980$, **subestima el stock inicial verdadero $\Phi_{1980}$** y, por efecto base, **sobreestima la tasa de crecimiento 1980–2023** en zonas con intensa densificación/reedificación.
2. **Flujo acumulado de ventana móvil ($SUN_t^{W=40} = \sum_{k=0}^{39} FUN_{t-k}$, usado en Figuras 5–6):**
   - No cumple la identidad stock-flujo estándar ($\Delta SUN_t^W = FUN_t - FUN_{t-W} \neq FUN_t$).
   - Para que $\ln(SUN_t^{40}/SUN_{1980}^{40})$ mida sin sesgo $\ln(\Phi_t/\Phi_{1980})$, requiere el **supuesto de proporción constante de cohortes jóvenes**: $\theta_t^{40} \equiv SUN_t^{40}/\Phi_t = \text{constante}$ en el tiempo y entre GS y RM.
   - Como en el Gran Santiago sobrevive una gran cohorte construida entre 1941 y 1983 (`~19.814 ha` en RM) que sigue viva y utilizada en 2026 pero cruza los 40 años entre 1981 y 2023, $\theta_{t,\text{GS}}^{40}$ cae mecánicamente con el tiempo, **frenando hacia abajo la pendiente logarítmica del GS** en la Figura 6 más allá del agotamiento real de suelo vacante.

---

## 4. Cuatro Avenidas Formales y Empíricas de Resolución (Insumo para `F03` y Beamer)

1. **Avenida A1 — Separación axiomática y notacional (`SUN` vs. `FAC^W`) + Inducción hacia atrás desde $LU_{T_{\text{cat}}}$:**
   - Reservar $SUN_t^{\text{obs}}$ para el stock observado escrito hacia atrás desde el cierre conocido del catastro:
     $$SUN_t^{\text{obs}} = LU_{T_{\text{cat}},\kappa} - \sum_{\tau = t+1}^{T_{\text{cat}}} FUN_\tau$$
   - Renombrar explícitamente la serie de Figuras 5–6 como **Flujo Acumulado de Ventana $W$ ($FAC_t^W = \sum_{k=0}^{W-1} FUN_{t-k}$)** (retomando el término de la nota 15, p. 5 del propio documento), interpretándola como volumen de **incorporación + renovación estructural acumulada en $W$ años**, y homogeneizar explícitamente $\kappa$ entre tablas y figuras.
2. **Avenida A2 — Identificación por Cotas (Bounds) del Stock Inicial $\Phi_{t_0}$ mediante tasa de sobrescritura/reedificación ($\lambda$):**
   - Usar la revisión empírica inter-catastral documentada en Sección 2.2 (2018 vs. 2024: $\sim 3\%\text{–}5\%$ cada 6 años) para parametrizar la fracción de reedificación $\omega_\tau(\lambda) \in [0, 1]$ en:
     $$\hat{\Phi}_t(\lambda) = LU_{T_{\text{cat}},\kappa} - \sum_{\tau = t+1}^{T_{\text{cat}}} (1 - \omega_\tau(\lambda))\, FUN_\tau$$
     generando bandas de sensibilidad $[\underline{\Phi}_{t_0}, \overline{\Phi}_{t_0}]$ para $t_0 \in \{1940, 1946, 1980\}$ y verificando que las trayectorias verdaderas quedan acotadas entre los sesgos opuestos de $SUN_t^{\text{obs}}$ y $FAC_t^{40}$.
3. **Avenida A3 — Normalización respecto a la Dotación / Potencial Territorial ($u_t = SUN_t / \bar{L}_m$):**
   - Anclar el stock inicial y final frente al potencial de suelo observable en SII 2026-2 ($\bar{L}_1 = LU + LV_{\text{eriazos } W}$; $\bar{L}_2 = \text{suelo predial no agrícola + agrícola en zona } U+E$; $\bar{L}_3 = \text{dotación total GS/RM/Nacional}$; $\bar{L}_4(\kappa)$ ajustado por subutilización), separando analíticamente agotamiento extensivo ($u_t \to 1$) de renovación intensiva.
4. **Avenida A4 — Contraste Micro-Predial: Año de Primera Edificación ($y_i^{\min}$, *First Built-Up Year*) vs. Asignación Proporcional ($a_{i\ell}$):**
   - Comparar en `BRORGA2441NL` la serie donde todo el terreno $A_i$ se incorpora en $y_i^{\min} = \min_{\ell \in L_i} y_{i\ell}$ frente a la asignación proporcional $a_{i\ell}$, aislando de forma exacta y no paramétrica cuánto del flujo pos-$t_0$ ocurrió en predios que ya contaban con edificaciones sobrevivientes pre-$t_0$.

---

## 5. Referencias Primarias Verificadas (Base para `F03`)
- Aksözen, M., Hassler, U., Rivallain, M., & Kohler, N. (2017). Mortality analysis of an urban building stock. *Building Research & Information*, 45(3), 259–277.
- Brueckner, J. K. (1980). A vintage model of urban growth. *Journal of Urban Economics*, 8(3), 389–402.
- Eurostat & OECD. (2015). *Eurostat–OECD Compilation Guide on Land Estimations*. Publications Office of the European Union.
- Leyk, S., & Uhl, J. H. (2018). HISDAC-US, historical settlement data compilation for the conterminous United States over 200 years. *Scientific Data*, 5, 180175. https://doi.org/10.1038/sdata.2018.175
- Rosenthal, S. S., & Helsley, R. W. (1994). Redevelopment and the urban land price gradient. *Journal of Urban Economics*, 35(2), 182–200.
- United Nations et al. (2014). *System of Environmental-Economic Accounting 2012 — Central Framework*. United Nations.
- Uhl, J. H., Leyk, S., McShane, C. M., Braswell, A. E., Connor, D. S., & Balk, D. (2021). Fine-grained, spatiotemporal datasets measuring 200 years of land development in the United States. *Earth System Science Data*, 13(1), 119–153. https://doi.org/10.5194/essd-13-119-2021
- Wheaton, W. C. (1982). Urban spatial development with durable but replaceable capital. *Journal of Urban Economics*, 12(1), 53–67.
