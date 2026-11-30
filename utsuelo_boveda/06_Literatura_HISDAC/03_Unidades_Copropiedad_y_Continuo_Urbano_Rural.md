---
id: LIT-003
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

# Unidades, Copropiedad y Continuo Urbano-Rural No Agrícola

> **Propósito:** Contrastar cómo [[01_Ficha_Leyk_Uhl_2018_HISDAC]] y [[02_Ficha_Uhl_etal_2021_Evolucion_200_Anios]] resuelven el problema de la unidad de observación, la copropiedad y la heterogeneidad del tamaño predial rural-periurbano, y qué alternativas metodológicas abre esto para nuestro estudio con el SII.

---

## 1. Unidad jurídica vs. unidad física de terreno: `BUPR` / `BUPL` frente a Copropiedades SII

### 1.1 Evidencia de la literatura local
- En ZTRAX, los departamentos u oficinas acogidos a condominio generan múltiples registros legales (`BUPR`) sobre una misma ubicación física (`BUPL`) (Uhl et al., 2021, pp. 121, 129–130).
- Leyk & Uhl (2018, pp. 6–7) disuelven estos puntos co-localizados antes de evaluar `FBUY`, y Uhl et al. (2021, p. 136) demuestran que `BUPL` representa con menor sesgo la evolución física de las edificaciones en áreas densas que `BUPR`.

### 1.2 Equivalente exacto en el Catastro SII (`BRORGA2441`)
En `BRORGA2441N`, las unidades en copropiedad registran superficie individual `col 15 = 0` y apuntan mediante `cols 9–14` a uno o dos **Roles de Bien Común** (manzanas `9xxxx`), donde reside la superficie común de terreno $A_{\text{BC}}$, mientras que las líneas edificadas $b_{i\ell}$ están asociadas a los roles individuales en `BRORGA2441NL` (véase nota 14 en p. 4 de [[Documento de trabajo - Fuente inicial]]).

### 1.3 Alternativas abiertas para decidir con el IP (Decisión D1)
- **Alternativa D1-A (Consolidación al paño matriz `BUPL-predial`, implementada en pruebas preliminares):** Agrupar todas las líneas $b_{i\ell}$ de las unidades copropietarias y del bien común sobre el paño matriz $A_{\text{BC}}$, calculando un único $\text{FAR}_{\text{BC}} = B_{\text{BC}}/A_{\text{BC}}$ del edificio/condominio.
  - *Ventaja:* Coherencia física total con `BUPL` (Uhl et al., 2021) y con la jerarquía predial de [[Predio_vs_Lineas]].
  - *Cuidado técnico:* En condominios horizontales extensos (macrolotes o *planned communities* advertidos en Uhl et al., 2021, p. 130 Fig. 7e), el bien común agrupa múltiples viviendas construidas en distintos años.
- **Alternativa D1-B (Prorrateo previo de cuotas de terreno común por avalúo o superficie construida hacia cada rol individual `BUPR`):** Asignar primero a cada unidad $u$ una cuota de terreno común $A_u = A_{\text{BC}} \cdot w_u$ y tratar cada unidad como predio.
  - *Observación algebraica:* Si el prorrateo $w_u$ usa superficie construida ($b_u / B_{\text{BC}}$), el flujo agregado $FUN_t$ y el $\text{FAR}_u = b_u / A_u = B_{\text{BC}}/A_{\text{BC}}$ son **idénticos** a D1-A; solo difiere el conteo de «predios» reportado y el prorrateo cuando existen dos bienes comunes escalonados (`BC1` y `BC2`) o roles con terreno propio positivo y bien común simultáneo (`10.259` roles y `1.213,6 ha` en RM).

---

## 2. El universo no agrícola como continuo urbano-rural y la regla de una sola línea

