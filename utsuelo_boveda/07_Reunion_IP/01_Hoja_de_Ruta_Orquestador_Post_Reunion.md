---
id: RIP-001
tipo: hoja_de_ruta
tags:
  - academic-pipeline
  - orquestador
  - hoja-de-ruta
  - reunion-IP
estado_trabajo: estable_para_reunion
acuerdo_equipo: no_consultado
autor_nota: asistente
actualizado: 2026-11-27
---

# Hoja de Ruta del Orquestador (`/academic-pipeline`) · Engarce de Decisiones y Tareas Hacia Adelante

> [!info] Rol de esta nota
> Conecta todo el trabajo ya ejecutado bajo el orquestador `/academic-pipeline` (`ARS_PASSPORT_RESET=1`, `ARS_CLAIM_AUDIT=1`, registrado en `passports/material_passport.yaml`) con las **tareas técnicas, formales y de redacción que se desprenden condicional y directamente de lo que se acuerde hoy con el IP** en [[00_Interfaz_Reunion_IP]].

---

## 1. Estado consolidado antes de la reunión (qué ya está resuelto y verificado)

| Bloque ejecutado | Estado | Artefactos verificados en el repositorio |
| :--- | :---: | :--- |
| **1. Gobernanza y formalización piloto (`F01`–`F02`, `FAR`)** | Completado | Carpeta `00_Gobernanza/`, [[FAR]], [[F01_Formalizacion_SUN-FUN]], [[F02_Formalizacion_SUN-FUN]], [[Predio_vs_Lineas]]. |
| **2. Auditoría documental y empírica del Diccionario SII `BRORGA2441` (`2026_2`)** | Completado | `passports/stage1_scoping_brief.md` (54 códigos SII RM = 52 comunas; 36 códigos SII GS = 34 comunas; vínculo copropiedad `9xxxx`; unidades agrícolas con 2 decimales implícitos en ha). |
| **3. Pipeline empírico SII `2026_2` y réplica actualizada (1940–2025)** | Completado | `scripts/run_sii_2026_2_empirical.py`, `scripts/plot_sii_2026_2_figures.py`, `outputs/summary_sii_2026_2.json`, 4 tablas CSV en `outputs/tables/` y 7 figuras en `outputs/figures/`. |
| **4. Investigación en corpus cerrado local (`LeykUhl2018` + `Uhl_etal2021`) y crítica de Avenida 4** | Completado | Carpeta `06_Literatura_HISDAC/` ([[00_Indice_HISDAC_y_Decisiones_IP]] a [[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]], 0 consultas a internet). |
| **5. Interfaz de deliberación con el IP (`D1`–`D8`)** | Listo para reunión | [[00_Interfaz_Reunion_IP]] y pizarra visual [[Tablero_Visual_Decisiones_IP.canvas]]. |

---

## 2. Matriz de Engarce: Cómo cada decisión con el IP gatilla tareas hacia adelante

