---
id: RIP-000
tipo: interfaz_reunion
tags:
  - reunion-IP
  - decisiones-abiertas
  - gobernanza
  - formalizacion
estado_trabajo: acuerdos_cerrados_S02
acuerdo_equipo: acordado_con_IP
autor_nota: asistente
actualizado: 2026-11-29
---

# Mesa de Decisiones con el IP · Interfaz de Navegación en Reunión

> [!abstract] Cómo usar esta interfaz hoy en la tarde en Obsidian
> - **Vista rápida sin salir de esta pantalla:** Pasa el cursor sobre cualquier enlace `[[...]]` (*Page Preview* está activo en esta bóveda) para previsualizar fórmulas, citas de PDF y tablas sin perder el hilo de la conversación.
> - **Vista de pizarra visual:** Abre en paralelo [[Tablero_Visual_Decisiones_IP.canvas]] para recorrer visualmente el mapa completo desde el documento base hasta las etapas siguientes del proyecto.
> - **Registro en vivo:** Marca las casillas `- [ ]` de la opción acordada con el IP y anota matices en el campo `Acuerdo / Observación IP:` de cada bloque. Al terminar la reunión, el orquestador volcará estos acuerdos en [[06 - Registro de decisiones y pendientes]] y disparará las tareas encadenadas en [[01_Hoja_de_Ruta_Orquestador_Post_Reunion]].

---

## 0. Guion de recorrido rápido (25–35 minutos sugeridos)

1. **Contexto y hallazgos empíricos base (5 min):** Qué encontramos al cruzar [[Documento de trabajo - Fuente inicial]] con el Catastro SII `2026_2` (`3,73 M` roles RM; reconciliación exacta entre Tabla 2 con $\kappa=0$, Figura 5 con ventana $W=40, \kappa=0{,}01$ y Tabla 3 con stock completo $\kappa=0{,}01$).
2. **Contraste internacional HISDAC-US ↔ Avenida 4 (8 min):** Abrir [[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]] (complementariedades, límites y las 3 contradicciones fructíferas con Leyk & Uhl, 2018 y Uhl et al., 2021).
3. **Resolución o acotación de las 8 decisiones abiertas `D1`–`D8` (15–20 min):** Recorrer los tres bloques siguientes.
4. **Cierre de próximos pasos y diapositivas (3 min):** Ver tareas gatilladas automáticamente en [[01_Hoja_de_Ruta_Orquestador_Post_Reunion]].

---

## Bloque I · Unidad de Análisis, Copropiedad y Continuo No Agrícola ($\kappa$)

### D1 · Unidad de filtrado FAR (predio vs. línea) y carácter global del filtro
- **Notas de respaldo:** [[Predio_vs_Lineas]] · [[FAR]] · [[F02_Formalizacion_SUN-FUN]]
- **Diagnóstico:** Bajo asignación proporcional $a_{i\ell} = A_i b_{i\ell}/B_i$, el FAR por línea es idéntico al FAR predial ($b_{i\ell}/a_{i\ell} \equiv B_i/A_i$). Además, el filtro se evalúa sobre el catastro vigente ($\text{FAR}_i(2026) \ge \kappa$, filtro global que fija un universo constante $\mathcal{P}_\kappa$ para toda la serie; empíricamente en SII 2026-2 difiere en $<3\%$ respecto de un filtro anual acumulado).
- **Opciones a decidir:**
  - [x] **D1-A (Recomendada en bóveda):** Formular $\mathcal{P}_\kappa = \{i \in \mathcal{P}: B_i/A_i \ge \kappa\}$ a **nivel predial**, declarando en nota al pie su equivalencia algebraica condicional con el texto literal de p. 6 («líneas») y explicitando que es un filtro global sobre el catastro de corte.
  - [x] **D1-B:** Mantener la formulación literal por línea en el texto principal.
  - [ ] **D1-C:** Añadir como prueba de robustez en apéndice el filtro FAR evaluado en la primera línea o año a año.
- **Acuerdo / Observación IP:** `Confirmado en S02: jerarquía de dos niveles articulando D1-A (filtro predial formal B_i/A_i >= kappa sobre catastro de corte) y D1-B (identidad algebraica b_{il}/a_{il} = B_i/A_i respecto al texto original). D1-C queda estacionado potencialmente para robustez futura (ingreso del predio al universo en el año t* en que la sumatoria de líneas supera kappa).`

