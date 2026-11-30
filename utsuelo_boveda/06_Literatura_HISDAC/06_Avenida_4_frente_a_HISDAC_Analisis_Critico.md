---
id: LIT-006
tipo: discusion_critica
tags:
  - formalizacion
  - avenida-4
  - HISDAC-US
  - inicializacion
  - reunion-IP
estado_trabajo: borrador
acuerdo_equipo: no_consultado
autor_nota: asistente
fuentes_locales:
  - "literature/LeykUhl2018.pdf"
  - "literature/Uhl_etal2021.pdf"
  - "[[Documento de trabajo - Fuente inicial]]"
  - "[[F01_Formalizacion_SUN-FUN]]"
  - "[[F02_Formalizacion_SUN-FUN]]"
actualizado: 2026-11-27
---

# Análisis Crítico · ¿Cómo alimentan (o contradicen) Leyk & Uhl (2018) y Uhl et al. (2021) a nuestra «Avenida 4»?

> [!abstract] Propósito de esta nota para la reunión con el IP
> Evaluar con rigor y sin concesiones en qué puntos los artículos de **HISDAC-US** ([[01_Ficha_Leyk_Uhl_2018_HISDAC]] y [[02_Ficha_Uhl_etal_2021_Evolucion_200_Anios]]) **respaldan y alimentan** nuestra **Avenida 4** de formalización, en qué aspectos **no la alimentan** (porque miden otro objeto físico-espacial), y dónde entran en **contradicción o tensión directa** con ella. Cada tensión desemboca en una decisión metodológica explícita para tomar con el Investigador Principal (IP).

---

## 1. Recordatorio exacto: ¿qué es nuestra «Avenida 4»?

Dentro de la jerarquía de dos niveles establecida en [[F01_Formalizacion_SUN-FUN]] y [[F02_Formalizacion_SUN-FUN]] —Nivel 1: predio elegible $i \in \mathcal{P}_\kappa$ con $\text{FAR}_i = B_i/A_i \ge \kappa$ para $\kappa \in \{0,\; 0{,}01,\; 0{,}05\}$; Nivel 2: línea de construcción $\ell \in L_i$ con superficie $b_{i\ell}$ y año $y_{i\ell} > 0$—, la **Avenida 4** aborda la inicialización del stock en $t_0 \in \{1940,\; 1946,\; 1980\}$ **sin introducir parámetros exógenos al catastro**, contrastando dos reglas internas sobre el mismo universo $\mathcal{P}_\kappa$:

1. **Regla de primera edificación predial ($y_i^{\min} = \min_{\ell \in L_i} y_{i\ell}$):**
   $$
   SUN_t^{\mathrm{prim}}(\kappa) = \sum_{i \in \mathcal{P}_\kappa} A_i\,\mathbf{1}\{y_i^{\min} \le t\}
   $$
2. **Regla de asignación proporcional por línea ($a_{i\ell} = A_i\,b_{i\ell}/B_i$):**
   $$
   SUN_t^{\mathrm{prop}}(\kappa) = \sum_{i \in \mathcal{P}_\kappa} \sum_{\ell \in L_i:\, y_{i\ell} \le t} a_{i\ell}
   $$

Entre ambas se cumple en todo $t_0$ la identidad contable exacta:

$$
SUN_{t_0}^{\mathrm{prim}}(\kappa) = SUN_{t_0}^{\mathrm{prop}}(\kappa) + R_{t_0}^{\mathrm{intra}}(\kappa), \qquad R_{t_0}^{\mathrm{intra}}(\kappa) \equiv \sum_{i \in \mathcal{P}_\kappa:\, y_i^{\min} \le t_0} \sum_{\ell:\, y_{i\ell} > t_0} a_{i\ell} \ge 0
$$

donde $R_{t_0}^{\mathrm{intra}}(\kappa) = 0$ de manera exacta en el **72,5 %** de los predios de la RM (`56,0 %` con una sola línea + `16,5 %` con varias líneas del mismo año) y solo es positiva en el **27,5 %** de predios con edificaciones en distintos años (`12,4 %` del flujo pos-1980 en Gran Santiago; `8,1 %` en RM para $\kappa=0{,}01$).

