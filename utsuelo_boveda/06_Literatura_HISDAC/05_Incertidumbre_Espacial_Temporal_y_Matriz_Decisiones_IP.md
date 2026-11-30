---
id: LIT-005
tipo: matriz_decisiones
estado_trabajo: borrador
acuerdo_equipo: no_consultado
autor_nota: asistente
fuentes_locales:
  - "literature/LeykUhl2018.pdf"
  - "literature/Uhl_etal2021.pdf"
  - "[[Documento de trabajo - Fuente inicial]]"
actualizado: 2026-11-27
---

# Incertidumbre Espacial/Temporal y Matriz de Decisiones para el IP

> **Propósito:** (1) Transferir las herramientas de incertidumbre espacial y temporal de HISDAC-US al problema de los cuadrantes de $1 \times 1\text{ km}$ (Figuras 9–11 del documento base) y de los registros incompletos del SII; y (2) consolidar una **Matriz Ejecutiva de 6 Decisiones Metodológicas Abiertas** lista para presentar y acordar con el Investigador Principal (IP).

---

## 1. Solución en la literatura al «error geométrico sin polígonos» de la Sección IV (p. 15)

En la página 15 de [[Documento de trabajo - Fuente inicial]], los autores señalan sobre las Figuras 9, 10 y 11:
> *"Dado que los predios están geolocalizados, es posible luego realizar desagregaciones del FUN y SUN a nivel local aunque con error geométrico dada la ausencia de los polígonos respectivos. Provisionalmente se han construido cuadrantes de 1*1 kilómetro (100 hectáreas)..."*

Ambos artículos de nuestra carpeta `literature/` respaldan y permiten formalizar exactamente esa decisión:

1. **Justificación empírica del tamaño de celda $1 \times 1\text{ km}$ (`1.000 m`) en Uhl et al. (2021, pp. 132–133 y Apéndice E, pp. 144–145):**
   - Al comparar puntos geocodificados sin polígonos contra huellas reales de edificios a resoluciones de $250\text{ m}$, $500\text{ m}$, $1.000\text{ m}$ y $2.000\text{ m}$, demuestran que el desfase entre el punto geocodificado (dirección vial o centroide) y la estructura explica hasta el `53 %`–`82 %` del error aparente en áreas intermedias y rurales a $250\text{ m}$, y que **agregar a $1.000\text{ m}$ ($1 \times 1\text{ km}$) absorbe la mayor parte del desfase posicional**, elevando drásticamente la exactitud sin requerir polígonos prediales.
2. **Cuantificación analítica del error geométrico por celda sin polígonos (`IPU`/`OPU` en Leyk & Uhl, 2018, p. 6, Fig. 2i):**
   - Conociendo únicamente el punto geocodificado $(x_i, y_i)$ y la superficie predial $A_i$ (`col 15` del SII), el radio del círculo circunscrito a un predio cuadrado de área $A_i$ es $r_i = \sqrt{A_i / 2}$.
   - Si la distancia del punto al borde más cercano del cuadrante de $1 \times 1\text{ km}$ supera $r_i$ ($\text{dist}_{\min,i} \ge r_i$), el predio está contenido con alta certeza dentro del cuadrante (`IPU_i = 0`); si $r_i > \text{dist}_{\min,i}$ (p. ej., grandes predios industriales/logísticos $>10\text{ ha}$ de la Figura 11), `IPU_i` mide qué cuadrantes tienen riesgo de desborde entre celdas vecinas.

---

## 2. Capas de incertidumbre catastral transferibles al SII (`TMiss`, `GeoMiss`, `AMiss`)

Siguiendo a Leyk & Uhl (2018, pp. 5–8) y Uhl et al. (2021, pp. 128, 137, 141), el proyecto puede reportar un cuadro estándar de **completitud e incertidumbre catastral SII** por comuna y cuadrante:
- **`TMiss_SII` (Incompletitud temporal):** Líneas con `año = 0000` (`50.273` líneas en RM, pavimentos/piscinas de nota 18 p. 5) + predios no eriazos sin ninguna línea fechada (`6.763,6 ha` en RM, nota 19 p. 6) + chequeo de concentración anómala en años redondos (*dummy built-years*, Leyk & Uhl, 2018, p. 7).
- **`GeoMiss_SII` (Incompletitud espacial):** Proporción comunal de roles no geocodificados o localizados solo por ajuste grueso (formalizando y auditando la Tabla 1 de p. 6 del documento base, cuya suma presenta actualmente una diferencia de `36.963` registros documentada en [[F02_Formalizacion_SUN-FUN]]).

---

## 3. Matriz Ejecutiva de 6 Decisiones Metodológicas Abiertas para el IP

> **Instrucción de gobernanza ([[02 - Roles y decisiones]]):** Ninguna de las opciones siguientes se da por aprobada. La tabla está diseñada para recorrerla con el IP, registrar su posición y la del investigador usuario, y documentar el acuerdo resultante en [[06 - Registro de decisiones y pendientes]].