### 2.1 Evidencia de la literatura local y convergencia con el proyecto
- **No confundir rural con agrícola:** En [[Documento de trabajo - Fuente inicial]] (pp. 2–3), la partición sustantiva sigue a OCDE (2015): suelo no agrícola (*bajo estructuras*) vs. suelo agrícola (*bajo cultivos*), reconociendo que el suelo no agrícola atraviesa áreas urbanas (`U`), de extensión (`E`) y rurales (`R`).
- **Validación en el continuo:** Uhl et al. (2021, pp. 126, 132–135) evitan recortar el análisis en límites urbanos administrativos y evalúan todo el territorio a lo largo de un **continuo rural-urbano** (`RUCC 1–9` y percentiles de densidad), mostrando cómo cambian el tamaño de lote, la completitud y la densidad edificada a lo largo del gradiente.
- **El problema de los grandes lotes rurales/periurbanos:** Leyk & Uhl (2018, p. 9) advierten que usar la superficie total de lotes catastrales sin refinar en zonas rurales *"sobreestima drásticamente el suelo edificado"* debido a grandes paños con pequeñas estructuras.

### 2.2 Asimetría estructural detectada entre predios de una línea ($|L_i|=1$) y multi-línea ($|L_i|\ge 2$)
Al mantener en paralelo las tres especificaciones acordadas para la exploración —**(a) sin ajuste ($\kappa=0$), (b) $\kappa=0{,}01$ y (c) $\kappa=0{,}05$** (véase [[FAR]])—, ocurre un fenómeno crucial:
- En **predios con una sola línea de construcción** ($|L_i|=1$, que representan el `56,0 %` de las unidades con líneas y el `34,1 %` de la superficie en RM; `72,5 %` y `62,3 %` sumando predios con múltiples líneas del mismo año), **toda regla temporal intra-predial colapsa al mismo valor** ($a_{i1} = A_i$, sesgo *look-back* $\beta_{i,t} = 0$). La regla proporcional no modera el tamaño del lote cuando $|L_i|=1$.
- En consecuencia, para predios de una sola línea, pasar de $\kappa=0$ a $\kappa=0{,}01$ o $\kappa=0{,}05$ opera como un **interruptor todo-o-nada** ($100\%$ de $A_i$ adentro vs. $0\%$ adentro). De hecho, el `86,7 %` de las unidades excluidas por $\kappa=0{,}01$ y el `72,9 %` de las excluidas por $\kappa=0{,}05$ en la RM son predios de una sola línea.

### 2.3 Alternativas abiertas para decidir con el IP (Decisión D2 y D3)
- **Decisión D2 — Presentación de los umbrales $\kappa$:**
  - *D2-A (Familia paramétrica explícita):* Reportar sistemáticamente la terna $\kappa \in \{0,\; 0{,}01,\; 0{,}05\}$ en un mismo marco unificado (evitando el salto implícito actual del documento base entre Tabla 2 con $\kappa=0$ y Figura 5 / Tabla 3 con $\kappa=0{,}01$).
  - *D2-B (Serie central + bandas de sensibilidad):* Fijar $\kappa = 0{,}01$ como serie central en el cuerpo y reportar $\kappa = 0$ y $\kappa = 0{,}05$ como cotas de sensibilidad al continuo periurbano/industrial.
- **Decisión D3 — Destino contable de los predios subutilizados ($0 < \text{FAR}_i < \kappa$) en $LN_t = LU_t + LA_t$:**
  - *D3-A (Reclasificación interna con denominador fijo $LN$):* El suelo no agrícola total $LN$ permanece invariante ante cambios en $\kappa$; los predios con $0 < \text{FAR}_i < \kappa$ pasan de $LU_t(\kappa)$ a una subcuenta de **suelo subutilizado** $LS_t(\kappa)$ dentro de $LA_t(\kappa) = LV_W + LS_t(\kappa)$ (conectando con la nota 10 de p. 3 del documento base sobre «suelo disponible»).
  - *D3-B (Recorte de universo elegible $\mathcal{P}_\kappa$):* Los predios con $\text{FAR}_i < \kappa$ quedan fuera tanto del numerador como del denominador elegible $LN(\kappa)$, interpretándose como predios rurales/extensivos que aún no operan plenamente en el régimen urbano-industrial.

Relacionadas: [[00_Indice_HISDAC_y_Decisiones_IP]] · [[FAR]] · [[Predio_vs_Lineas]] · [[Utilizacion del suelo]].
