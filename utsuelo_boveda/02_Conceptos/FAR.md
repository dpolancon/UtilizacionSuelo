---
title: "FAR en el documento de trabajo: definición, formalización y papel en el filtro κ"
tags: [formalizacion, FAR, coeficiente-constructibilidad, filtro, SUN, FUN]
status: nota-de-concepto-v2
---

# FAR en el documento de trabajo

## 1. Definición autocontenida de FAR

El **FAR** (Floor Area Ratio), llamado en la normativa chilena **coeficiente de constructibilidad**, es una razón adimensional entre la superficie construida total de un predio y la superficie de suelo de ese predio.

$$
\text{FAR}=\frac{\text{superficie construida total}}{\text{superficie de suelo}}
$$

**Qué mide**: cuánta superficie construida se “apila” sobre una unidad de suelo. Es una medida de **intensidad de uso del suelo**, no de ocupación.

**Propiedades**:

- Es adimensional (m²/m²).
- $\text{FAR}=1$ significa que la superficie construida total iguala la superficie del terreno (p. ej., una construcción de un piso que cubre todo el terreno, o una de dos pisos que cubre la mitad).
- $\text{FAR}=2$ significa que la superficie construida total duplica la del terreno (p. ej., un edificio de dos pisos que cubre todo el terreno).
- Es una razón **física**: no incorpora precios, uso, ni calidad de la construcción.
- Es una razón **agregada al predio**: suma todas las líneas de construcción, sin distinguir pisos, usos ni antigüedad.

**Nomenclatura**: “FAR” y “coeficiente de constructibilidad” se usan como sinónimos. En la Ordenanza General de Urbanismo y Construcciones (OGUC) el coeficiente de constructibilidad es la relación entre la superficie total construida y la superficie total del terreno.

## 2. Formalización con la notación establecida

**Índices**:

- $i\in\mathcal{P}$: predio no agrícola en el catastro.
- $\ell\in L_i$: línea de construcción del predio $i$.

**Variables**:

- $A_i$: superficie neta del terreno del predio $i$, descontando BNUP.
- $b_{i\ell}$: superficie construida de la línea $\ell$ del predio $i$.
- $B_i=\sum_{\ell\in L_i}b_{i\ell}$: superficie construida total del predio $i$.

**Definición**:

$$
\text{FAR}_i=\frac{B_i}{A_i}=\frac{\sum_{\ell\in L_i}b_{i\ell}}{A_i}
$$

**Lectura de los subíndices**:

- El subíndice $i$ identifica el predio; toda variable con $i$ es un atributo del predio $i$.
- El subíndice $\ell$ identifica la línea de construcción **dentro** del predio $i$; toda variable con $i\ell$ es un atributo de esa línea.
- $\text{FAR}_i$ tiene solo subíndice $i$ porque es una razón **predial**: agrega todas las líneas del predio antes de dividir por $A_i$.

## 3. Lo que el documento dice explícitamente

El documento **no define el FAR con una fórmula**, pero lo caracteriza en tres pasajes:

**(a) p. 6, enunciado del filtro**:

> “se aplicaron restricciones para eliminar aquellos casos de líneas que contenían coeficientes de constructibilidad menores a 0.01 y 0.05 (superficie construida que representa menos de 1% y 5% de la superficie de suelo, respectivamente).”

**(b) p. 6, ejemplo numérico**:

> “si en un terreno de 5.000 m² (media hectárea) se edifican 1.000 m² en el año T, 3.000 m² en T+1 y 6.000 m² en T+2, resultando un coeficiente de constructibilidad de 2 [...]”

**(c) p. 6, ejemplo periurbano**:

> “existen predios habitacionales en áreas rurales que presentan FAR < 5% (ej. casas de <100 m² construidas en lotes de 2.000 m²).”

Verificación con los tres pasajes:

| Pasaje | Cálculo | Resultado | Coincide con §1 |
|---|---|---|---|
| (b) ejemplo numérico | $10.000/5.000$ | $2$ | sí |
| (c) ejemplo periurbano | $100/2.000$ | $0{,}05$ | sí |
| (a) umbral 1% | $0{,}01$ | $1\%$ | sí |
| (a) umbral 5% | $0{,}05$ | $5\%$ | sí |
## 4. Distinción crítica: FAR vs. COS

El FAR no es el único coeficiente que aparece en el documento. Conviene distinguirlo del **coeficiente de ocupación de suelo (COS)**, que el paper menciona en p. 2 como la medida normativa del grado de ocupación.

**Huella de la línea** ($\ell\in L_i$):

$$
h_{i\ell}=\text{superficie en planta de la línea }\ell
$$

**Número de pisos equivalentes**:

$$
n_{i\ell}=\frac{b_{i\ell}}{h_{i\ell}}
$$

**COS predial** (huellas disjuntas):

$$
\text{COS}_i=\frac{\sum_{\ell\in L_i}h_{i\ell}}{A_i}
$$

Si las huellas se superponen:

$$
\text{COS}_i=\frac{\left|\bigcup_{\ell\in L_i}h_{i\ell}\right|}{A_i}
$$

**Relación FAR–COS** (huellas disjuntas, pisos uniformes por línea):

$$
\text{FAR}_i=\frac{\sum_\ell n_{i\ell}h_{i\ell}}{A_i}=\text{COS}_i\cdot\bar{n}_i,\qquad
\bar{n}_i=\frac{\sum_\ell n_{i\ell}h_{i\ell}}{\sum_\ell h_{i\ell}}
$$