| ID | Asunto metodológico | Fundamento en `LeykUhl2018` / `Uhl_etal2021` y datos SII | Opciones abiertas para decidir en equipo | Posición Usuario / IP |
| :---: | :--- | :--- | :--- | :--- |
| **D1** | **Tratamiento de copropiedades (`cols 9–14` SII)** | `BUPL` (sitios físicos deduplicados) supera a `BUPR` (unidades legales) en zonas densas (Uhl et al., 2021, pp. 121, 136). En SII, los deptos tienen `área = 0` y apuntan a `Rol Bien Común` (`9xxxx`). | **D1-A:** Consolidar todas las líneas sobre el paño matriz `9xxxx` (`BUPL-predial`).<br>**D1-B:** Prorratear terreno común a cada rol individual (`BUPR`) resolviendo los `10.259` roles con terreno propio y bien común simultáneo. | *Pendiente de consulta* |
| **D2** | **Regímenes de ajuste por umbral FAR ($\kappa$)** | Grandes lotes en el continuo urbano-rural sobreestiman el suelo edificado sin restricción de tamaño/intensidad (Leyk & Uhl, 2018, p. 9). En predios de 1 sola línea (`56 %` de unidades RM), $\kappa$ actúa todo-o-nada. | **D2-A:** Reportar siempre en paralelo **(a) $\kappa=0$, (b) $\kappa=0{,}01$ y (c) $\kappa=0{,}05$** en todas las tablas/figuras.<br>**D2-B:** Fijar $\kappa=0{,}01$ como serie principal armonizada y dejar $\kappa \in \{0, 0{,}05\}$ como bandas de sensibilidad. | *Usuario prefiere evaluar a, b y c; pendiente acuerdo con IP* |
| **D3** | **Contabilidad de predios excluidos por $\kappa$ en $LN = LU + LA$** | Exclusión explícita de `"vacant land"` vs. predios con estructuras de muy baja densidad en el continuo rural-urbano (Uhl et al., 2021, pp. 123, 126). | **D3-A:** Mantener fijo el potencial no agrícola $LN$ y reclasificar predios con $0 < \text{FAR}_i < \kappa$ dentro de $LA(\kappa)$ como *suelo subutilizado disponible* (nota 10, p. 3).<br>**D3-B:** Excluirlos también del denominador elegible $LN(\kappa)$. | *Pendiente de consulta* |
| **D4** | **Inicialización $SUN_{t_0}$ bajo Avenida 4 ($y_i^{\min}$ vs. $a_{i\ell}$)** | Tensión entre presencia desde el primer año (`FBUY`/`BUA`, menos sensible a reemplazos, Uhl et al., 2021, p. 128) e intensidad acumulada (`BUI`). Difieren solo en el `27,5 %` de predios multi-año. | **D4-A:** $SUN_t^{\mathrm{prop}}$ como serie principal ($\Delta SUN_t = FUN_t$) + $R_{t_0}^{\mathrm{intra}} = SUN_{t_0}^{\mathrm{prim}} - SUN_{t_0}^{\mathrm{prop}}$ como subutilización intra-predial activada después.<br>**D4-B:** $SUN_t^{\mathrm{prim}}$ ($y_i^{\min}$) como stock extensivo de suelo y líneas posteriores como densificación intensiva. | *Usuario inclinado a Avenida 4; sub-opción A vs B pendiente con IP* |
| **D5** | **Reconciliación entre Stock ($SUN_t$) y Ventana Móvil ($FAC_t^{W}$)** | HISDAC-US separa stocks acumulados (`1810–T`, p. 125) de diferencias en ventanas móviles de 30 años para visualizar cambio (p. 150), y separa capa contemporánea sin fecha (`NBY`, p. 121). | **D5-A:** Separar notacionalmente $SUN_t^{\mathrm{obs}}$ (Tabla 3) de $FAC_t^{40}$ (Figuras 5–6, renombrado *Flujo Acumulado de 40 años* según nota 15 p. 5) + reportar por separado las `6.764 ha` sin fecha (`NBY`).<br>**D5-B:** Reemplazar Figuras 5–6 por $SUN_t$ inicializado en $t_0 \in \{1940, 1946, 1980\}$ y pasar $FAC_t^{40}$ a apéndice. | *Pendiente de consulta* |
| **D6** | **Cuadrantes $1 \times 1\text{ km}$ y métricas de incertidumbre espacial/temporal** | Agregación a $1.000\text{ m}$ mitiga hasta `82 %` del error de offset punto-estructura (Uhl et al., 2021, p. 133); `IPU` por círculo circunscrito a $A_i$ mide desborde en predios grandes (Leyk & Uhl, 2018, p. 6). | **D6-A:** Fundamentar formalmente los cuadrantes de $1 \times 1\text{ km}$ con Uhl et al. (2021) y añadir capa `IPU` + tabla `TMiss`/`GeoMiss` cuando llegue la base geocodificada.<br>**D6-B:** Mantener cuadrantes solo como ilustración descriptiva sin capa `IPU` en esta versión. | *Pendiente de recepción de geocodificación y consulta con IP* |

Relacionadas: [[00_Indice_HISDAC_y_Decisiones_IP]] · [[01_Ficha_Leyk_Uhl_2018_HISDAC]] · [[02_Ficha_Uhl_etal_2021_Evolucion_200_Anios]] · [[03_Unidades_Copropiedad_y_Continuo_Urbano_Rural]] · [[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]] · [[06 - Registro de decisiones y pendientes]].
