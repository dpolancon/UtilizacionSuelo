## Profundización: Opción A (predial) vs. Opción B (por línea)

### 1. La equivalencia: qué se afirma exactamente

Bajo la regla de asignación del Paso 2, para todo $i$ con $B_i>0$ y toda línea $\ell\in L_i$ con $b_{i\ell}>0$:

$$
\frac{b_{i\ell}}{a_{i\ell}}
=
\frac{b_{i\ell}}{A_i\,b_{i\ell}/B_i}
=
\frac{B_i}{A_i}
$$

El lado derecho **no depende de $\ell$**. Por tanto:

$$
\{\ell\in L_i : b_{i\ell}/a_{i\ell}\ge\kappa\}=
\begin{cases}
L_i & \text{si } B_i/A_i\ge\kappa\\
\emptyset & \text{si } B_i/A_i<\kappa
\end{cases}
$$

De donde:

$$
\{\ell : b_{i\ell}/a_{i\ell}\ge\kappa\}
=
\bigcup_{i\,:\,B_i/A_i\ge\kappa} L_i
$$

La equivalencia es **exacta**, no aproximada. Y es **condicional** a cuatro cosas: (i) la regla de asignación es exactamente proporcional; (ii) $b_{i\ell}>0$ para toda línea registrada; (iii) $B_i>0$; (iv) $A_i>0$. Las cuatro se cumplen en la metodología del paper (pp. 5–6). Si alguna se rompe —p. ej., si en el Paso 4 se decidiera ponderar la asignación por uso o por clase de suelo—, la equivalencia deja de valer y la discusión se reabre.

### 2. “Claridad conceptual” descompuesta en cuatro dimensiones

“Claridad conceptual” no es una sola cosa. La descompongo en cuatro, porque cada una favorece a una opción distinta o a ninguna.

#### 2.1 Claridad ontológica: ¿qué entidad se filtra?

- **Predio**: unidad jurídico-económica del mercado del suelo. El paper la declara explícitamente como unidad de análisis en p. 4: “la unidad de análisis de este trabajo son predios”.
- **Línea de construcción**: artefacto de tasación fiscal del SII (p. 5–6). No es una unidad de mercado; es una unidad tributaria.

Filtrar un predio equivale a decir “este predio queda fuera del universo de mercado que estimamos”. Filtrar una línea equivale a decir “esta estructura queda fuera del cómputo”. El paper no estudia estructuras; estudia suelo utilizado por estructuras, y el suelo es un atributo del predio, no de la línea. **La operación de filtrado, para ser ontológicamente coherente con el objeto, debería ser predial.**

Esto no es un purismo: tiene consecuencia. Si el lector pregunta “¿qué se excluyó?”, la respuesta con A es “N predios, de los cuales M son industriales y K son periurbanos”; con B es “N líneas, que en los hechos corresponden a M predios completos”. La segunda respuesta obliga a un paso intermedio para llegar a la unidad de mercado.

#### 2.2 Claridad causal: ¿por qué se filtra?

El paper justifica el filtro en p. 6 con dos fenómenos:

> “alta presencia de grandes predios industriales y logísticos escasamente construidos, pero también a la existencia de predios habitacionales en el periurbano de la RM.”

Ambos son **fenómenos prediales**. La subutilización, el land banking y la baja densidad periurbana son propiedades del predio, no de la línea. No existe una teoría económica que diga “una estructura con FAR menor a 5% no debe computarse”; sí existe una teoría que dice “un predio con FAR menor a 5% probablemente está subutilizado o retenido especulativamente”.

Por tanto, el filtro es un **proxy de subutilización predial**, y su formulación natural es predial. La formulación por línea sugiere una causalidad que no existe: como si cada línea tuviera un “grado de utilización” independiente. En los datos del paper, no lo tiene: el FAR es idéntico para todas las líneas del predio.

#### 2.3 Claridad interpretativa: ¿qué infiere el lector de la fórmula?

Esta es la dimensión que vos señalaste, y es la más fina. Comparemos lo que un lector atento puede preguntarse al ver cada fórmula:

| Fórmula | Pregunta natural del lector | Respuesta bajo los datos del paper |
|---|---|---|
| $\{\ell : b_{i\ell}/a_{i\ell}\ge\kappa\}$ | “¿Puede un predio tener algunas líneas que pasan y otras que no?” | **No, pero el lector no lo sabe sin hacer la cuenta.** |
| $\{i : B_i/A_i\ge\kappa\}$ | “¿Se excluye el predio completo?” | **Sí, por construcción.** |

La fórmula B **induce una pregunta cuya respuesta requiere un paso algebraico adicional**. La fórmula A no induce esa pregunta. En una nota de formalización, donde el objetivo es reducir la carga cognitiva del lector, esto importa.