---

### D2 · Consolidación de copropiedades (`Rol Bien Común` `9xxxx` ↔ `BUPL` vs. `BUPR`)
- **Notas de respaldo:** [[03_Unidades_Copropiedad_y_Continuo_Urbano_Rural]] · [[02_Ficha_Uhl_etal_2021_Evolucion_200_Anios]]
- **Diagnóstico:** En `BRORGA2441N`, los departamentos/oficinas en copropiedad registran `superficie_terreno = 0` y apuntan en `cols 9–14` a manzanas `9xxxx` con el terreno común $A_{\text{BC}}$, mientras las líneas construidas están en los roles individuales en `BRORGA2441NL` (además existen `10.259` roles en RM con terreno propio $>0$ y vínculo simultáneo a bien común, sumando `1.213,6 ha`). Uhl et al. (2021, pp. 121, 136) muestran que consolidar al sitio físico (`BUPL`) supera al conteo de unidades legales (`BUPR`).
- **Opciones a decidir:**
  - [x] **D2-A (Implementada en corrida 2026-2):** Consolidar todas las líneas de unidades con `área = 0` sobre su paño matriz `9xxxx` (`BUPL-predial`), calculando un único $\text{FAR}_{\text{BC}}$ del condominio/edificio.
  - [ ] **D2-B:** Prorratear la cuota de terreno común $A_{\text{BC}}$ hacia cada rol individual (incluyendo regla explícita para los `10.259` roles mixtos con terreno individual + común, p. ej., condominios horizontales).
- **Acuerdo / Observación IP:** `La opción D2-A se justifica porque D2-B puede acarrear doble contabilidad`

---

### D3 · Uso de la terna $\kappa \in \{0,\; 0{,}01,\; 0{,}05\}$ y efecto en predios de una sola línea
- **Notas de respaldo:** [[FAR]] · [[03_Unidades_Copropiedad_y_Continuo_Urbano_Rural]] · [[01_Ficha_Leyk_Uhl_2018_HISDAC]]
- **Diagnóstico:** Nuestro dominio es el **universo no agrícola completo** a lo largo del continuo urbano-extensión-rural (sin confundir rural con agrícola). En la RM, el **56,0 %** de las unidades activas (`34,1 %` del área) tiene **una sola línea de construcción**, donde la asignación proporcional asigna siempre el 100 % del lote y $\kappa$ actúa todo-o-nada (de hecho, el `86,7 %` de los predios excluidos por $\kappa=0{,}01$ y el `72,9 %` en $\kappa=0{,}05$ son de una sola línea). Hoy el documento base usa $\kappa=0$ en Tabla 2 y $\kappa=0{,}01$ en Figura 5 y Tabla 3 sin avisar el cambio.
- **Opciones a decidir:**
  - [ ] **D3-A (Preferencia preliminar usuario):** Trabajar y reportar sistemáticamente en paralelo las tres especificaciones **(a) sin ajuste ($\kappa=0$), (b) $\kappa=0{,}01$ y (c) $\kappa=0{,}05$**, eliminando cambios silenciosos entre tablas.
  - [x] **D3-B:** Fijar una especificación central (p. ej., $\kappa=0{,}01$) en las figuras principales de texto/diapositivas y mostrar $\kappa=0$ y $\kappa=0{,}05$ como bandas de sensibilidad en todas las tablas resumen.
- **Acuerdo / Observación IP:** `Acordado D3-B (confirmado en debrief S02): fijar kappa = 0,01 como especificación central en figuras principales y reportar kappa = 0 y kappa = 0,05 como bandas de sensibilidad en todas las tablas resumen.`

---