---

## 2. Complementariedades: ¿en qué SÍ alimentan ambos papers a la Avenida 4?

| Aporte verificado en los PDFs locales                                                                          | Localizador primario                                                                          | Cómo alimenta directamente a la Avenida 4                                                                                                                                                                                                                                                                                                                                                                |
| :------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Dualidad entre operador de «primera aparición» y operador «volumétrico acumulado»**                       | Leyk & Uhl (2018, p. 5, Tabla 1 p. 8); Uhl et al. (2021, pp. 120–123)                         | HISDAC-US construye simultáneamente un operador de mínimo año (`FBUY` / `BUA`) y un operador de acumulación de $\text{m}^2$ construidos (`BUI`). La Avenida 4 traslada esa misma dualidad al interior de cada predio ($y_i^{\min}$ frente a $B_i(t)/B_i$).                                                                                                                                               |
| **2. Mayor robustez de la presencia inicial frente a remodelaciones y ampliaciones**                           | Uhl et al. (2021, p. 120 col. 1; p. 123 Sec. 2.3; p. 128 Sec. 4.1)                            | Uhl et al. demuestran que `BUI` pierde exactitud histórica donde hubo ampliaciones/remodelaciones, mientras que la presencia binaria desde el primer registro (`BUA`) es la menos distorsionada por cambios posteriores de volumen. Esto fundamenta usar $SUN_{t_0}^{\mathrm{prim}}$ para evitar que ampliaciones pos-$t_0$ diluyan hacia atrás el stock en $t_0$ (sesgo *look-back* $\beta_{i,t} > 0$). |
| **3. Consolidación de unidades legales en sitios físicos (`BUPL` > `BUPR`)**                                   | Leyk & Uhl (2018, pp. 6–7); Uhl et al. (2021, pp. 121, 130, 136, Apéndice D p. 142)           | Disolver registros co-localizados (condominios/edificios multi-unidad) mejora sistemáticamente la correspondencia con la estructura física real. Respalda consolidar primero las unidades en copropiedad SII (`col 15 = 0`) hacia su paño matriz `Rol Bien Común` (`9xxxx`) antes de calcular $y_i^{\min}$, $B_i$ y $\text{FAR}_i$.                                                                      |
| **4. Separación entre stock contemporáneo (con y sin año) y serie fechada, y rol acotado de ventanas móviles** | Leyk & Uhl (2018, p. 12); Uhl et al. (2021, p. 121, Sec. 4.4.3 p. 137, *Video suppl.* p. 150) | En HISDAC-US el stock histórico siempre es acumulado desde el origen hasta $T$, las propiedades sin fecha se reportan aparte (`NBY`), y las ventanas móviles (30 años, p. 150) solo ilustran cambios recientes. Respalda anclar la Avenida 4 en la serie acumulada y separar formalmente la ventana móvil $FAC_t^{40}$ de las Figuras 5–6.                                                               |

---

## 3. Límites de transferencia: ¿en qué NO alimentan a la Avenida 4?

> [!info] Diferencia ontológica clave (atribución rigurosa)
> Ni Leyk & Uhl (2018) ni Uhl et al. (2021) estudian el **mercado del suelo** ni asignan **superficie de terreno predial ($A_i$)** a líneas de construcción. No debemos atribuirles la regla proporcional ni la descomposición $R_{t_0}^{\mathrm{intra}}$.

1. **No miden superficie predial utilizada ni descuentan espacio público ([[BNUP - Bienes nacionales de uso publico]]):**
   - En ambos artículos, el soporte espacial de salida es una **celda raster fija de $250 \times 250\text{ m}$ ($6{,}25\text{ ha}$)**. No existe en HISDAC-US un estimador del área de terreno transable $A_i$ ni una regla de reparto $a_{i\ell} = A_i\,b_{i\ell}/B_i$. Esos componentes son contribución metodológica propia de [[Documento de trabajo - Fuente inicial]] y de [[F01_Formalizacion_SUN-FUN]]–[[F02_Formalizacion_SUN-FUN]].