| Coeficiente | Numerador | Qué mide | Estimable con SII |
|---|---|---|---|
| COS | $\sum_\ell h_{i\ell}$ (huella) | fracción del terreno ocupada en planta | **no** (SII no registra $h_{i\ell}$) |
| FAR | $\sum_\ell b_{i\ell}$ (superficie construida) | intensidad de construcción sobre el terreno | **sí** ($B_i/A_i$) |

**Ejemplo**: edificio de 10 pisos, huella de 500 m², terreno de 5.000 m², pisos uniformes:

- $h=500$ m², $b=5.000$ m², $n=10$.
- $\text{COS}=500/5.000=0{,}10$.
- $\text{FAR}=5.000/5.000=1{,}00$.
- Verificación: $\text{FAR}=\text{COS}\cdot n=0{,}10\times 10=1{,}00$. ✓

**Por qué el paper no usa COS**:

- **Conceptual (p. 2)**: la utilización es independiente del grado de ocupación. El COS mide ocupación; la utilización es el terreno completo $A_i$.
- **Operativo (p. 5–6)**: el catastro SII registra $b_{i\ell}$, no $h_{i\ell}$. El FAR es estimable; el COS no.

**Conclusión**: el COS entra en la nota solo como contraste conceptual. No es medida de utilización (el paper lo rechaza en p. 2), no es filtro (el paper usa FAR en p. 6), y no es estimable con los datos del paper. El FAR entra como criterio de exclusión, no como medida de utilización.

## 5. FAR en el filtro κ

Con la notación establecida en Nota 1 y Nota 2:

$$
\mathcal{P}_\kappa=\{i\in\mathcal{P}:\text{FAR}_i\ge\kappa\},\qquad \kappa\in\{0{,}01,\,0{,}05\}
$$

El documento aplica el filtro sobre “líneas” (p. 6), pero bajo la regla de asignación proporcional $a_{i\ell}=A_i b_{i\ell}/B_i$ el FAR es constante dentro del predio:

$$
\frac{b_{i\ell}}{a_{i\ell}}=\frac{b_{i\ell}}{A_i b_{i\ell}/B_i}=\frac{B_i}{A_i}=\text{FAR}_i
$$

Por tanto, filtrar por línea y filtrar por predio son **equivalentes** bajo esta regla. La jerarquía de dos niveles de Notas 1 y 2 resuelve la formulación en favor del predio, que es la unidad de análisis declarada (p. 4) y el nivel al que el paper razona (p. 6: “grandes predios industriales”, “predios habitacionales en áreas rurales”).

## 6. El FAR es global (2024), no anual

El FAR usado en el filtro es $B_i/A_i$ **medido en el catastro 2024**, no el FAR del año $t$:

$$
\text{FAR}_i^{\text{filtro}}=\frac{B_i(2024)}{A_i}
$$

Consecuencias:

- El filtro es **global**: se aplica una vez y define $\mathcal{P}_\kappa$ para toda la serie.
- Un predio que en 1980 tenía $\text{FAR}<5\%$ y en 2024 tiene $\text{FAR}\ge 5\%$ **entra** a la serie completa, incluidos sus años tempranos.
- Un predio que en 1980 tenía $\text{FAR}$ alto y en 2024 tiene $\text{FAR}<5\%$ **sale** de la serie completa.
- El filtro **no** es año a año.

Esta decisión de diseño no está discutida explícitamente en el paper. Es inferible del hecho de que la fuente es un único catastro (2024) y de que el filtro se aplica sobre $B_i/A_i$ con $B_i$ medido en 2024.

## 7. Lo que el FAR no captura

- **Subutilización intra-predial**: un predio con FAR 2 pero con la mitad del terreno vacía tiene el mismo FAR que uno con FAR 2 y ocupación completa. El paper reconoce esto al decir que $LA$ no incluye “las porciones de suelo no ocupadas dentro de predios utilizados” (p. 3).
- **Uso**: vivienda, industria y logística con el mismo FAR se tratan igual en el filtro. El paper usa el filtro como proxy de subutilización, no de uso.
- **Valor**: el FAR es una razón física, no un precio. El documento lo usa como criterio de exclusión, no como variable de valoración.

## 8. Resumen

| Aspecto | Contenido |
|---|---|
| Definición | $\text{FAR}_i=B_i/A_i$: superficie construida total / superficie de suelo |
| Nomenclatura | “FAR” = “coeficiente de constructibilidad” |
| Naturaleza | razón adimensional, física, agregada al predio |
| Distinción crítica | FAR ≠ COS; el doc rechaza COS como medida de utilización (p. 2), pero usa FAR como filtro (p. 6) |
| Valores usados como umbral | $\kappa\in\{0{,}01,\,0{,}05\}$ |
| Papel en el método | criterio de exclusión de predios subutilizados |
| Unidad a la que se aplica | predio (equivalente a línea bajo regla proporcional) |
| Carácter temporal | global (FAR 2024), no anual |
| Lo que no captura | subutilización intra-predial, uso, valor |

## 9. Pendientes de decisión humana

- [ ] ¿Se incluye la distinción FAR vs. COS en el cuerpo o en nota al pie?
- [ ] ¿Se explicita el carácter global (2024) del FAR en el cuerpo o en nota al pie?
- [ ] ¿Se cuantifica cuántos predios excluye cada $\kappa$? (El paper no lo reporta.)