### D4 · Contabilidad de los predios excluidos por $\kappa$ dentro de $LN_t = LU_t + LA_t$
- **Notas de respaldo:** [[F01_Formalizacion_SUN-FUN]] · [[Utilizacion del suelo]] · [[03_Unidades_Copropiedad_y_Continuo_Urbano_Rural]]
- **Diagnóstico:** En RM (`2026_2`), el filtro $\kappa=0{,}01$ excluye `4.275` predios (`9.985 ha`) y $\kappa=0{,}05$ excluye `42.444` predios (`27.764 ha`), frente a `31.178 ha` de sitios eriazos (`W`). Al normalizar el stock inicial y actual sobre el potencial de suelo no agrícola ($u_t = SUN_t / \bar{L}$):
- **Opciones a decidir:**
  - [x] **D4-A (Conservación contable $LN$ fijo):** Mantener invariante el suelo útil neto no agrícola total $LN = 122.963\text{ ha}$ (RM) y reclasificar los predios con $0 < \text{FAR}_i < \kappa$ hacia una subcuenta de **suelo subutilizado** $LS(\kappa)$ dentro del suelo disponible $LA(\kappa) = LV_W + LS(\kappa)$ (articulando con la nota 10, p. 3 del documento base).
  - [ ] **D4-B (Universo filtrado $LN(\kappa)$):** Excluir los predios con $\text{FAR}_i < \kappa$ tanto del numerador como del denominador elegible.
  - [x] **D4-C:** Reportar ambas razones ($u_t$ sobre $LN$ fijo y sobre $LN(\kappa)$) en la nota `F03`.
- **Acuerdo / Observación IP:** `Se toma la decisión de D4-A con interes particular en la dinámica de la subcuenta de suelo sub-utilizado. Sin embargo, se acuerda con el IP estimar ambas series, y compararlas para efectos de ver los resultados, considerarlo como un análisis de sensibilidad.`

---

## Bloque II · Inicialización ($SUN_{t_0}$), Avenida 4 y Reconciliación Stock-Flujo

### D5 · Arquitectura interna de la «Avenida 4» ($SUN_t^{\mathrm{prop}}$ vs. $SUN_t^{\mathrm{prim}}$ en $t_0 \in \{1940, 1946, 1980\}$)
- **Notas de respaldo:** [[06_Avenida_4_frente_a_HISDAC_Analisis_Critico]] · [[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]] · [[F02_Formalizacion_SUN-FUN]]
- **Diagnóstico:** En el `72,5 %` de predios con edificaciones de un único año, $SUN^{\mathrm{prop}} \equiv SUN^{\mathrm{prim}}$. En el `27,5 %` multi-año, Leyk & Uhl (2018, p. 9) y Uhl et al. (2021, p. 128) muestran que ambos brazos sufren riesgos opuestos: $SUN_t^{\mathrm{prop}}$ sufre **omisión retrospectiva** (sesgo *look-back* $\beta_t > 0$) y $SUN_t^{\mathrm{prim}}$ ($y_i^{\min}$) puede sufrir **comisión retrospectiva** en grandes paños inicialmente subutilizados. Además, en GS ($t_0=1980, \kappa=0{,}01$), $SUN^{\mathrm{prop}}$ da crecimiento logarítmico `1,11` mientras $SUN^{\mathrm{prim}}$ da `0,89`.
- **Opciones a decidir:**
  - [x] **D5-A (Proporcional central + descomposición intra-predial):** Mantener $SUN_t^{\mathrm{prop}}(\kappa)$ como estimador principal (preservando $\Delta SUN_t = FUN_t$ de `F01`–`F02`) y reportar $SUN_t^{\mathrm{prim}}(\kappa)$ y $R_{t_0}^{\mathrm{intra}}(\kappa)$ como cota superior micro-predial y medida de activación intra-predial pos-$t_0$, dejando las otras avenidas (cotas de reedificación $\hat{\Phi}_t(\lambda)$, contraste censal) en nota comparativa para trabajo futuro.
  - [ ] **D5-B (Intervalo formal de identificación $[SUN_t^{\mathrm{prop}},\, SUN_t^{\mathrm{prim}}]$):** Presentar ambos brazos en igualdad de jerarquía como cotas inferior y superior de la activación de predios sobrevivientes en cada corte $t_0 \in \{1940, 1946, 1980\}$.
  - [ ] **D5-C (Separación extensivo / intensivo):** Adoptar $SUN_t^{\mathrm{prim}}(\kappa)$ como stock extensivo de terrenos incorporados y medir las líneas posteriores ($y_{i\ell} > y_i^{\min}$) como flujo de densificación constructiva ($\Delta \text{FAR}$).
