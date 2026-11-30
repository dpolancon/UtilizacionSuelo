---
id: LIT-001
tipo: fuente
estado_trabajo: borrador
acuerdo_equipo: no_consultado
autor_nota: asistente
fuentes_locales:
  - "literature/LeykUhl2018.pdf"
actualizado: 2026-11-27
---

# Ficha de Fuente · Leyk & Uhl (2018) — *HISDAC-US*

**Referencia completa:** Leyk, S., & Uhl, J. H. (2018). HISDAC-US, historical settlement data compilation for the conterminous United States over 200 years. *Scientific Data*, 5, 180175. DOI: `10.1038/sdata.2018.175`.
**Archivo local verificado:** `C:\ReposGitHub\UtilizacionSuelo\literature\LeykUhl2018.pdf` (14 páginas PDF; numeración impresa idéntica a página PDF 1–14).

---

## 1. Propósito y justificación frente a sensores remotos (pp. 1–2)

- **Procedencia y verificación (PDF pp. 1–2):** Los autores señalan que los productos globales derivados de teledetección satelital (NLCD, GHSL, GUF, GRUMP) solo cubren desde la década de 1970 y sufren **baja exactitud de clasificación en entornos rurales y periurbanos** (p. 2), perdiendo asentamientos dispersos y transiciones urbano-rurales tempranas.
- **Solución propuesta (PDF p. 2):** Explotar registros catastrales y de tasación fiscal reunidos en ZTRAX (>374 millones de registros; ~150 millones de registros prediales en 52 bases estatales, pp. 2–3) para reconstruir retrospectivamente el asentamiento humano entre **1810 y 2015** con resolución espacial de **$250 \times 250\text{ m}$** ($6{,}25\text{ ha}$, alineada a GHSL) y resolución temporal **semidecadal (5 años)**.

---

## 2. Los dos productos principales: `BUI` y `FBUY` (pp. 3–5, Tabla 1 en p. 8)

1. **`BUI` (*Built-Up Intensity*, PDF p. 5 y Tabla 1 p. 8):**
   - Para cada corte quinquenal $T \in [1810, 2015]$, seleccionan acumulativamente todos los registros con `built-year <= T` y superficie construida válida, sumando el **área interior bruta construida ($\text{m}^2$)** dentro de cada celda de $250 \times 250\text{ m}$.
   - **Por qué descartan contar registros en 2018 (PDF p. 5):** Explican explícitamente que no usaron el conteo de registros porque un registro puede representar tanto una vivienda unifamiliar como un gran edificio de varios pisos según el régimen de propiedad; la superficie construida bruta refleja de forma más objetiva el tamaño de la edificación.
2. **`FBUY` (*First Built-Up Year*, PDF p. 5, Tabla 1 p. 8 y p. 12):**
   - Capa compuesta donde cada celda de $250\text{ m}$ recibe el **año de construcción más antiguo registrado** entre todos los puntos ubicados dentro de la celda (*earliest built-up development in a given pixel*, p. 5).
   - Permite derivar máscaras binarias acumuladas de presencia edificada vs. no edificada en cualquier año $T$.
   - **Convención para estructuras sin año (PDF p. 12, *Dataset 2*):** Asignan el valor `1` a las celdas que contienen estructuras construidas **únicamente sin registro de año de construcción**, separando así presencia física contemporánea de fechamiento histórico.

---

## 3. Advertencia crítica sobre el uso directo de predios en zonas rurales (p. 9)

- **Hallazgo textual verificado (PDF p. 9, sección *Validation data*):**
  - Reconocen que los datos prediales permiten crear instantáneas anuales de suelo parcelado edificado (*built-up parceled land*), pero advierten dos dificultades estructurales:
    1. Inconsistencias de atributos entre jurisdicciones.
    2. **Gran variación en el tamaño de los predios a lo largo de trayectorias urbano-rurales:** en áreas rurales los predios tienen grandes extensiones y *"se espera que sobreestimen drásticamente el suelo edificado si permanecen sin refinar"* (p. 9; remiten también a un enfoque de restricción de tamaño predial en Leyk et al., 2014, ref. 24).
- **Conexión directa con nuestro proyecto:** Esta observación en la fuente primaria respalda directamente la necesidad de los filtros por [[FAR]] ($\kappa \in \{0{,}01,\; 0{,}05\}$) en el documento base (p. 6) y la importancia de analizar su efecto sobre el continuo urbano-rural no agrícola (véase [[03_Unidades_Copropiedad_y_Continuo_Urbano_Rural]]).

