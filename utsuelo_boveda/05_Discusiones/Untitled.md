## 5. Pregunta 4 en detalle — Condicionalidad a la regla proporcional

### 5.1 Qué se afirma

La regla $a_{i\ell}=A_i b_{i\ell}/B_i$ no es solo una asignación; es la **pieza que hace funcionar la micro-fundación**. Si se declara “condicional a la regla proporcional”, se está diciendo: todo lo que sigue vale si y solo si esa regla se mantiene.

### 5.2 Upstream — qué depende de ella

Cuatro resultados dependen directamente de la regla:

**(i) Conservación predial exacta**: $s_{i,2024}=\sum_\ell a_{i\ell}=A_i$. Si $a_{i\ell}$ no suma $A_i$, el ancla predial pierde su cota.

**(ii) Identidad stock-flujo línea a línea**: $s_{i\ell,t}=s_{i\ell,t-1}+f_{i\ell,t}$ requiere que $a_{i\ell}$ sea **invariante en el tiempo**. Si $a_{i\ell}$ dependiera de $t$ (p. ej., reasignación año a año), la identidad dejaría de valer y habría que reescribirla.

**(iii) Equivalencia FAR predial ↔ FAR línea**: $b_{i\ell}/a_{i\ell}=B_i/A_i$. Es exactamente la regla proporcional. Si se rompe, la equivalencia se rompe.

**(iv) Forma funcional del sesgo look-back**: $\beta_{i,t}=A_i\,\Delta B_i(t)(1/B_i(t)-1/B_i)$ es una consecuencia directa de (i)–(iii). Con otra regla, la forma cambia.

### 5.3 Downstream — qué se preserva y qué no

**Se preserva** con cualquier regla que cumpla (a) $a_{i\ell}$ invariante en $t$ y (b) $\sum_\ell a_{i\ell}=A_i$:

- La micro-fundación stock-flujo línea a línea.
- El ancla predial $s_{i,2024}=A_i$.
- La identidad puente $SUN_t^W=\Phi_t-\Phi_{t-W}+\sum D$.
- La identidad $SUN_t^W=SUN_{t-1}^W+FUN_t-FUN_{t-W}$.

**Se pierde** con cualquier regla que rompa (iii) o (iv):

- La equivalencia FAR predial ↔ FAR línea. No importa para la nota, porque ya usamos filtro predial, pero conviene no invocarla como justificación.
- La forma funcional específica del sesgo look-back.
- La interpretación “la cuota de la línea es la fracción de terreno que la línea ocupa proporcionalmente”.

### 5.4 Costo y beneficio de declarar la condicionalidad

**Costo**: una frase en la Nota 2 (“la equivalencia FAR predial ↔ FAR línea y la forma funcional de $\beta_{i,t}$ dependen de la regla proporcional; la micro-fundación stock-flujo, el ancla predial y la identidad puente se preservan bajo cualquier regla que mantenga $a_{i\ell}$ invariante y $\sum_\ell a_{i\ell}=A_i$”).

**Beneficio**: si en el futuro se cambia la regla (p. ej., ponderación por uso, por clase de suelo, por destino SII), la nota ya dice **qué se rompe y qué no**. Eso es valioso para un working paper que se presenta como contribución metodológica.

### 5.5 Implicancia para la reconceptualización en curso

Declarar la condicionalidad **refuerza** la jerarquía de dos niveles en lugar de debilitarla. La jerarquía es robusta: el predio sigue siendo el ancla, la línea sigue siendo la micro-fundación, aunque cambie la regla de asignación. Lo único que cambia es la **interpretación** de $a_{i\ell}$ y la forma del sesgo look-back. Eso es exactamente lo que una formalización debe hacer explícito.

---

## 6. Pregunta 5 en detalle — Carácter global (2024) del filtro

### 6.1 Qué se afirma

El filtro $\kappa$ usa $B_i/A_i$ **medido en el catastro 2024**, no el FAR del año $t$. El conjunto $\mathcal{P}_\kappa$ es único y fijo para toda la serie.

### 6.2 Upstream — qué depende de ello

**(i) Universo fijo**: $FUN_t$ para todos los $t$ se calcula sobre el mismo $\mathcal{P}_\kappa$. La serie es comparable en el tiempo porque el universo no cambia.

**(ii) Retroactividad**: un predio que en 1980 tenía FAR $<5\%$ pero que en 2024 tiene FAR $\ge 5\%$ **entra** a la serie completa, incluidos los años en que estaba subutilizado. Simétricamente, un predio que en 1980 tenía FAR alto pero que en 2024 tiene FAR bajo **sale** de la serie completa, incluidos los años en que estaba plenamente utilizado.

**(iii) Filtro no anual**: el filtro no se aplica año a año. Esto es una decisión de diseño, no una necesidad lógica.

### 6.3 Downstream — consecuencias

**Interpretación de la serie**: $FUN_t$ en años tempranos incluye contribuciones de predios que hoy son densos pero antes eran dispersos. Esto **infla** $FUN_t$ temprano respecto de un filtro año a año. A la inversa, excluye contribuciones de predios hoy dispersos que antes eran densos, lo que **deflacta** $FUN_t$ temprano. El signo neto es ambiguo, pero probablemente inflacionario porque la densificación es más común que la des-densificación.

**Relación con el sesgo look-back**: los Gráficos 2a–2b (p. 9) miden un componente de este sesgo (el que viene de reedificación entre catastros), pero **no** el componente del filtro. Son dos fuentes de error distintas: la reedificación es un problema de timing; el filtro global es un problema de selección de universo. La formalización debe distinguirlas.

**Robustez no reportada**: el paper no reporta el efecto del filtro global. Una prueba natural sería aplicar el filtro solo a la primera línea del predio y comparar. No está hecha.

**Datos faltantes**: el paper no reporta cuántos predios excluye cada $\kappa$. Esto es un vacío de datos, no de formalización.

### 6.4 Costo y beneficio de explicitarlo

**Costo**: una frase en la Nota 2 (“el FAR es el vigente en 2024; el filtro es global, no anual; la serie es comparable en el tiempo porque el universo es fijo, pero no es un filtro año a año”).

**Beneficio**:

- Evita que el lector interprete $B_i/A_i$ como una cantidad del año $t$.
- Distingue el sesgo del filtro del sesgo look-back de reedificación.
- Hace visible una decisión de diseño que, de otro modo, queda implícita en la notación.

### 6.5 Implicancia para la reconceptualización

La jerarquía de dos niveles **facilita** explicitar el filtro global: el filtro opera en el nivel 1 (predio, 2024) y es independiente del nivel 2 (líneas, año a año). Con la formulación por línea, el lector podría pensar que el filtro es anual porque $b_{i\ell}/a_{i\ell}$ parece una cantidad “de la línea”. La jerarquía elimina esa ambigüedad.

---

## 7. Preguntas para decidir

1. ¿Confirmás la re-constitución de Notas 1 y 2 tal como quedaron en las Secciones 3 y 4?
2. **Pregunta 4**: ¿declaramos la condicionalidad a la regla proporcional? Mi recomendación: sí, con la frase de la Sección 5.4.
3. **Pregunta 5**: ¿explicitamos el carácter global (2024) del filtro? Mi recomendación: sí, con la frase de la Sección 6.4.
4. ¿Ambas frases van en el cuerpo de la Nota 2 o como notas al pie?
5. Una vez cerradas 2 y 3, ¿avanzamos a la Pregunta 2 (benchmark ex-ante) y Pregunta 3 ($\beta_t$, $\rho_t$) del bloque original, o preferís reordenar?