- **Acuerdo / Observación IP:** `D5-C implica un cambio metodologico con respecto a la formulación del documento de trabajo, lo cual amerita una formalización de stock y flujos en margen extensivo e intensivo que todavia no se ha desarrollado. Esto queda como una tarea pendiente para la agenda de investigación. Recalcarlo en la presentación como futuras investigaciones`

---

### D6 · Reconciliación entre Stock ($SUN_t$), Ventana Móvil ($FAC_t^{40}$) y Nomenclatura «Neto» vs. «Efectivo»
- **Notas de respaldo:** [[F01_Formalizacion_SUN-FUN]] · [[Que significa neto]] · [[SUN y FUN]] · [[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]]
- **Diagnóstico:** El documento base llama `SUN` tanto a la ventana móvil de 40 años de las Figuras 5–6 (`54.374 ha` en 2023; cuya cobertura $\theta_t^{40}$ cae en GS del `85,7 %` en 1980 al `61,5 %` en 2025 porque edificios vivos de 1941–1983 cumplen >40 años) como al stock completo de la Tabla 3 (`73.616 ha` en 2023). Asimismo, usa «neto» en dos sentidos distintos (descuento de BNUP en p. 5 vs. neto de demoliciones en p. 7).
- **Opciones a decidir:**
  - [ ] **D6-A (Reconciliación conservadora sobre el paper):** Mantener ambas series pero distinguirlas con notación estricta —$SUN_t$ para el stock acumulado (Tabla 3) y $FAC_t^{40}$ (*Flujo Acumulado de 40 años*, nota 15 p. 5) para renovación/expansión de mediano plazo—, reservar **«neto»** solo para BNUP y **«efectivo»** ($\varphi_t, \Phi_t$) para demoliciones, y reportar aparte las `6.764 ha` sin fecha (`NBY`).
  - [ ] **D6-B (Sustitución en sección III):** Reemplazar en la propuesta de reformulación las Figuras 5–6 por el stock acumulado $SUN_t$ (con sus cotas de inicialización en $t_0=1980$) y mover $FAC_t^{40}$ a indicador complementario.
  - [ ] **D6-C:** Definir también si el indicador explícito de sesgo *look-back* ($\beta_t, \rho_t$) va en el cuerpo metodológico o en apéndice.
  - [x] **D6-D (Reconciliación conservadora sobre el paper  v2.0):** Mantener ambas series pero distinguirlas con notación estricta —$SUN_t$ para el stock acumulado (Tabla 3) y $FAC_t^{40}$ (*Flujo Acumulado de 40 años*, nota 15 p. 5) para renovación/expansión de mediano plazo—, reservar **«efectivo»** solo para BNUP y **«neto»** ($\varphi_t, \Phi_t$) para demoliciones, y reportar aparte las `6.764 ha` sin fecha (`NBY`).
- **Acuerdo / Observación IP:** `Acordado D6-D (confirmado en debrief S02): conservar los símbolos observados SUN_t, FUN_t y FAC_t^{40} (nota 15, p. 5) aclarando que miden suelo comercializable «efectivo» (ex-BNUP, p. 1), reservar «neto (de demoliciones)» para los objetos dinámicos verdaderos Phi_t y varphi_t, y reportar aparte las 6.763,6 ha sin año de construcción (NBY). Además, se discutió con el IP proyectar hacia futuras investigaciones el uso de todas las bases históricas disponibles del Catastro SII —no solo una base en un punto del tiempo— para identificar una dinámica de demoliciones y reedificaciones más refinada.`

---

## Bloque III · Dimensión Espacial, Insumos Externos y Alcance de la Reformulación