---

## 4. Taxonomía de incertidumbres y fórmulas geométricas sin polígonos (pp. 5–7)

Leyk & Uhl exigen acompañar las series históricas con tres familias de capas de incertidumbre:

### 4.1 Incertidumbre espacial sin polígonos prediales (`GeoMiss`, `IPU`, `OPU`, `OPPU`, pp. 5–7)
- **`GeoMiss` (PDF p. 5):** Conteo comunal/condal de registros sin coordenadas válidas o con coordenadas duplicadas/imputadas.
- **Incertidumbre posicional por punto sin polígono (PDF p. 6, Fig. 2i):** Como ZTRAX entrega puntos aproximados (geocodificación de direcciones reposicionadas en el predio, no polígonos), aproximan la forma del predio mediante un cuadrado de área igual a la superficie predial $A_i$ y trazan su **círculo circunscrito** centrado en el punto geocodificado.
  - Si el círculo cabe íntegramente dentro de la celda de grilla (`res` = tamaño de celda), la incertidumbre posicional interna es cero (`IPU = 0`, certeza de pertenencia a la celda).
  - Si el círculo corta el borde de la celda (o falta el área predial), calculan:
    $$\text{IPU\_BUI}_i = 1 - \frac{\text{dist}_{\min,i}}{0{,}5 \cdot \text{res}}$$
    junto con la incertidumbre externa de puntos vecinos que podrían caer dentro de la celda (`OPU_BUI`, en 8 direcciones) y su promedio `OPPU = (IPU + OPU)/2` (PDF p. 6).
  - Para `FBUY`, antes de calcular `IPU_FBUY`/`OPU_FBUY`, **disuelven los puntos con idéntica coordenada y dirección** (que indican edificios multi-unidad/multipiso en copropiedad, PDF pp. 6–7).

### 4.2 Incertidumbre temporal (`TMiss`, `TPixMiss`, *dummy built-years* y demoliciones, p. 7)
- **`TMiss` y `TPixMiss` (PDF p. 7):** Conteo por condado y por celda de registros sin atributo `built-year`.
- **Años *dummy* imputados (PDF p. 7):** Detectan concentraciones anómalas en un mismo año de construcción usadas por tasadores para imputar fechas faltantes; al identificarlas, las reclasifican como `built-year` faltante (p. 7; en validación p. 10 muestran que reducen el acuerdo antes de 1875).
- **Sobrescritura por demolición (PDF p. 7, párrafo final de *Temporal uncertainty*):** Señalan expresamente que existe incertidumbre sobre la exactitud de `built-year` porque **puede referirse a la primera estructura establecida en el predio o a una estructura construida después de que la primera fue demolida**, heredada de las prácticas de mantención catastral.

### 4.3 Incertidumbre temática (`LUMiss`, `AMiss`, `APixMiss`, p. 7)
- Conteo de registros sin clasificación de uso de suelo (`LUMiss`) y de registros con estructura pero sin superficie construida válida (`AMiss` y serie temporal `APixMiss`), que subestiman `BUI`.

---

## 5. Validación técnica: relación entre área construida (`BUI`) y huella en planta (`BUI_ref`) (pp. 10–12)

- **FBUY (PDF pp. 10–11, Fig. 3a–b):** Alta precisión (bajos falsos positivos) incluso en períodos tempranos; acuerdo global $>0{,}7$ desde 1875 en resolución de $250\text{ m}$, que mejora sustancialmente al agregar espacialmente a $750\text{ m}$ y $1.250\text{ m}$.
- **BUI vs. huella de edificación LiDAR/aérea (PDF pp. 10–11, Fig. 3c–d):** La pendiente de regresión de huella (`BUI_ref`) sobre superficie interior (`BUI`) es cercana a `1,0` en edificios de un piso y cae desde el siglo XIX hasta estabilizarse en torno a `~0,4` a partir de 1900 por la difusión de edificios en altura (relación empírica directa con la identidad $\text{FAR}_i = \text{COS}_i \cdot \bar{n}_i$ documentada en [[FAR]]).

Relacionadas: [[00_Indice_HISDAC_y_Decisiones_IP]] · [[02_Ficha_Uhl_etal_2021_Evolucion_200_Anios]] · [[FAR]] · [[SUN y FUN]].
