---
id: LIT-002
tipo: fuente
estado_trabajo: borrador
acuerdo_equipo: no_consultado
autor_nota: asistente
fuentes_locales:
  - "literature/Uhl_etal2021.pdf"
actualizado: 2026-11-27
---

# Ficha de Fuente · Uhl et al. (2021) — *200 Years of Land Development in the US*

**Referencia completa:** Uhl, J. H., Leyk, S., McShane, C. M., Braswell, A. E., Connor, D. S., & Balk, D. (2021). Fine-grained, spatiotemporal datasets measuring 200 years of land development in the United States. *Earth System Science Data*, 13(1), 119–153. DOI: `10.5194/essd-13-119-2021`.
**Archivo local verificado:** `C:\ReposGitHub\UtilizacionSuelo\literature\Uhl_etal2021.pdf` (35 páginas PDF; páginas impresas 119–153, donde $\text{pág. impresa} = \text{pág. PDF} + 118$).

---

## 1. Motivación: por qué avanzar más allá de `BUI` (p. 120 / PDF p. 2)

- **Diagnóstico autocrítico sobre `BUI` (p. 120, col. 1):** Reconocen que las estimaciones retrospectivas volumétricas de superficie construida (`BUI` en [[01_Ficha_Leyk_Uhl_2018_HISDAC]]) son **menos exactas en áreas que han experimentado reemplazo sustancial de edificios o remodelaciones/ampliaciones**.
- **Nuevos estimadores (pp. 120–123 / PDF pp. 2–5, Sec. 2):** A partir de ~150 millones de registros georreferenciados en ZTRAX (excluyendo explícitamente la categoría `"vacant land"`, p. 123 Sec. 3.1), introducen tres representaciones distintas en celdas de $250 \times 250\text{ m}$ cada 5 años (1810–2015):
  1. **`BUPR` (*Built-Up Property Records*, Sec. 2.1, p. 121):** Conteo de registros legales de propiedad edificada (aproxima *unidades* inmobiliarias: viviendas, oficinas o departamentos en condominio).
  2. **`BUPL` (*Built-Up Property Locations*, Sec. 2.2, pp. 121–122):** Conteo de **ubicaciones físicas únicas** tras eliminar coordenadas duplicadas antes de agregar (aproxima *estructuras/sitios físicos*, abstrayendo el fraccionamiento en copropiedad; Fig. 2 en p. 123 ilustra su divergencia en el centro denso de Denver).
  3. **`BUA` (*Built-Up Area*, Sec. 2.3, pp. 122–123):** Superficie binaria ($1$ si `BUPR > 0`, $0$ en caso contrario), proxy de **suelo desarrollado** (*developed land*). Subrayan dos veces (p. 123 y p. 128) que **`BUA` es la representación menos afectada por el sesgo de supervivencia**, pues solo depende de la presencia de al menos un registro y no de cuántas unidades o cuántos $\text{m}^2$ existían antes de una remodelación o reemplazo.

---

## 2. Separación entre capas «contemporáneas» y series «retrospectivas fechadas» (p. 121 y p. 137)

- **Diseño dual (p. 121 / PDF p. 3, col. 1–2):**
  - **Series históricas (`1810–2015`):** Suman acumulativamente las tajadas quinquenales de registros que poseen atributo válido `built-year <= T` (p. 125, Sec. 3.1).
  - **Capas contemporáneas (`circa 2016`):** Resumen todos los registros/ubicaciones edificadas vigentes **con independencia de si tienen o no atributo `built-year`**, acompañadas de una máscara binaria `NBY` (*No-Built-Year*, Sec. 4.4.3, p. 137) que identifica celdas con edificación pero sin fecha.
- **Visualización de flujos de cambio mediante ventanas móviles (p. 150 / PDF p. 32, *Video supplement*):**
  - Para mostrar flujos de nuevas áreas desarrolladas ($\Delta \text{BUA}$), emplean **intervalos móviles de 30 años** con fines de visualización de tendencias de mediano plazo, manteniendo **estrictamente separada** esa diferencia móvil respecto de las series acumuladas de stock (`1810–T`).

---

## 3. Taxonomía tripartita del sesgo de supervivencia y reemplazo (p. 128 / PDF p. 10, Sec. 4.1)

En la Sección 4.1 (p. 128, col. 1–2), Uhl et al. formulan la descomposición analítica más relevante para nuestra discusión metodológica: el **sesgo de supervivencia o selección (*survivorship / selection bias*)** crece al retroceder en el tiempo y tiene **tres mecanismos distintos**:

1. **Mecanismo 1 — Demolición sin reemplazo (error de omisión puro):** Edificaciones que existieron en el pasado y fueron demolidas sin ser reemplazadas por una estructura contemporánea no figuran en el catastro actual.
2. **Mecanismo 2 — Reemplazo con sobrescritura de fecha (error de omisión pre-reemplazo):** Aunque en algunos casos `built-year` conserva el año de la primera estructura, pruebas empíricas muestran que puede registrar el **año del edificio de reemplazo**, dejando sin medir el tramo de vida previo a la reedificación.
3. **Mecanismo 3 — Cambio en la intensidad/composición entre la estructura original y la actual (error de comisión O de omisión):**
   - **Error de comisión retrospectiva:** Si un edificio multi-propietario (p. ej., condominio denso) conserva el `built-year` de una vivienda unifamiliar antigua a la que reemplazó o amplió, proyectar el conteo/volumen actual hacia atrás **sobreestima** la intensidad pasada.
   - **Error de omisión retrospectiva:** Si múltiples propiedades pequeñas antiguas fueron consolidadas y reemplazadas por una sola gran estructura de propietario único, se **subestima** el conteo pasado.

---

## 4. Hallazgos empíricos sobre completitud, continuo rural-urbano y escala espacial (pp. 128–136, Apéndices C–G)

1. **Completitud de `built-year` en el continuo rural-urbano (Sec. 4.1, p. 128, Fig. 6 en p. 129):**
   - La falta de año de construcción afecta sistemáticamente más a asentamientos rurales dispersos no incorporados (`RUCC 6–9`) que a centros urbanos consolidados (`RUCC 1`).
2. **Propiedades multi-registro y copropiedades (Sec. 4.2.1, p. 130 y Apéndice D, pp. 142–143):**
   - En EE. UU., el `10,5 %` de los registros comparten coordenada con otro registro (`3,3 %` de las ubicaciones físicas), concentrados en condominios residenciales/oficinas (`27,9 %` de las ubicaciones multi-registro, con rangos estrechos de año de construcción y alta superficie interior, Fig. D1) y propiedades de renta multifamiliar (`6,7 %`), más un residuo menor de *pseudo-locations* (imputaciones gruesas en zonas rurales/en desarrollo).
3. **Desfase geométrico punto-edificio y efecto curativo de agregar a `500–1.000 m` (Sec. 4.2.2, pp. 131–133 y Apéndice E, pp. 144–145):**
   - En barrios urbanos densos el centroide predial coincide con el edificio (Fig. 7a, p. 130), pero en zonas periurbanas y rurales de grandes lotes el centroide predial o el punto de dirección en el eje vial dista mucho de la estructura física (Fig. 7b–c, pp. 128–130).
   - Mediante un cubo multi-escala (`250 m`, `500 m`, `1.000 m`, `2.000 m`, Apéndice E Tabla E1 p. 145), demuestran que la proporción del desacuerdo espacial explicada meramente por ese desfase geométrico sube del `24 %` en condados urbanos (`RUCC 1`) al `53 %` en intermedios (`RUCC 5`) y al **`82 %` en condados rurales (`RUCC 9`)** (p. 133, Fig. 10c). Agregar a **$500\text{ m}$ o $1.000\text{ m}$ ($1 \times 1\text{ km}$)** corrige gran parte de ese sesgo posicional (p. 132).
4. **Trayectoria temporal de exactitud: alta precisión vs. caída logarítmica del *recall* (Sec. 4.2.3, p. 134, Fig. 10d–e; Sec. 4.3, pp. 134–136):**
   - La **precisión** se mantiene alta (>0,85–0,90) hasta principios del siglo XIX (lo que está fechado en el catastro existió realmente), mientras que el ***recall* (sensibilidad)** cae de forma casi logarítmica hacia atrás por omisiones y demoliciones, especialmente antes de 1900 y en condados de baja densidad.
   - `BUPL` (sitios físicos deduplicados) logra correlaciones más altas y pendientes más cercanas a `1,0` contra conteos reales de edificios que `BUPR` (unidades legales), especialmente en centros densos con edificios multifamiliares (p. 136).
5. **Omisión de edificios públicos (Apéndice C, p. 141, Fig. C1):**
   - Cruzando ZTRAX contra USGS, HUD y OpenStreetMap, estiman que la exclusión de edificios y viviendas públicas genera una subestimación menor al **5 %** en la gran mayoría de los condados, subsanable a escala local con capas auxiliares.

Relacionadas: [[00_Indice_HISDAC_y_Decisiones_IP]] · [[01_Ficha_Leyk_Uhl_2018_HISDAC]] · [[03_Unidades_Copropiedad_y_Continuo_Urbano_Rural]] · [[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]].
