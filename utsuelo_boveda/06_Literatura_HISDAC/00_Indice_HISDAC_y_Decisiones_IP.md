---
id: LIT-000
tipo: indice_literatura
estado_trabajo: borrador
acuerdo_equipo: no_consultado
autor_nota: asistente
fuentes_locales:
  - "literature/LeykUhl2018.pdf"
  - "literature/Uhl_etal2021.pdf"
  - "[[Documento de trabajo - Fuente inicial]]"
actualizado: 2026-11-27
---

# Literatura Comparada HISDAC-US · Índice y Pauta para Reunión con el IP

> **Alcance y regla de evidencia:** Todas las notas de esta carpeta (`06_Literatura_HISDAC`) fueron elaboradas **exclusivamente a partir de la lectura íntegra de los dos PDFs locales** ubicados en `C:\ReposGitHub\UtilizacionSuelo\literature\` (`LeykUhl2018.pdf` y `Uhl_etal2021.pdf`), en cruce con [[Documento de trabajo - Fuente inicial]] y las notas de [[F01_Formalizacion_SUN-FUN]] y [[F02_Formalizacion_SUN-FUN]], **sin recurrir a búsquedas en internet**. Todas las propuestas e interpretaciones tienen carácter de `borrador` y estado `no_consultado` ([[02 - Roles y decisiones]], [[03 - Fuentes conceptos y siglas]]).

---

## 1. Por qué estos dos artículos son estratégicos para nuestro proyecto

El programa **HISDAC-US** (*Historical Settlement Data Compilation for the United States*), desarrollado por Stefan Leyk, Johannes H. Uhl y coautores a partir de la base catastral y tributaria **ZTRAX** (~374–400 millones de registros; ~150 millones de registros prediales/estructurales con atributo `year built`), enfrenta **exactamente la misma familia de problemas metodológicos** que nuestro estudio sobre el Catastro Detallado del SII (`BRORGA2441`):
1. Reconstruir series largas de utilización/desarrollo de suelo hacia atrás a partir de un **catastro tributario contemporáneo** que omite demoliciones históricas y puede sobrescribir fechas tras reedificaciones.
2. Conciliar **unidades jurídicas/tributarias** (roles individuales, departamentos en copropiedad) con **unidades físicas de terreno y edificación**.
3. Controlar la distorsión que introducen los **grandes predios rurales y periurbanos** a lo largo del **continuo urbano-rural**.
4. Cuantificar la **incertidumbre espacial** (geocodificación de puntos sin polígonos prediales llevados a grillas regulares) y la **incertidumbre temporal** (estructuras sin año de construcción o con años *dummy*).

---

## 2. Mapa de lectura de esta carpeta

1. **Fichas de fuentes primarias (evidencia verificada con localizadores exactos):**
   - [[01_Ficha_Leyk_Uhl_2018_HISDAC]]: Análisis de *Scientific Data* (2018, pp. 1–14) — productos `BUI` y `FBUY`, problema del tamaño predial rural, métricas geométricas `IPU`/`OPU` con círculos circunscritos al área predial y capas `TMiss`/`APixMiss`/`LUMiss`/`GeoMiss`.
   - [[02_Ficha_Uhl_etal_2021_Evolucion_200_Anios]]: Análisis de *Earth System Science Data* (2021, pp. 119–153; PDF pp. 1–35) — evolución hacia `BUPR`, `BUPL` y `BUA`, capas contemporáneas vs. fechadas, taxonomía tripartita del sesgo de supervivencia y validación multi-escala en el continuo rural-urbano.
2. **Notas de transferencia metodológica hacia nuestro proyecto (análisis de alternativas):**
   - [[03_Unidades_Copropiedad_y_Continuo_Urbano_Rural]]: Cómo tratar copropiedades (`BUPR` vs. `BUPL` ↔ roles SII vs. Bien Común `9xxxx`) y cómo modelar el universo **no agrícola** a lo largo del continuo urbano-rural bajo $\kappa \in \{0,\; 0{,}01,\; 0{,}05\}$ (incluyendo la asimetría en predios de una sola línea).
   - [[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]]: Los tres componentes del sesgo de supervivencia/reemplazo, la inicialización de $SUN_{t_0}$, nuestra **Avenida 4** (primera línea predial $y_i^{\min}$ vs. asignación proporcional $a_{i\ell}$) y el registro de **avenidas alternativas para comparación futura**.
   - [[05_Incertidumbre_Espacial_Temporal_y_Matriz_Decisiones_IP]]: Solución directa al error geométrico de los cuadrantes de $1 \times 1\text{ km}$ (Figuras 9–11 del documento base), capas de incertidumbre SII y **Matriz Ejecutiva de 6 Decisiones Abiertas para deliberar con el IP**.
   - [[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]]: Evaluación crítica directa de en qué puntos HISDAC-US **alimenta**, **no alimenta** o **contradice** nuestra Avenida 4 de formalización.

---

## 3. Equivalencia estructural rápida: ZTRAX / HISDAC-US vs. SII `BRORGA2441`

| Dimensión | ZTRAX / HISDAC-US (Leyk & Uhl 2018; Uhl et al. 2021) | Catastro SII Chile (`BRORGA2441` + Documento Base) |
| :--- | :--- | :--- |
| **Fuente base** | Registros de tasación fiscal condales armonizados en ZTRAX (~150 M registros con ubicación). | Nómina `BRORGA2441N` / `NL` (8,63 M roles no agrícolas nacionales; 3,73 M en RM en `2026_2`). |
| **Atributo temporal** | `built-year` / `year-built` de la estructura tasada; sujeto a omisión (`TMiss`), años *dummy* y sobrescritura por reemplazo. | Año de línea de construcción `col 7` en `NL` (`0000` en pavimentos/piscinas sin depreciación, nota 18 p. 5). |
| **Superficie edificada** | `BUI` (*Built-Up Intensity*): suma acumulada de superficie interior bruta ($\text{m}^2$) por celda de $250\text{ m}$. | $B_i(t) = \sum_{\ell: y_{i\ell} \le t} b_{i\ell}$: superficie construida acumulada por predio/celda. |
| **Primer año de ocupación** | `FBUY` (*First Built-Up Year*, 2018) y `BUA` binaria (2021) a escala de celda ($250\text{ m}$). | Adaptación micro-predial en estudio: $y_i^{\min} = \min_{\ell \in L_i} y_{i\ell}$ sobre el terreno neto $A_i$. |
| **Superficie de suelo** | No agregan directamente área predial bruta por riesgo de sobreestimación en grandes lotes rurales (2018, p. 9); usan grillas de $250\text{ m}$–$1.000\text{ m}$. | Objeto central del trabajo: suelo predial neto de [[BNUP - Bienes nacionales de uso publico]] ($A_i$), regulado con umbrales $\kappa \in \{0,\; 0{,}01,\; 0{,}05\}$ de [[FAR]]. |
| **Copropiedades** | Distinción explícita entre `BUPR` (unidades legales) y `BUPL` (sitios físicos deduplicados) (2021, p. 121). | Roles individuales (`col 15 = 0`) vinculados a `Rol Bien Común` (`cols 9–14`, manzanas `9xxxx`). |
| ** Propiedad pública** | ZTRAX omite la mayoría de edificios públicos (~5 % de subestimación, 2021 Apéndice C, p. 141). | SII excluye BNUP, incluye bienes fiscales (`P, E, S`), pero omite terrenos útiles sin líneas tasadas (nota 19, p. 6). |

---

## 4. Ruta sugerida para presentar al IP

1. Mostrar la **convergencia internacional**: los desafíos detectados en la Sección 2.2 del documento de trabajo (demoliciones, reedificación, predios rurales extensos y error geométrico sin polígonos) coinciden punto por punto con los que documenta la literatura líder sobre catastros fiscales en *Nature Scientific Data* y *ESSD*.
2. Revisar [[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]] para distinguir con honestidad qué aporta HISDAC-US a nuestra Avenida 4 y qué tensiones deja abiertas.
3. Recorrer las **8 decisiones abiertas (`D1`–`D8`)** en la mesa interactiva [[00_Interfaz_Reunion_IP]] (o en la pizarra [[Tablero_Visual_Decisiones_IP.canvas]]), y revisar las tareas que se gatillan según cada acuerdo en [[01_Hoja_de_Ruta_Orquestador_Post_Reunion]].

Relacionadas: [[INICIO]] · [[Mapa del documento]] · [[SUN y FUN]] · [[F01_Formalizacion_SUN-FUN]] · [[F02_Formalizacion_SUN-FUN]].