### D7 · Cuadrantes $1 \times 1\text{ km}$, discrepancia Tabla 1 y recepción de insumos pendientes
- **Notas de respaldo:** [[05_Incertidumbre_Espacial_Temporal_y_Matriz_Decisiones_IP]] · [[F02_Formalizacion_SUN-FUN]] · [[05 - Hitos y dependencias]]
- **Diagnóstico:** (1) La Tabla 1 (p. 6) suma `3.176.083` registros pero reporta un total de `3.213.046` (diferencia de `36.963`). (2) Los Gráficos 2a–2b / Figura 3 requieren el catastro 2018 (o 2024) y las Figuras 9–11 requieren la tabla de coordenadas geocodificadas. (3) Uhl et al. (2021, pp. 132–133, Apéndice E) justifican empíricamente la grilla de $1.000\text{ m}$ para absorber offsets punto-edificio, y Leyk & Uhl (2018, p. 6) proveen el índice `IPU` por círculo circunscrito a $A_i$ para medir el error geométrico sin polígonos mencionado en p. 15.
- **Opciones a decidir / consultar al IP:**
  - [ ] **D7-A:** Confirmar disponibilidad y fecha de entrega de: (i) tabla geocodificada de roles y (ii) corte catastral previo (2018 y/o 2024) para reproducir Gráficos 2a–2b y Figuras 9–11.
  - [ ] **D7-B:** Aclarar origen de la diferencia de `36.963` registros en Tabla 1 (¿roles con coordenadas fuera de RM o filtro previo?).
  - [ ] **D7-C:** Incorporar el orden de agregación **predio neto $\to$ celda $1\times 1\text{ km}$** + índice geométrico `IPU` de Leyk & Uhl (2018) como propuesta de mejora metodológica para los mapas de densificación.
  - [x] **D7-D:** Se reproduciran los gráficos con una base de datos actualizada, la discrepancia debe ser reportada de manera más prolija en la nueva versión, así como analizar las consecuencias de esta discrepancia. 
- **Acuerdo / Observación IP:** `Acordado D7-D (confirmado en debrief S02): reproducir todas las series y gráficos temporales con SII 2026_2, reportar con mayor prolijidad la discrepancia numérica de Tabla 1 (36.963 registros / 40.384 faltantes reales) y analizar sus consecuencias. Insumos externos (base geocodificada y catastros 2018/2024) aún pendientes: Gráficos 2a-2b y Mapas 9-11 quedan marcados como [DEPENDENCIA EXTERNA].`

---

### D8 · Alcance del entregable final: Diapositivas de Reformulación vs. Modificación Acotada del Documento
- **Notas de respaldo:** [[01_Hoja_de_Ruta_Orquestador_Post_Reunion]] · [[01 - Proposito y alcance]] · [[05 - Hitos y dependencias]]
- **Diagnóstico:** El flujo multi-sesión está diseñado para producir un **conjunto de diapositivas en LaTeX/Beamer** sobre cómo reformular el documento hacia fundamentos teóricos y formales más robustos, acompañado de un **Documento Guía de Ajustes Quirúrgicos** (sin reescribir desde cero todo el *working paper*).
- **Puntos confirmados en S02:**
  - [x] **D8-A:** Ponencia en Congreso **SOCHIGEO (Sociedad Chilena de Geografía)**, diciembre de 2026, **20 min totales** (15 min exposición + 5 min preguntas; ~10 láminas centrales + apéndice), portada con Ivo Gasic, Clemente Larraín y Nestor Garza.
  - [ ] **D8-B:** Sin entregable escrito del paper (ni Documento Guía de Reformulación ni borrador `v2`) en esta etapa; foco 100 % en la presentación SOCHIGEO respaldada por `F01`–`F03` en bóveda.
- **Acuerdo / Observación IP:** `Acordado en S02: foco exclusivo en la presentación SOCHIGEO (20 min totales: 15 min exposición + 5 min preguntas), respaldada por los acuerdos formales F01-F03 en la bóveda y las series SII 2026_2.`

---

## Flujo inmediato al terminar la reunión

```mermaid
flowchart LR
    A["1. Reunion hoy con IP (Decisiones D1-D8)"] --> B["2. Registro en GOB-006 y sintesis"]
    B --> C["3. Etapa 1.2: Redaccion F03 y scripts SII"]
    C --> D["4. Etapas 2 y 2.5: Guia de Reformulacion e Integridad"]
    D --> E["5. Etapas 3 a 4.5: Stress-test y Claim Audit"]
    E --> F["6. Etapas 5 y 6: Diapositivas Beamer (econ-slides)"]
```

Abrir detalle operativo de tareas derivadas: [[01_Hoja_de_Ruta_Orquestador_Post_Reunion]].