| Decisión en [[00_Interfaz_Reunion_IP]] | Si se elige Opción A | Si se elige Opción B / C | Impacto en Código, Bóveda y Diapositivas |
| :--- | :--- | :--- | :--- |
| **D1 (Filtro predial y carácter global)** | Cerrar sección de filtrado en [[F02_Formalizacion_SUN-FUN]] con nota al pie de equivalencia condicional y frase explícita sobre filtro global 2026. | Mantener doble notación o anexar serie con filtro FAR anual acumulado (`FUN_dynFAR` ya calculado en `series_anuales_1940_2025.csv`). | **Bajo costo computacional** (ambas series ya están calculadas en `outputs/tables/`). |
| **D2 (Copropiedades `9xxxx`)** | Congelar regla `BUPL-predial` actual en `run_sii_2026_2_empirical.py` y documentarla en `03_Datos_y_metodos/SUN y FUN.md`. | Añadir subrutina de prorrateo a los `10.259` roles mixtos (`área > 0` + `BC1`) y re-ejecutar tabulados RM/GS (~3 min). | Define el conteo exacto de «predios analizados» reportado en metodología. |
| **D3 (Terna $\kappa \in \{0, 0{,}01, 0{,}05\}$)** | Generar todas las tablas resumen con las 3 columnas en paralelo y explicitar el efecto todo-o-nada sobre el `56 %` de predios de 1 sola línea. | Fijar $\kappa=0{,}01$ en figuras principales de diapositivas y dejar $\kappa \in \{0, 0{,}05\}$ en tablas comparativas / apéndice Beamer. | Elimina la inconsistencia actual entre Tabla 2 ($\kappa=0$) y Figura 5 / Tabla 3 ($\kappa=0{,}01$). |
| **D4 (Predios subutilizados en $LN$)** | Formalizar la partición tripartita $LN = LU(\kappa) + LS(\kappa) + LV_W$ con denominador fijo $LN$ en `F03`. | Parametrizar el denominador como $LN(\kappa) = LN - LS(\kappa)$ (o reportar ambas tasas $u_t$ en `F03`). | Ancla la interpretación económica de escasez/potencial de suelo en las diapositivas. |
| **D5 (Avenida 4 e inicialización $SUN_{t_0}$)** | Redactar `F03` con $SUN_t^{\mathrm{prop}}$ como stock central y $R_{t_0}^{\mathrm{intra}} = SUN_{t_0}^{\mathrm{prim}} - SUN_{t_0}^{\mathrm{prop}}$ como subutilización intra-predial revelada. | Redactar `F03` presentando el intervalo formal $[SUN_t^{\mathrm{prop}},\, SUN_t^{\mathrm{prim}}]$ (D5-B) o separando stock extensivo $SUN_t^{\mathrm{prim}}$ y flujo intensivo $\Delta\text{FAR}$ (D5-C). | **Núcleo teórico-formal** de `F03` y del bloque central de las diapositivas Beamer. |
| **D6 ($SUN_t$ vs. $FAC_t^{40}$ y «neto»)** | Conservar Figuras 5–6 rebautizadas como $FAC_t^{40}$ (*renovación + expansión de 40 años*) junto al panel de $SUN_t^{\mathrm{obs}}$, separando «neto» (BNUP) y «efectivo» ($\Phi_t$). | Sustituir Figuras 5–6 por $SUN_t$ en $t_0 \in \{1940, 1946, 1980\}$ y pasar $FAC_t^{40}$ y $\theta_t^{40}$ a lámina de diagnóstico metodológico. | Resuelve la tensión central entre Sección III y Sección IV (Tabla 3) del *working paper*. |
| **D7 (Geocodificación, Tabla 1 y `1×1 km`)** | Si el IP confirma entrega de coordenadas y catastro 2018: programar módulo espacial `predio neto → grilla 1×1 km` + índice `IPU` (Leyk & Uhl, 2018, p. 6). | Si aún no están disponibles: mantener Gráficos 2a–2b y Figuras 9–11 etiquetados como `[DEPENDENCIA EXTERNA]` y presentar el diseño formal `IPU` como hoja de ruta. | Previene cualquier fabricación de datos y blinda el paso por Etapa 2.5 (`INTEGRITY`). |
| **D8 (Formato de presentación y alcance)** | Calibrar reloj, audiencia y estructura de `econ-slides` (*Working Session* de 35–45 min vs. seminario de 20 min) y acotar el Documento Guía de Reformulación. | Si se acuerda editar también una versión `v2` del manuscrito, activar modo `revision` en Etapa 4 tras validar las diapositivas. | Define el entregable final de las Etapas 2 a 6. |

---

## 3. Secuencia de Sesiones Posteriores a la Reunión (`ARS_PASSPORT_RESET=1`)

1. **Sesión 2 (Inmediata post-reunión — Volcado de Acuerdos y Cierre de `F03`):**
   - Registrar acuerdos y posiciones atribuidas en [[06 - Registro de decisiones y pendientes]] (siguiendo el protocolo post-reunión de [[04 - Ciclo de trabajo y versiones]]).
   - Redactar `04_Formalizacion/F03_Inicializacion_y_Stock_Inicial.md` integrando la decisión `D4`–`D6`, actualizar el estado de [[F01_Formalizacion_SUN-FUN]], [[F02_Formalizacion_SUN-FUN]] y [[FAR]], y dejar cerrada la nota de avenidas futuras en [[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]].
   - Ajustar y congelar los scripts y figuras definitivas en `scripts/` y `outputs/` según `D1`–`D7`.
2. **Sesión 3 (Etapa 2 + Etapa 2.5 `/academic-pipeline`):**
   - Elaborar el **Documento Guía de Reformulación Teórico-Metodológica** (`academic-paper` modo `plan`/`outline` + `econ-write`), mapeando página por página qué se mantiene de [[Documento de trabajo - Fuente inicial]] y qué ecuaciones, definiciones y figuras se actualizan.
   - Ejecutar **Etapa 2.5 (`integrity_verification_agent` + Checklist de 7 Modos de Falla IA)**: verificación 100 % bloqueante de citas, códigos SII, cifras empíricas y supuestos.
3. **Sesión 4 (Etapas 3, 4 y 4.5 — *Stress-Test* Crítico y Auditoría de Afirmaciones):**
   - Ejecutar `academic-paper-reviewer` (evaluación metodológica + *Devil's Advocate*) sobre la guía de reformulación para anticipar objeciones antes de la presentación de diciembre, refinar argumentos y pasar la compuerta **Etapa 4.5 (`FINAL INTEGRITY` + `ARS_CLAIM_AUDIT=1`)**.
4. **Sesión 5 (Etapas 5 y 6 — Diapositivas LaTeX/Beamer y Cierre):**
   - Compilar en aislamiento (`latex-compilation` + `econ-slides`, ruta *Working Session*) el mazo de diapositivas en español con etiquetas epistemológicas `[SOURCE]`, `[PROJECT ADAPTATION]` y `[TO BE DERIVED]`, más guion del presentador y reporte final **Etapa 6 (`PROCESS SUMMARY`)**.

Relacionadas: [[00_Interfaz_Reunion_IP]] · [[06 - Registro de decisiones y pendientes]] · [[05 - Hitos y dependencias]] · [[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]].
