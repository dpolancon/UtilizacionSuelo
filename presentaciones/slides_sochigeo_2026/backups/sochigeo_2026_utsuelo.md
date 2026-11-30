# Respaldo Markdown · Ponencia SOCHIGEO 2026

## 0. Lámina 0

\titlepage

## 1. \KeyQuestion

\medskip
  **Por qué importa:**
  \begin{itemize}\setlength{- sep}{0.45em}
    - Las coberturas satelitales mezclan espacio público (BNUP) y huella techada con suelo transable.
    - Evaluar el mercado del suelo requiere medir el terreno predial comercializable ex-post (1940--2025).
  \end{itemize}

  \medskip
  **Qué exige medirlo bien:**
  \begin{itemize}\setlength{- sep}{0.45em}
    - Distinguir transición de estado del recurso suelo ($LV \leftrightarrow LU$) frente a depreciación edilicia.
    - Reconciliar la unidad predial con líneas tributarias de distinta fecha en el Catastro SII \texttt{2026-2}.
  \end{itemize}
  \medskip
  \graycite{(OCDE '15; Leyk--Uhl '18; Uhl et al.\ '21; Catastro SII BRORGA2441 2026-2)}

## 2. Este trabajo

\medskip
  Reconstruimos el flujo anual ($FUN_t$) y stock ($SUN_t$) sobre \RMRolesTotal{} roles en RM (1940--2025).
  \bigskip
  \begin{enumerate}\setlength{- sep}{0.85em}
    - **Desplazamiento regional:** \ResultHeadlineSlide
      \vspace{0.12em}
      \begin{itemize}\setlength{- sep}{0.32em}
        - En 2026 el Gran Santiago alcanza \GSUtilRecentPct{} de utilización frente a \RMUtilRecentPct{} en la RM.
      \end{itemize}
    - **Contabilidad fija y temporalidad:** \ResultSupportSlide
      \vspace{0.12em}
      \begin{itemize}\setlength{- sep}{0.32em}
        - Reconcilia el stock acumulado frente a la ventana móvil de 40 años (\GSThetaEighty{} a \GSThetaTwentyFive{} en GS).
      \end{itemize}
  \end{enumerate}
  \bigskip
  **Implicación:** \ResultImplicationSlide

## 3. Hoja de ruta

\medskip
  \begin{enumerate}\setlength{- sep}{1.55em}
    - Datos SII \texttt{2026-2}, unidad predial y nomenclatura efectiva
    - Potencial fijo $LN$ y subcuenta de suelo subutilizado $LS_t(\kappa)$
    - Flujos regionales, ventana móvil y transformación de destinos
    - Inicialización en 1980, futuras investigaciones y conclusiones
  \end{enumerate}

## 4. El catastro SII opera en dos niveles sobre el continuo no agrícola

\framesubtitle{Catastro SII BRORGA2441 2026-2; 54 códigos SII en RM (52 comunas) y 36 en Gran Santiago}
  \medskip
  \begin{itemize}\setlength{- sep}{0.48em}
    - **Universo no agrícola:** \RMLNTotal{} de potencial efectivo $LN$ en RM (\GSLNTotal{} en GS; \RMRestoLNTotal{} en resto RM).
      \begin{itemize}- \RMLURuralPct{} del suelo construido en RM está en área rural no agrícola ($R$), sin equivaler a uso agrícola.\end{itemize}
    - **Copropiedades y filtro:** Unidades con terreno cero consolidan en su rol matriz \texttt{9xxxx}; filtro $\mathcal{P}_\kappa=\{i: B_i/A_i\ge\kappa\}$.
      \begin{itemize}- Bajo asignación proporcional $a_{i\ell}=A_i b_{i\ell}/B_i$, el filtro predial ($\kappa=0{,}01$ central) coincide con el filtro por línea.\end{itemize}
    - **Convención de nombres:** $FUN_t$, $SUN_t$ y $FAC_t^{40}$ miden suelo **efectivo** (ex-BNUP); **neto** se reserva a demoliciones ($\varphi_t,\Phi_t$).
  \end{itemize}
  \hypertarget{main:datos}{}
  \PlaceNav{\hyperlink{app:dotaciones}{\beamergotobutton{Dotaciones y NBY}}\;\hyperlink{app:tabla1}{\beamergotobutton{Auditoría Tabla 1}}}

## 5. Mantener el potencial fijo visibiliza suelo subutilizado

\framesubtitle{Partición $LN = LU_t(\kappa) + LV_W + LS(\kappa) + \mathrm{NBY}$; tasas $u_t$ sobre $LN$ fijo vs.\ $LN(\kappa)$}
  \centering
  \includegraphics[width=0.92\textwidth, height=0.52\textheight, keepaspectratio]{fig09_d4_subcuenta_LS_y_tasas_u.png}
  \vspace{0.25em}
  \begin{CableBox}{1 predio · 2 fechas · 1 conclusión ($\kappa=0{,}05$)}
    Un lote de $10.000\,\mathrm{m}^2$ con galpón de $200\,\mathrm{m}^2$ ($\mathrm{FAR}=0{,}02$) construido en **1995** y vigente en **2026** no desaparece de la ciudad: pasa a $LS(0{,}05)$ (\RMLSkZeroFiveHa{} en RM, \RMLSkZeroFiveRuralPct{} rural) y evita inflar $u_{2026}$ en $+13{,}58\text{ pp}$.
  \end{CableBox}
  \hypertarget{main:subutil}{}
  \PlaceNav{\hyperlink{app:diag}{\beamergotobutton{Diagnósticos y graduación}}}

## 6. El flujo de utilización se desplazó fuera del Gran Santiago

\framesubtitle{Flujo de Utilización Efectivo (FUN, ha/año), GS vs.\ RM, 1940--2025 ($\kappa=0$ y $\kappa=0{,}01$)}
  \centering
  \includegraphics[width=0.95\textwidth, height=0.61\textheight, keepaspectratio]{fig04_fun_gs_vs_rm.png}
  \TakeawayWithNav{La RM sostiene \FUNRMRecent{} en 2020--25 ($\kappa=0{,}01$), pero la razón \textcolor{cGS}{GS}/\textcolor{cRM}{RM} cae de \RatioSixties{} (1960--69) a \RatioRecent{} (\FUNGSRecent{} en GS).}
  \hypertarget{main:fun}{}
  \PlaceNav{\hyperlink{app:kappa}{\beamergotobutton{Tabla 2 y filtros FAR}}}

## 7. Una ventana móvil de 40 años subestima el stock acumulado

\framesubtitle{GS y RM, 1980--2025 ($\kappa=0{,}01$): flujo acumulado 40 años ($FAC_t^{40}$) vs.\ stock observado ($SUN_t^{\mathrm{obs}}$)}
  \centering
  \includegraphics[width=0.92\textwidth, height=0.52\textheight, keepaspectratio]{fig05_sun_gs_vs_rm_w40_vs_obs.png}
  \vspace{0.25em}
  \begin{CableBox}{1 predio · 2 fechas · 1 conclusión (cobertura $\theta_t^{40}=FAC_t^{40}/SUN_t^{\mathrm{obs}}$)}
    Un edificio de $800\,\mathrm{m}^2$ en lote de $1.000\,\mathrm{m}^2$ levantado en **1975** y activo en **2025** cumple 50 años y sale de $FAC^{40}$ sin demolerse ni «depreciarse el suelo»: por ello $\theta_{t,\mathrm{GS}}^{40}$ cae de \GSThetaEighty{} (1980) a \GSThetaTwentyFive{} (2025).
  \end{CableBox}

## 8. El suelo logístico duplica su participación entre 1980 y 2025

\framesubtitle{Stock efectivo observado ($SUN_t^{\mathrm{obs}}$, $\kappa=0{,}01$) en los principales destinos SII de la RM}
  \vspace{4pt}
  \centering
  \begin{threeparttable}
    \small
    \begin{tabular}{lrrrrr}
      \toprule
      Destino SII (RM) & $SUN_{1980}$ (ha) & \
      \midrule
      Habitacional (H) & 12.682,1 & 73,10 & 51.127,5 & 71,12 & $-1,98$ \\
      **Bodega y almacenaje (L)** & **677,5** & **3,91** & **5.780,8** & **8,04** & **$+4,14$** \\
      Industria (I) & 859,1 & 4,95 & 3.892,8 & 5,42 & $+0,46$ \\
      Comercio (C) & 718,6 & 4,14 & 2.875,3 & 4,00 & $-0,14$ \\
      Educación y cultura (E) & 932,1 & 5,37 & 2.755,3 & 3,83 & $-1,54$ \\
      Estacionamiento (Z) & 97,1 & 0,56 & 1.034,0 & 1,44 & $+0,88$ \\
      Otros 8 destinos tabla 3 & 1.381,6 & 7,97 & 4.422,5 & 6,15 & $-1,82$ \\
      \midrule
      Total 14 destinos & 17.348,3 & 100,00 & 71.888,2 & 100,00 & 0,00 \\
      \bottomrule
    \end{tabular}
    \begin{tablenotes}\scriptsize
      - Fuente: Catastro SII \texttt{2026-2} (\texttt{tabla3\_sun\_destinos\_1980\_2023\_2025.csv}, excluye destino V: 2.824,6 ha en 2023).
    \end{tablenotes}
  \end{threeparttable}
  \TakeawayWithNav{Mientras vivienda y educación ceden peso relativo, bodegaje más que duplica su cuota territorial en la RM.}
  \hypertarget{main:destinos}{}
  \PlaceNav{\hyperlink{app:gsdest}{\beamergotobutton{Flujos GS por destino}}}

## 9. La activación en predios multi-año explica 12,4\% del flujo en GS

\framesubtitle{Crecimiento logarítmico 1980--2025 ($\kappa=0{,}01$) bajo cuatro reglas de inicialización}
  \centering
  \includegraphics[width=0.92\textwidth, height=0.52\textheight, keepaspectratio]{fig06_ln_growth_sensitivity.png}
  \vspace{0.25em}
  \begin{CableBox}{1 predio · 2 fechas · 1 conclusión ($72{,}5\
    Un terreno de $1.000\,\mathrm{m}^2$ con $200\,\mathrm{m}^2$ en **1970** y $800\,\mathrm{m}^2$ en **2010** registra $200\,\mathrm{m}^2$ en $SUN^{\mathrm{prop}}_{1980}$ y $1.000\,\mathrm{m}^2$ en $SUN^{\mathrm{prim}}_{1980}$ ($y_i^{\min}$): la brecha $R^{\mathrm{intra}}_{1980}$ (\GSRIntraHa{} en GS) acota la activación escalonada sin alterar $\Delta SUN_t=FUN_t$.
  \end{CableBox}
  \hypertarget{main:init}{}
  \PlaceNav{\hyperlink{app:init}{\beamergotobutton{Matriz de inicialización}}}

## 10. Futuras investigaciones

\framesubtitle{Extensiones teóricas y longitudinales acordadas para las siguientes etapas del proyecto}
  \medskip
  \begin{enumerate}\setlength{- sep}{0.95em}
    - **Márgenes extensivo e intensivo de densificación:** no se adopta en la estimación actual.
      \begin{itemize}\setlength{- sep}{0.32em}
        - Exige formalizar por separado el stock de incorporación predial ($SUN^{\mathrm{prim}}$) y el flujo de densificación ($\Delta\mathrm{FAR}$).
      \end{itemize}
    - **Panel longitudinal multi-catastro para demoliciones:** superar el corte único del catastro SII.
      \begin{itemize}\setlength{- sep}{0.32em}
        - Integrar todas las bases históricas disponibles para identificar demoliciones sin reemplazo ($LU \to LV$) y reedificaciones ($LU \to LU$).
      \end{itemize}
    - **Desagregación espacial en grilla $1\times 1\,\mathrm{km**$:} pendiente de base geocodificada y auditoría de Tabla 1.
      \begin{itemize}\setlength{- sep}{0.32em}
        - Agregar predios efectivos a celdas métricas con control geométrico mediante el índice \texttt{IPU}.
      \end{itemize}
  \end{enumerate}

## 11. Conclusión

\medskip
  \begin{itemize}\setlength{- sep}{0.95em}
    - **El flujo efectivo de la RM sigue en \FUNRMRecent, pero el Gran Santiago bajó de \RatioSixties{** a \RatioRecent{} del total.}
    - **Rigor contable y temporal:** mantener fijo $LN$ visibiliza \RMLSkZeroFiveHa{} subutilizadas ($\kappa=0{,}05$) y separa el stock $SUN^{\mathrm{obs}}$ de la ventana $FAC^{40}$.
  \end{itemize}
  \bigskip
  **Implicación:** \ResultImplicationSlide

## 12. Lámina 12

\centering\vfill{\Huge\bfseries Apéndice}\vfill

## 13. Dotaciones de suelo potencial y cuenta sin fecha (NBY)

\hypertarget{app:dotaciones}{}
  \framesubtitle{Catastro SII \texttt{2026-2} (hectáreas; $\kappa=0{,}01$ y $\kappa=0{,}05$)}
  \vspace{4pt}
  \centering
  \resizebox{0.94\textwidth}{!}{
  \begin{threeparttable}
    \begin{tabular}{lrrrr}
      \toprule
      Categoría de suelo (ha) & Gran Santiago & RM Resto & RM Total & Nacional \\
      \midrule
      $LU$ con líneas ($\kappa=0$) & 48.237,9 & 36.785,3 & 85.023,2 & 513.099,3 \\
      $LU$ sin líneas fechadas (NBY, no-$W$) & 4.530,2 & 2.233,4 & 6.763,6 & 81.482,2 \\
      Sitios eriazos $LV_W$ (destino $W$) & 9.414,5 & 21.763,2 & 31.177,6 & 1.076.400,3 \\
      \midrule
      **Potencial neto no agrícola $LN$ ($L_1$)** & **62.182,4** & **60.780,8** & **122.963,2** & **1.670.967,3** \\
      Subutilizado $LS(0{,}01)$ & 3.015,2 & 6.970,2 & 9.985,4 & 223.009,8 \\
      Subutilizado $LS(0{,}05)$ & 7.076,6 & 20.687,5 & 27.764,2 & 332.393,3 \\
      Potencial filtrado $LN(0{,}01)$ ($L_4$) & 59.167,2 & 53.810,6 & 112.977,8 & 1.447.957,5 \\
      Suelo agrícola total (fuera de $LN$) & 146.667,2 & 1.280.246,9 & 1.426.914,1 & 54.520.887,5 \\
      \bottomrule
    \end{tabular}
    \begin{tablenotes}\footnotesize
      - Fuente: \texttt{outputs/tables/dotaciones\_potencial\_suelo\_2026\_2.csv}.
    \end{tablenotes}
  \end{threeparttable}}
  \TakeawayWithNav{Gran Santiago y RM Resto tienen casi el mismo $LN$, pero RM Resto concentra el 69,8\
  \PlaceNav{\hyperlink{main:datos}{\beamerreturnbutton{Volver}}}

## 14. Sensibilidad de flujos a los umbrales de constructibilidad

\hypertarget{app:kappa}{}
  \framesubtitle{FUN RM 1940--2025 bajo $\kappa=0$, $\kappa=0{,}01$ y $\kappa=0{,}05$ (Gráfico 1 actualizado)}
  \centering
  \includegraphics[width=0.86\textwidth, height=0.58\textheight, keepaspectratio]{fig01_fun_rm_far_filters.png}
  \TakeawayWithNav{En 2020--25 la razón GS/RM es idéntica (0,31) bajo $\kappa=0$ y $\kappa=0{,}01$; el umbral 5\
  \PlaceNav{\hyperlink{main:fun}{\beamerreturnbutton{Volver}}}

## 15. Flujos anuales habitacionales y no habitacionales en Gran Santiago

\hypertarget{app:gsdest}{}
  \framesubtitle{FUN GS por destino ($\kappa=0{,}01$, 1940--2025; Figuras 7 y 8 actualizadas)}
  \centering
  \begin{columns}[T]
    \begin{column}{0.48\textwidth}
      \centering
      \includegraphics[width=\textwidth, height=0.54\textheight, keepaspectratio]{fig07_fun_gs_total_vs_hab.png}
    \end{column}
    \begin{column}{0.48\textwidth}
      \centering
      \includegraphics[width=\textwidth, height=0.54\textheight, keepaspectratio]{fig08_fun_gs_no_hab_destinos.png}
    \end{column}
  \end{columns}
  \TakeawayWithNav{El descenso reciente del FUN en GS alcanza tanto al uso habitacional como a los destinos comerciales e industriales.}
  \PlaceNav{\hyperlink{main:destinos}{\beamerreturnbutton{Volver}}}

## 16. Diagnósticos formales, filtro dinámico y graduación en LS

\hypertarget{app:diag}{}
  \framesubtitle{Cobertura $\theta_t^{40}$, sesgo \textit{look-back} $\rho_t$ y contraste con filtro FAR anual acumulado}
  \centering
  \includegraphics[width=0.90\textwidth, height=0.56\textheight, keepaspectratio]{fig_diag_sesgos_y_potencial.png}
  \TakeawayWithNav{En RM, \RMGradUnitsFive{} predios (5.658,5 ha) bajo $\kappa=0{,}05$ empezaron subutilizados y graduaron luego a $\mathcal{P}_{0{,}05}$.}
  \PlaceNav{\hyperlink{main:subutil}{\beamerreturnbutton{Volver}}}

## 17. Sensibilidad del stock inicial a distintos años base y cotas

\hypertarget{app:init}{}
  \framesubtitle{Cortes $t_0 \in \{1940, 1946, 1980\}$ con $\kappa=0{,}01$ (RM y GS)}
  \vspace{4pt}
  \centering
  \resizebox{0.93\textwidth}{!}{
  \begin{threeparttable}
    \begin{tabular}{lrrrrrrr}
      \toprule
      Escala / $t_0$ & $SUN_{t_0}^{\mathrm{prop}}$ & $SUN_{t_0}^{\mathrm{prim}}$ & $FAC_{t_0}^{40}$ & $\hat{\Phi}_{t_0}(0{,}7\
      \midrule
      GS · 1940 & 2.087,9 & 3.163,5 & 1.942,8 & 3.820,1 & 2,49\
      GS · 1946 & 2.698,2 & 3.979,8 & 2.494,3 & 4.733,0 & 3,01\
      **GS · 1980** & **14.573,3** & **18.367,6** & **12.485,4** & **20.132,3** & **\GSRIntraPct** & **\GSLnProp** & **\GSLnPrim** \\
      \midrule
      RM · 1940 & 2.807,4 & 4.226,9 & 2.567,6 & 5.136,5 & 1,97\
      RM · 1946 & 3.525,1 & 5.186,2 & 3.188,8 & 6.183,5 & 2,32\
      **RM · 1980** & **17.791,6** & **22.399,2** & **14.984,2** & **24.578,1** & **8,05\
      \bottomrule
    \end{tabular**
    \begin{tablenotes}\footnotesize
      - Fuente: \texttt{outputs/tables/sensibilidad\_inicializacion\_SUN\_t0.csv} (hectáreas y tasas logarítmicas a 2023).
    \end{tablenotes}
  \end{threeparttable}}
  \TakeawayWithNav{Las cotas de reedificación $\hat{\Phi}_t(\lambda)$ y $SUN^{\mathrm{prim}}$ acotan el rango histórico de los predios sobrevivientes.}
  \PlaceNav{\hyperlink{main:init}{\beamerreturnbutton{Volver}}}

## 18. Auditoría forense de la Tabla 1 de geocodificación

\hypertarget{app:tabla1}{}
  \framesubtitle{Reconciliación contable de Tabla 1 (p.\ 6) frente al desglose de roles SII \texttt{2026-2} en RM}
  \vspace{4pt}
  \centering
  \resizebox{0.92\textwidth}{!}{
  \begin{threeparttable}
    \begin{tabular}{lrrl}
      \toprule
      Partida auditada & Registros & \
      \midrule
      Localizados (ArcGIS + MyMaps + Manual) & 3.172.662 & 98,74\
      Faltantes impresos en Tabla 1 & 3.421 & 0,11\
      Faltantes reales ($3.213.046 - 3.172.662$) & 40.384 & 1,26\
      **Discrepancia omitida en tabla** & **36.963** & **1,15\
      \midrule
      Roles RM totales en SII \texttt{2026-2** & \RMRolesTotal & 116,02\
      \bottomrule
    \end{tabular}
    \begin{tablenotes}\footnotesize
      - Fuente: \texttt{outputs/tables/d7\_auditoria\_tabla1\_y\_roles\_rm.csv}. Brecha de 310.886 frente a 3.523.932 predios en texto p.\ 6.
    \end{tablenotes}
  \end{threeparttable}}
  \TakeawayWithNav{La discrepancia no altera las series agregadas no espaciales, pero exige controlar sesgos periféricos al geocodificar.}
  \PlaceNav{\hyperlink{main:datos}{\beamerreturnbutton{Volver}}}