2. **No resuelven la demolición total previa sin rastro en el catastro actual (Mecanismos 1 y 2 de Uhl et al., 2021, p. 128):**
   - Si un predio tuvo una edificación en 1935 que fue **totalmente demolida**:
     - Si hoy es sitio eriazo (`W`), no tiene líneas (Mecanismo 1: omisión pura).
     - Si fue reedificado desde cero en 2012, su única fecha en el catastro 2026-2 es $y_i^{\min} = 2012$ (Mecanismo 2: sobrescritura completa de fecha).
   - En ambos casos, **tanto $SUN_{1980}^{\mathrm{prim}}$ como $SUN_{1980}^{\mathrm{prop}}$ valen cero para ese predio**. Ni HISDAC-US ni la Avenida 4 corrigen por sí solos la sobrescritura por reemplazo total; ello requiere catastros históricos múltiples (como el ejercicio 2018 vs. 2024 de la p. 8–9 del documento base) o contraste censal externo (Uhl et al., 2021, pp. 134–138).
3. **No proveen criterios económicos sobre renta, retención especulativa (*land banking*) ni subutilización:**
   - HISDAC-US responde preguntas de geografía física/humana, demografía y exposición a amenazas naturales (Leyk & Uhl, 2018, p. 2; Uhl et al., 2021, p. 120). La interpretación de $R_{t_0}^{\mathrm{intra}}$ como *reserva intra-predial subutilizada* requiere teoría económica urbana propia del proyecto.

---

## 4. Contradicciones y tensiones críticas frente a la Avenida 4

Aquí residen los tres puntos más fecundos para discutir hoy con el IP:

### Contradicción C1 — Imputar el 100 % de grandes lotes rurales/periurbanos ($SUN^{\mathrm{prim}}$) contradice la advertencia expresa de Leyk & Uhl (2018, p. 9)
- **Qué dice el PDF local:** En `LeykUhl2018.pdf` (p. 9, *Validation data*), los autores advierten que los predios exhiben enorme variación de tamaño en trayectorias urbano-rurales y que, en áreas rurales/periurbanas, usar predios completos sin refinar *"sobreestimará drásticamente el suelo edificado"*.
- **Cómo tensiona a la Avenida 4:** El brazo $SUN_t^{\mathrm{prim}}$ asigna el **100 % del terreno $A_i$ en el año de la primera línea $y_i^{\min}$**, incluso si en $y_i^{\min}$ solo existía un galpón o vivienda menor en un paño de varias hectáreas que recién se densificó décadas más tarde.
- **Implicancia:** Esta advertencia de Leyk & Uhl (2018, p. 9) **respalda el argumento de la página 8 de nuestro documento base** a favor de la asignación proporcional (y de los filtros $\kappa = 0{,}01$ y $\kappa = 0{,}05$) frente a adoptar $SUN_t^{\mathrm{prim}}$ sin restricción sobre todo el continuo no agrícola.

### Contradicción C2 — El «Mecanismo 3» de Uhl et al. (2021, p. 128) revela que los dos brazos de la Avenida 4 tienen errores retrospectivos de signo opuesto
- **Qué dice el PDF local:** Uhl et al. (2021, p. 128, Sec. 4.1) advierten que proyectar la configuración actual de una propiedad hacia el primer `built-year` registrado puede producir tanto **error de comisión retrospectiva** (atribuir al pasado una escala o subdivisión/fusión alcanzada recién en el presente) como **error de omisión retrospectiva** (perder estructuras previas absorbidas por un desarrollo reciente).
- **Cómo tensiona a la Avenida 4:**
  - **$SUN_t^{\mathrm{prim}}$ ($y_i^{\min}$) está expuesto a comisión retrospectiva intra-predial:** proyecta toda la cabida predial 2026 $A_i$ (y la elegibilidad $\text{FAR}_i(2026) \ge \kappa$ ganada gracias a construcciones recientes) hacia la línea más antigua $y_i^{\min}$.
  - **$SUN_t^{\mathrm{prop}}$ ($a_{i\ell}$) está expuesto a omisión retrospectiva (*look-back* $\beta_{i,t} > 0$):** cada nueva edificación en $t_2 > t_0$ infla $B_i(2026)$ y **reduce retroactivamente** el suelo que el predio utilizaba en $t_0$.