Hay un segundo efecto interpretativo, más sutil: la fórmula B sugiere que $a_{i\ell}$ es una cantidad primitiva. No lo es: es una cantidad **derivada** de $A_i$, $b_{i\ell}$ y $B_i$. Usar una cantidad derivada en una regla de decisión cuando la cantidad primitiva $B_i/A_i$ está disponible agrega una capa de indirección innecesaria. El lector tiene que reconstruir que $b_{i\ell}/a_{i\ell}=B_i/A_i$ para entender qué se está filtrando. Con A, no hay nada que reconstruir.

#### 2.4 Claridad composicional: ¿cómo se ordena con el resto de la notación?

Para escribir B, se necesita que $a_{i\ell}$ esté definido antes del filtro. Eso impone un **orden composicional**: asignación → filtro. El paper lo refleja en p. 6 (“tras la asignación de cuotas de terreno…”). Ese orden no está en la decisión sustantiva (excluir predios subutilizados); está en el procesamiento de datos.

Para escribir A, no se necesita $a_{i\ell}$: el filtro se define sobre $B_i$ y $A_i$, ambos disponibles directamente en el catastro. El orden composicional desaparece: el filtro es una condición sobre las primitivas.

Esto tiene una consecuencia práctica para los Pasos 3–5: si $\mathcal{P}_\kappa$ se define a nivel predial, $SUN_t^W$ y $\Phi_t$ se calculan sobre un único universo $\mathcal{P}_\kappa$, sin necesidad de discutir si una línea filtrada “contamina” al predio en otros años. Con B, hay que precisar explícitamente que el filtro elimina el predio completo de todos los años, no solo del año de la línea filtrada (ver 2.5). La formulación A hace eso evidente; B lo esconde.

#### 2.5 Un quinto punto que no habíamos discutido: el filtro es temporalmente global, no anual

Este es un aspecto que puede que no estés considerando. El filtro $\kappa$ se aplica sobre $B_i/A_i$ **medido en el catastro 2024**, no sobre el FAR del año $t$. Es decir: un predio que en 1980 tenía FAR $<5\%$ pero que en 2024 tiene FAR $\ge 5\%$ **sobrevive al filtro en toda la serie**, incluyendo los años en que estaba subutilizado. Y viceversa: un predio que en 1980 tenía FAR alto pero que en 2024 tiene FAR bajo **se excluye de toda la serie**, incluyendo los años en que estaba plenamente utilizado.

Esto es una propiedad compartida por A y B, pero **A la hace visible** (porque el filtro se enuncia sobre $B_i/A_i$, que es una razón medida en 2024) y **B la oculta** (porque el lector podría pensar que el filtro es anual, ya que $b_{i\ell}/a_{i\ell}$ parece una cantidad “de la línea” y por tanto “del año de la línea”).

La formulación A, además, invita a una nota explícita: “el FAR es el vigente en el catastro 2024; el filtro es global, no anual”. Esa nota es exactamente el tipo de precisión conceptual que una formalización debe hacer. Con B, la nota es más difícil de escribir sin sonar artificial.

### 3. Modos de falla de cada opción

#### 3.1 Modos de falla de A (predial)

- **Infidelidad literal al paper**: el paper dice “líneas” (p. 6). Mitigación: nota al pie que declare la equivalencia. Costo: una línea de más en la nota.
- **Dependencia de la regla de asignación**: si en un paso futuro se cambia la regla proporcional, A deja de ser equivalente a lo que el paper hizo. Mitigación: declarar la equivalencia como condicional a la regla del Paso 2. Costo: una frase.
- **Coarse en predios mixtos**: si un predio tuviera FAR heterogéneo por uso (p. ej., vivienda + industria), el filtro predial no distinguiría. **Pero el SII asigna un único tipo de suelo por terreno no agrícola** (p. 4) y la regla proporcional produce FAR constante dentro del predio. La coarseza no surge en esta aplicación. Costo: nulo hoy, latente si se extendiera a otros catastros.
- **Riesgo de confundir predio con terreno**: el paper distingue ambos (p. 4). Mitigación: usar $\mathcal{P}$ y $A_i$ consistentemente, como ya está en la Nota 1.

#### 3.2 Modos de falla de B (por línea)

- **Independencia espuria entre líneas**: sugiere que un predio puede tener líneas dentro y fuera del filtro. Falso bajo los datos del paper, pero el lector no lo sabe.
- **Causalidad espuria**: sugiere una interpretación económica del FAR de línea que no existe.
- **Indirección**: obliga a reconstruir $b_{i\ell}/a_{i\ell}=B_i/A_i$ para entender el filtro.
- **Orden composicional artificial**: impone asignación → filtro, cuando el filtro es una condición sobre primitivas.
- **Opacidad temporal**: oculta que el filtro es global (2024), no anual.
- **Inconsistencia downstream**: si $SUN$ y $\Phi$ se definen como sumas sobre $\mathcal{P}$, un filtro por línea crea un desajuste que hay que resolver caso por caso en los Pasos 4–5.
- **No hay ningún modo de falla de B que A no tenga**: B no ofrece ninguna ventaja sustantiva, solo fidelidad literal. Y la fidelidad literal se recupera con una nota al pie.

