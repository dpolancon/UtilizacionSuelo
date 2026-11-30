---
name: cable-a-tierra-utsuelo
description: >-
  Workspace-specific skill for the UtilizacionSuelo repository that translates
  formal land-utilization identities, SII cadastre rules, and empirical RM/GS
  results into minimal verifiable toy examples (1-3 parcels) and crisp
  territorial/economic intuitions. Use when the user asks for a "cable a tierra",
  "ejemplo concreto", "ejemplo numérico", "bajar a tierra", "intuición de este
  resultado", "explica en simple", "ilustra esta ecuación", or how to present a
  methodological point to the IP or in slides; also activate complementarily
  after dense formalizations or new empirical tables when interpretation is
  requested, or when the user asks to record a new project learning or
  specialization in this skill.
---

# Cable a Tierra · `cable-a-tierra-utsuelo`

Habilidad **específica y evolutiva del repositorio `UtilizacionSuelo`** (versionada en Git junto con la bóveda y los scripts del proyecto). Su función es tender un puente claro entre la formalización matemática (`F01`–`F03`, Avenida 4, métricas HISDAC) y la intuición urbana/catastral real del SII, **sin banalizar las ecuaciones ni violar la gobernanza epistémica** de `utsuelo_boveda/00_Gobernanza/`.

## Recursos internos (Progressive Disclosure)

Lee únicamente el archivo complementario que necesites para la consulta actual:

- **Banco de ejemplos concretos:** [ejemplos_canonicos_metodologia.md](./examples/ejemplos_canonicos_metodologia.md) — casos juguete (`EC-01` a `EC-07`+) verificados aritméticamente y conectados con cifras reales del SII `2026_2`.
- **Guía de intuiciones empíricas:** [guia_intuiciones_resultados_sii.md](./references/guia_intuiciones_resultados_sii.md) — claves interpretativas de resultados RM/GS/Nacional y trampas conceptuales frecuentes.
- **Bitácora evolutiva del repo:** [registro_aprendizajes_y_especializaciones.md](./references/registro_aprendizajes_y_especializaciones.md) — correcciones conceptuales, especializaciones metodológicas y estado vigente de decisiones `D1`–`D8`.

---

## Protocolo de salida ("Formato Cable a Tierra")

Al explicar una fórmula, regla catastral o resultado empírico, entrega **4 bloques concisos**:

1. **La pregunta en simple (1–2 líneas):** qué problema real del catastro SII o del mercado de suelo resuelve el concepto, sin jerga innecesaria.
2. **Ejemplo mínimo verificable (*toy example*):** 1 a 3 predios con números redondos (p. ej., lotes de $1.000\text{ m}^2$) en una tabla corta cuya aritmética pueda comprobarse mentalmente. Rotúlalo siempre como *ejemplo ilustrativo*.
3. **Intuición territorial / económica:** qué ocurre en la ciudad real (margen extensivo vs. intensivo, densificación, subutilización, expansión periurbana) y qué error de interpretación evita.
4. **Puente al dato real y límite del ejemplo:** cita la magnitud real verificada desde `outputs/summary_sii_2026_2.json` o `outputs/tables/*.csv` (indicando el archivo fuente) y aclara en 1 línea qué fenómeno **no** captura el ejemplo (p. ej., demolición total sin rastro en el catastro vigente).

### Modos de formato

Adapta la extensión al soporte que necesite el usuario:

- **Modo A — Chat / resolución de dudas (por defecto):** tabla mínima + intuición en menos de 20 líneas.
- **Modo B — Nota Obsidian:** bloque `> [!example] Cable a tierra` listo para pegar al pie de notas en `utsuelo_boveda/04_Formalizacion/` o `06_Literatura_HISDAC/`.
- **Modo C — Presentación / Beamer (`econ-slides`):** caja ultra-sintética (*"1 predio, 2 fechas, 1 conclusión"*) lista para diapositiva o reunión con el IP.

---

## Protocolo de Refinamiento y Especialización Continua

Esta skill crece acoplada al ciclo de vida del repositorio `UtilizacionSuelo`.

### Cuándo proponer o ejecutar un refinamiento
1. Al resolver una duda compleja con un ejemplo concreto nuevo que clarifica un mecanismo clave.
2. Al detectar o corregir una trampa conceptual o empírica (p. ej., utilización vs. depreciación; rural no agrícola vs. agrícola; códigos SII vs. CUT).
3. Al cerrarse o modificarse decisiones con el IP (`D1`–`D8` en `utsuelo_boveda/07_Reunion_IP/00_Interfaz_Reunion_IP.md` o `00_Gobernanza/06 - Registro de decisiones y pendientes.md`).
4. Al sumar nuevas especializaciones del proyecto (p. ej., `F03`, grilla $1\times 1\text{ km}$ e índice `IPU`, geocodificación, cortes catastrales 2018/2024, análisis por destino o contraste entre avenidas).

### Dónde escribir cada tipo de aprendizaje (mantén `SKILL.md` < 150 líneas)

| Tipo de aprendizaje | Archivo destino | Regla |
|---|---|---|
| Nuevo *toy example* / analogía numérica | [ejemplos_canonicos_metodologia.md](./examples/ejemplos_canonicos_metodologia.md) | Añadir como `EC-XX` con fecha, tabla verificable y nota origen. |
| Nueva intuición empírica o trampa de lectura | [guia_intuiciones_resultados_sii.md](./references/guia_intuiciones_resultados_sii.md) | Añadir bajo la sección correspondiente citando el archivo en `outputs/`. |
| Corrección conceptual, acuerdo IP o especialización | [registro_aprendizajes_y_especializaciones.md](./references/registro_aprendizajes_y_especializaciones.md) | Añadir como `APR-XXX` con fecha, trazabilidad y estado de gobernanza. |
| Cambio de protocolo, modos o disparadores | Este archivo (`SKILL.md`) | Solo editar cuando cambie la mecánica operativa de la skill. |

### Regla de consentimiento y trazabilidad
- Salvo solicitud directa del usuario (*"registra este aprendizaje en `cable-a-tierra-utsuelo`"*), **propón** primero la actualización en 1–2 líneas antes de editar los archivos de la skill.
- **No sobrescribas silenciosamente** aprendizajes previos: si un criterio cambia (p. ej., una decisión del IP reemplaza una convención anterior), conserva la entrada previa marcada como `reemplazado_por: APR-XXX`.

---

## Reglas de higiene epistémica y verificación

1. **Separación estricta juguete vs. dato real:** nunca mezcles cifras ilustrativas con estadísticas del SII sin rotular explícitamente cuál es cuál.
2. **Cero fabricación:** toda cifra empírica citada debe verificarse en `outputs/` o `utsuelo_boveda/`. Si un insumo aún no existe en el repo (p. ej., corte catastral 2018 o coordenadas geocodificadas), decláralo explícitamente.
3. **Respeto a `utsuelo_boveda/00_Gobernanza/`:** separa siempre *procedencia*, *verificación* y *adopción de equipo*. Nunca presentes una opción abierta o preliminar como acuerdo cerrado del IP.
4. **Chequeo aritmético:** antes de presentar un nuevo ejemplo numérico, comprueba que todas las sumas, cocientes ($\text{FAR}$, $a_{i\ell}$, $R_{t_0}^{\mathrm{intra}}$, $u_t$) y porcentajes cierren exactamente.