- **Síntesis constructiva:** Lejos de invalidar la Avenida 4, esta tensión demuestra que **$[SUN_{t_0}^{\mathrm{prop}}(\kappa),\; SUN_{t_0}^{\mathrm{prim}}(\kappa)]$ constituye un intervalo micro-predial natural de identificación** sobre la activación de los predios sobrevivientes.

### Contradicción C3 — Píxel exógeno ($250\text{ m}$) vs. Predio de mercado ($A_i$): incompatibilidad en el orden de agregación espacial
- **Qué dicen los PDFs locales:** En HISDAC-US, `FBUY` y `BUA` operan a nivel de celda: basta **un solo punto edificado** dentro de una celda de $250 \times 250\text{ m}$ para clasificar toda la celda como desarrollada desde ese año (Leyk & Uhl, 2018, p. 5; Uhl et al., 2021, p. 122).
- **Cómo choca con nuestro marco:** [[Documento de trabajo - Fuente inicial]] (p. 1 nota 2; p. 4; Sec. 2.3.1 p. 10) demuestra que clasificar polígonos o celdas completas mezcla terrenos transables con [[BNUP - Bienes nacionales de uso publico]] (calles, plazas) y con sitios eriazos vecinos.
- **Regla que se desprende para nuestros mapas de densificación ($1 \times 1\text{ km}$):** Cuando llevemos la Avenida 4 a mapas grillados (Figuras 9–11), **nunca** debe calcularse el `FBUY` de la celda de $1\text{ km}^2$; debe calcularse primero $s_{i,t}$ a nivel **predial neto de BNUP** y luego sumar las superficies prediales dentro de cada celda (usando de HISDAC-US únicamente su justificación de escala $1.000\text{ m}$ y su métrica posicional `IPU`, [[05_Incertidumbre_Espacial_Temporal_y_Matriz_Decisiones_IP]]).

---

## 5. Decisiones específicas sobre la Avenida 4 para acordar hoy con el IP

1. **¿Serie única o par acotado $[SUN_t^{\mathrm{prop}},\, SUN_t^{\mathrm{prim}}]$?** (Ver **Decisión D5** en [[00_Interfaz_Reunion_IP]]):
   - *Opción A:* Mantener $SUN_t^{\mathrm{prop}}(\kappa)$ como estimador central (conservando $\Delta SUN_t = FUN_t$) y presentar $SUN_t^{\mathrm{prim}}(\kappa)$ y $R_{t_0}^{\mathrm{intra}}(\kappa)$ como diagnóstico formal de densificación intra-predial y cota superior frente al sesgo *look-back*.
   - *Opción B:* Presentar explícitamente el par $[SUN_t^{\mathrm{prop}}(\kappa),\; SUN_t^{\mathrm{prim}}(\kappa)]$ como banda de identificación micro-predial para $t_0 \in \{1940, 1946, 1980\}$.
   - *Opción C:* Adoptar $SUN_t^{\mathrm{prim}}(\kappa)$ como stock extensivo de suelo y redefinir las líneas posteriores ($y_{i\ell} > y_i^{\min}$) como flujo de intensificación constructiva ($\Delta \text{FAR}$).
2. **¿Cómo declarar el límite de demolición total (Mecanismos 1 y 2)?**
   - Declarar explícitamente en `F03` y en las diapositivas que la Avenida 4 acota la asignación intra-predial de predios con estructuras sobrevivientes, mientras que el reemplazo con demolición total queda registrado en la nota de avenidas futuras ([[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]]) para contrastarse cuando se integren múltiples cortes del catastro SII (2018, 2024, 2026).

Relacionadas: [[00_Interfaz_Reunion_IP]] · [[00_Indice_HISDAC_y_Decisiones_IP]] · [[04_Sesgos_Retrospectivos_Inicializacion_y_Stock_vs_Flujo]] · [[F01_Formalizacion_SUN-FUN]] · [[F02_Formalizacion_SUN-FUN]].