### 4. Interacción con los pasos siguientes

| Paso | Con A (predial) | Con B (por línea) |
|---|---|---|
| **Paso 3** ($\kappa$, $\tau_{vida}$, $W$) | $\kappa$ actúa sobre $\mathcal{P}$; $\tau_{vida}$ y $W$ son predio-invariantes. Universo $\mathcal{P}_\kappa$ bien definido. | $\kappa$ actúa sobre $L_i$; hay que precisar que colapsa a $\mathcal{P}_\kappa$. |
| **Paso 4** ($SUN$, $\Phi$, identidades) | Sumas sobre $\mathcal{P}_\kappa$; identidades limpias. | Sumas sobre líneas; hay que agregar a predios antes de las identidades. |
| **Paso 5** ($BNUP_t$, contabilidad) | Un solo universo $\mathcal{P}_\kappa$ para $FUN$, $SUN$, $\varphi$, $\Phi$. | Posible desajuste entre el universo de $FUN$ y el de $\Phi$. |

### 5. La tensión interna del paper

El paper tiene una **tensión entre su texto literal y su razonamiento**:

- **Texto literal** (p. 6): “eliminar aquellos casos de líneas que contenían coeficientes de constructibilidad menores a 0.01 y 0.05”.
- **Razonamiento** (p. 6): “grandes predios industriales y logísticos”, “predios habitacionales en áreas rurales”, “casas de <100 m² en lotes de 2.000 m²”.

El ejemplo de la casa de $<100$ m² en lote de $2.000$ m² da FAR $=5\%$ **a nivel predial**, no a nivel de línea. El paper razona en predios aunque escriba “líneas”. La formalización debe resolver esa tensión en favor del razonamiento, no del texto literal. Eso es exactamente lo que hace A, con la nota al pie que preserva la trazabilidad al texto.

### 6. Conexión con tu preocupación por la redundancia

Tu objeción al “FUN bruto vs. FUN neto” era que un concepto con “neto” doble cae en redundancia conceptual. El filtro por línea es el mismo tipo de problema: **parece operar a un grano más fino, pero es algebraicamente idéntico a un filtro más grueso**. La fineza es aparente, no real. Mantener la formulación fina (B) introduce una distinción que no distingue, que es exactamente la redundancia que querés evitar en la nota. La formulación gruesa (A) dice lo que hace, sin capas espurias.

### 7. Tabla resumen

| Dimensión                            | A (predial)               | B (por línea)                  | Ventaja |
| ------------------------------------ | ------------------------- | ------------------------------ | ------- |
| Equivalencia numérica                | idéntica                  | idéntica                       | —       |
| Claridad ontológica                  | alta                      | baja                           | **A**   |
| Claridad causal                      | alta                      | baja                           | **A**   |
| Claridad interpretativa              | alta                      | baja (induce pregunta espuria) | **A**   |
| Claridad composicional               | alta                      | baja (orden artificial)        | **A**   |
| Visibilidad del filtro global (2024) | alta                      | baja                           | **A**   |
| Fidelidad literal al paper           | baja (mitigable con nota) | alta                           | **B**   |
| Downstream (Pasos 3–5)               | limpio                    | requiere parches               | **A**   |
| Riesgo de mala lectura               | bajo                      | alto                           | **A**   |

### 8. Recomendación y puntos de decisión

**Recomendación**: Opción A (predial), con nota al pie que declare la equivalencia y su condicionalidad a la regla de asignación del Paso 2, y con una frase que explicite que el FAR es el vigente en 2024 (filtro global, no anual).

**Puntos de decisión que necesito de vos**:

1. ¿A o B?
2. Si A: ¿la nota al pie incluye solo la equivalencia algebraica, o también la observación de que el paper razona en predios aunque escriba “líneas” (p. 6)?
3. Si A: ¿incluimos una frase explícita sobre el carácter global (2024) del filtro, o lo dejamos para el Paso 3?
4. Si A: ¿cuantificamos cuántos predios excluye cada $\kappa$? El paper no lo reporta; requeriría datos que no están en el texto. Mi sugerencia: dejarlo como “no reportado en el paper” y no inventar cifras.
5. ¿Querés que la decisión quede registrada en la Nota 2 con un apartado “Decisión de filtrado” que documente A, B y la equivalencia, o preferís que la nota solo muestre A sin discutir B?

Lenguaje Obsidian: OK. No avanzo al Paso 3 hasta que cierres estos cinco puntos.