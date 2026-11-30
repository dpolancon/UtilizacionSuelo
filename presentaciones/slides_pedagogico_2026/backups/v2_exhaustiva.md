# v2_exhaustiva

`latex
% !TeX program = xelatex
% !TeX encoding = UTF-8
% Version 2 (Exhaustiva): 60 min totales (~46,5 min exposicion + ~13,5 min preguntas)
% Portada + 27 laminas centrales (promueve Diptico 4b Phi_hat y Diptico 5b beta/rho) + 6 apendices (A1-A6)
\documentclass[11pt, aspectratio=169]{beamer}
\input{preamble_pedagogico.tex}

\begin{document}

% ---------------------------------------------------------------- 0. Portada
\begin{frame}[plain]
  \titlepage
\end{frame}
\addtocounter{framenumber}{-1}

% ---------------------------------------------------------------- 1. Pregunta clave
\begin{frame}[t]{\KeyQuestion}
  \medskip
  \RunIn{Por qué las imágenes satelitales no bastan:}
  \begin{itemize}\setlength{\itemsep}{0.45em}
    \item Confunden espacio público (BNUP: calles, plazas) y techos con suelo transable.
    \item Medir el mercado exige aislar el terreno predial comercializable ex-post (1940--2025).
  \end{itemize}

  \medskip
  \RunIn{Qué exige medirlo con rigor económico:}
  \begin{itemize}\setlength{\itemsep}{0.45em}
    \item Separar \KeyIdea{transición de estado} ($LV \leftrightarrow LU$) frente a depreciación de estructuras.
    \item Articular el predio catastral con sus líneas constructivas vigentes en SII \texttt{2026-2}.
  \end{itemize}
  \medskip
  \graycite{(OCDE '15; Leyk--Uhl '18; Uhl et al.\ '21; Catastro SII BRORGA2441 2026-2)}
\end{frame}

% ---------------------------------------------------------------- 2. Este trabajo
\begin{frame}{Este trabajo}
  \medskip
  Reconstruimos el flujo anual ($FUN_t$) y stock ($SUN_t^{\mathrm{obs}}$) sobre \RMRolesTotal{} roles en RM (1940--2025).
  \bigskip
  \begin{enumerate}\setlength{\itemsep}{0.75em}
    \item \KeyIdea{Desplazamiento regional:} \ResultHeadlineSlide
      \vspace{0.12em}
      \begin{itemize}\setlength{\itemsep}{0.30em}
        \item En 2026 el Gran Santiago alcanza \GSUtilRecentPct{} de utilización frente a \RMUtilRecentPct{} en la RM.
      \end{itemize}
    \item \textbf{Contabilidad fija y sesgos retrospectivos:} \ResultSupportSlide
      \vspace{0.12em}
      \begin{itemize}\setlength{\itemsep}{0.30em}
        \item Derivamos además la cota de reedificación $\hat{\Phi}_t(\lambda)$ y el sesgo \textit{look-back} exacto ($\beta_{i,t},\rho_t$).
      \end{itemize}
  \end{enumerate}
  \bigskip
  \textbf{Implicación:} \ResultImplicationSlide
\end{frame}

% ---------------------------------------------------------------- 3. Hoja de ruta
\begin{frame}{Hoja de ruta}
  \medskip
  \begin{enumerate}\setlength{\itemsep}{1.35em}
    \item Primitivas catastrales SII, jerarquía predial y copropiedades
    \item Potencial neto fijo $LN$ y subcuenta de suelo subutilizado $LS_t(\kappa)$
    \item Flujo $FUN_t$, stock $SUN_t^{\mathrm{obs}}$, ventana $FAC_t^{40}$ y cota de reedificación $\hat{\Phi}_t(\lambda)$
    \item Avenida 4, sesgo look-back ($\beta_{i,t},\rho_t$) y agenda futura
  \end{enumerate}
\end{frame}

% ---------------------------------------------------------------- 4. Continuo no agricola
\begin{frame}[t]{El continuo no agrícola del SII no equivale a suelo urbano}
  \framesubtitle{Catastro SII BRORGA2441N 2026-2; 54 códigos SII en RM (52 comunas) y 36 en Gran Santiago}
  \medskip
  \begin{itemize}\setlength{\itemsep}{0.55em}
    \item \RunIn{Dominio no agrícola:} \RMLNTotal{} de potencial efectivo $LN$ en RM (\GSLNTotal{} en GS; \RMRestoLNTotal{} en resto RM).
      \begin{itemize}\item Se excluye el suelo agrícola (\RMAgricHa{} en RM), preservando todo el continuo $U/E/R$.\end{itemize}
    \item \RunIn{Trampa rural vs.\ agrícola:} \RMLURuralPct{} del suelo construido en RM (\RMLURuralHa{}) está en área rural no agrícola ($R$).
      \begin{itemize}\item Allí se localizan parcelaciones habitacionales de baja densidad y grandes nodos logísticos.\end{itemize}
    \item \RunIn{Códigos SII $\neq$ CUT INE:} Santiago se divide en tres códigos internos (\texttt{13101}, \texttt{13134}, \texttt{13135}).
  \end{itemize}
  \hypertarget{main:datos}{}%
  \PlaceNav{\hyperlink{app:dotaciones}{\beamergotobutton{Dotaciones y NBY}}\;\hyperlink{app:tabla1}{\beamergotobutton{Auditoría Tabla 1}}}
\end{frame}

% ---------------------------------------------------------------- 5. Diccionario catastral maestro
\begin{frame}{Diccionario catastral: del predio físico al agregado}
  \framesubtitle{Tiempo 1 maestro: significado físico y económico de cada índice y símbolo antes de operar}
  \vspace{2pt}
  \centering
  \resizebox{0.97\textwidth}{!}{%
  \begin{tabular}{lll}
    \toprule
    Nivel & Símbolos & Significado catastral y económico exacto (suelo ex-BNUP) \\
    \midrule
    \textbf{Micro} & $i\in\mathcal{P}_\kappa,\;\ell\in L_i$ & Predio no agrícola elegible (consolidado \texttt{9xxxx}) y su línea constructiva $\ell$. \\
    & \textcolor{cEff}{$A_i$},\; $b_{i\ell},\; B_i,\; y_{i\ell}$ & Terreno efectivo ex-BNUP ($A_i$), $\mathrm{m}^2$ edificados de línea ($b_{i\ell}$), suma $B_i$ y año ($y_{i\ell}$). \\
    \midrule
    \textbf{Stock} & $LN,\;$ \textcolor{cEff}{$LU_t(\kappa)$},\; $LV_W$ & Potencial no agrícola fijo ($LN$), suelo ocupado en $t$ ($LU_t$) y sitios eriazos (\texttt{W}). \\
    & \textcolor{cSub}{$LS_t(\kappa)$},\; $\mathrm{NBY}$ & Subutilizado ($0 < B_i/A_i < \kappa$) y predios no-\texttt{W} sin año de construcción (\texttt{NBY}). \\
    \midrule
    \textbf{Efectivo} & \textcolor{cEff}{$FUN_t,\; SUN_t^{\mathrm{obs}}$} & Flujo anual y stock acumulado observado sobre suelo comercializable efectivo. \\
    & \textcolor{cWindow}{$FAC_t^{40}$},\; \textcolor{cPrim}{$SUN_t^{\mathrm{prim}},\; R_{t_0}^{\mathrm{intra}}$} & Ventana móvil 40 años; cota de primera obra ($y_i^{\min}$) y activación pos-$t_0$. \\
    \midrule
    \textbf{Neto / Sesgo} & \textcolor{cNet}{$\varphi_t,\; \Phi_t,\; \hat{\Phi}_t(\lambda)$},\; $\beta_{i,t},\rho_t$ & Objetos \textbf{netos de demoliciones}, cota de reedificación y sesgo \textit{look-back}. \\
    \bottomrule
  \end{tabular}}
  \Takeaway[0.55em]{La misma clave de colores rige toda la sesión: \textcolor{cEff}{efectivo}, \textcolor{cSub}{subutilizado}, \textcolor{cPrim}{primera obra} y \textcolor{cNet}{neto/ventana}.}
\end{frame}

% ---------------------------------------------------------------- 6. Diptico 1A: Jerarquia predial
\begin{frame}[t]{La asignación proporcional unifica filtro predial y lineal}
  \framesubtitle{Jerarquía de dos niveles (\texttt{D1-A/B} y \texttt{D2-A}): unidad física consolidada y asignación de terreno}
  \vspace{2pt}
  \[
    \mathcal{P}_\kappa = \Big\{ i \in \mathcal{P} :
      \underbrace{\frac{{\color<2>{cHighlight} B_i}}{{\color<2>{cHighlight} A_i}}}_{\text{FAR predial}} \ge {\color<2>{cHighlight}\kappa}
    \Big\},
    \qquad
    {\color<3>{cHighlight}\textcolor{cEff}{a_{i\ell}} = \textcolor{cEff}{A_i}\,\frac{b_{i\ell}}{B_i}}
    \;\Longrightarrow\;
    \underbrace{\frac{b_{i\ell}}{\textcolor{cEff}{a_{i\ell}}} \equiv \frac{B_i}{\textcolor{cEff}{A_i}}}_{\text{FAR uniforme en } L_i}
  \]
  \vspace{-0.2em}
  \begin{overlayarea}{\textwidth}{0.36\textheight}
    \only<1|handout:0>{%
      \begin{DictBox}{Tiempo 1 · Primitivas en esta ecuación}
        $\mathcal{P}$: predios no agrícolas consolidando departamentos de área cero sobre su rol matriz bien común \texttt{9xxxx}.\\
        $A_i$: terreno efectivo ex-BNUP; $B_i=\sum_{\ell\in L_i}b_{i\ell}$: total edificado; $\kappa\in\{0;\,0{,}01;\,0{,}05\}$: umbral mínimo FAR.
      \end{DictBox}}
    \only<2|handout:0>{%
      \begin{DictBox}{Paso 1 · Elegibilidad en el nivel predio (\texttt{D1-A}, p.\ 5)}
        El filtro $\mathcal{P}_\kappa$ evalúa el coeficiente de constructibilidad total $B_i/A_i$ en el catastro vigente.\\
        Un sitio solo entra al universo activo si su edificación acumulada supera el umbral $\kappa$ ($\kappa=0{,}01$ central).
      \end{DictBox}}
    \only<3|handout:1>{%
      \begin{DictBox}{Paso 2 · Equivalencia predial--lineal y reconciliación p.\ 5 vs.\ p.\ 6 (\texttt{D1-B})}
        Bajo asignación proporcional $a_{i\ell}=A_i b_{i\ell}/B_i$, cada línea hereda exactamente el mismo FAR del lote ($b_{i\ell}/a_{i\ell}\equiv B_i/A_i$).\\
        Así la p.\ 5 define el universo elegible (predio) y la p.\ 6 define el calendario de ingreso (líneas).
      \end{DictBox}}
  \end{overlayarea}
  \hypertarget{main:jerarquia}{}%
  \PlaceNav{\hyperlink{app:diag}{\beamergotobutton{Diagnósticos y D1-C}}}
\end{frame}

% ---------------------------------------------------------------- 7. Diptico 1B: EC-04 + EC-03
\begin{frame}{Consolidar al paño matriz evita multiplicar el terreno}
  \framesubtitle{Tiempo 3 · Cable a tierra (\texttt{EC-04} y \texttt{EC-03}): edificio en copropiedad (\texttt{9xxxx}) y predios de 1 línea}
  \vspace{4pt}
  \centering
  \resizebox{0.95\textwidth}{!}{%
  \begin{tabular}{llrrr}
    \toprule
    Caso ilustrativo ($A = 1.000\,\mathrm{m}^2$) & Regla aplicada & Terreno contado & Construido $B$ & FAR \\
    \midrule
    Edificio 20 deptos ($\text{área}=0$, $60\,\mathrm{m}^2$ c/u) & Sin vincular rol matriz \texttt{9xxxx} & $0\,\mathrm{m}^2$ & $0\,\mathrm{m}^2$ & --- \\
    & Repetir $A_{\mathrm{BC}}$ en cada depto & $20.000\,\mathrm{m}^2$ & $1.200\,\mathrm{m}^2$ & $0{,}06$ \\
    & \textbf{\textcolor{cEff}{Consolidación \texttt{D2-A} (BUPL-predial)}} & \textbf{\textcolor{cEff}{$1.000\,\mathrm{m}^2$}} & \textbf{$1.200\,\mathrm{m}^2$} & \textbf{$1{,}20$} \\
    \midrule
    Predio uni-línea (1 galpón de $40\,\mathrm{m}^2$) & Interruptor todo-o-nada de \textcolor{cSub}{$\kappa$} & $1.000$ ($\kappa=0{,}01$) & $40\,\mathrm{m}^2$ & $0{,}04$ \\
    & & \textbf{\textcolor{cSub}{$0$ ($\kappa=0{,}05$)}} & $40\,\mathrm{m}^2$ & $0{,}04$ \\
    \bottomrule
  \end{tabular}}
  \Takeaway{En SII \texttt{2026-2}, \RMOneLinePct{} de los predios activos RM tiene 1 línea (\RMExclOneLineOnePct{} de los excluidos en $\kappa=0{,}01$).}
\end{frame}

% ---------------------------------------------------------------- 8. Diptico 2A: LN fijo y LS(kappa)
\begin{frame}[t]{El potencial fijo separa ocupado, eriazo y subutilizado}
  \framesubtitle{Corrección de errata $LN_t = LU_t + LA_t$ y partición invariante (\texttt{D4-A/C}, \texttt{F01}+\texttt{F03})}
  \vspace{-0.2em}
  \[
    LN = \underbrace{\textcolor{cEff}{LU_t(\kappa)}}_{\text{ocupado } \ge\kappa}
       + \underbrace{LV_W + {\color<2>{cHighlight}\textcolor{cSub}{LS_t(\kappa)}} + \mathrm{NBY}}_{\text{disponible } LA_t(\kappa)}
  \]
  \vspace{-0.9em}
  \[
    {\color<3>{cHighlight}u_t^{\mathrm{fijo}}(\kappa) = \frac{\textcolor{cEff}{SUN_t^{\mathrm{obs}}(\kappa)}}{LN}}
    \qquad \text{vs.} \qquad
    {\color<3>{cHighlight}u_t^{\mathrm{filt}}(\kappa) = \frac{\textcolor{cEff}{SUN_t^{\mathrm{obs}}(\kappa)}}{LN - \textcolor{cSub}{LS_t(\kappa)}}}
  \]
  \vspace{-0.4em}
  \begin{overlayarea}{\textwidth}{0.30\textheight}
    \only<1|handout:0>{%
      \begin{DictBox}{Tiempo 1 · Primitivas de la partición contable}
        $LN$: potencial neto no agrícola total (constante ex-BNUP en $T_{\mathrm{cat}}$); $LV_W$: sitios eriazos destino \texttt{W}.\\
        \textcolor{cSub}{$LS_t(\kappa)$}: predios ya edificados con $0 < B_i/A_i < \kappa$; $\mathrm{NBY}$: terrenos no-\texttt{W} sin líneas fechadas.
      \end{DictBox}}
    \only<2|handout:0>{%
      \begin{DictBox}{Paso 1 · Subcuenta de suelo subutilizado $LS_t(\kappa)$ (\texttt{D4-A})}
        Los predios por debajo de $\kappa$ no se borran de la ciudad: se reclasifican hacia la subcuenta \textcolor{cSub}{$LS_t(\kappa)$}.\\
        $LN$ permanece invariante, midiendo la reserva física de lotes casi vacíos con potencial de densificación.
      \end{DictBox}}
    \only<3|handout:1>{%
      \begin{DictBox}{Paso 2 · Sesgo de denominador al comparar $u_t^{\mathrm{fijo}}$ vs.\ $u_t^{\mathrm{filt}}$ (\texttt{D4-C})}
        Si excluimos \textcolor{cSub}{$LS_t(\kappa)$} del denominador ($LN(\kappa) = LN - LS_t(\kappa)$), el denominador se achica.\\
        Eso crea la ilusión óptica de mayor saturación urbana sin que se haya construido un solo metro cuadrado adicional.
      \end{DictBox}}
  \end{overlayarea}
\end{frame}

% ---------------------------------------------------------------- 9. Diptico 2B: EC-01
\begin{frame}{Recortar el denominador infla la saturación aparente}
  \framesubtitle{Tiempo 3 · Cable a tierra (\texttt{EC-01}): 3 predios ilustrativos ($LN = 12.000\,\mathrm{m}^2$) y puente a RM}
  \vspace{4pt}
  \centering
  \resizebox{0.95\textwidth}{!}{%
  \begin{tabular}{llrrrrr}
    \toprule
    Predio ilustrativo & Uso en $T_{\mathrm{cat}}$ & Terreno $A_i$ & Construido $B_i$ & FAR & $\kappa=0{,}01$ & $\kappa=0{,}05$ \\
    \midrule
    P1 · Sitio eriazo (\texttt{W}) & Vacante & $1.000\,\mathrm{m}^2$ & $0\,\mathrm{m}^2$ & $0{,}00$ & $LV_W$ & $LV_W$ \\
    P2 · Parcela c/ galpón & Baja ocupación & $10.000\,\mathrm{m}^2$ & $200\,\mathrm{m}^2$ & $0{,}02$ & \textcolor{cEff}{$LU$} & \textcolor{cSub}{$LS(0{,}05)$} \\
    P3 · Lote consolidado & Urbano denso & $1.000\,\mathrm{m}^2$ & $600\,\mathrm{m}^2$ & $0{,}60$ & \textcolor{cEff}{$LU$} & \textcolor{cEff}{$LU$} \\
    \midrule
    \textbf{Tasa $u$ ($\kappa=0{,}05$)} & \multicolumn{3}{l}{\textbf{Fijo (\texttt{D4-A}):} $1.000 / 12.000 = \mathbf{8{,}33\%}$} & \multicolumn{3}{l}{\textbf{Filtrado (\texttt{D4-B}):} $1.000 / 2.000 = \mathbf{50{,}00\%}$} \\
    \bottomrule
  \end{tabular}}
  \Takeaway{En RM ($LN =$ \RMLNTotal{}, $\mathrm{NBY} =$ \RMNBYHa{}), recortar $LS(0{,}05) =$ \RMLSkZeroFiveHa{} infla $u_{2026}$ de \RMUtilFiveFijo{} a \RMUtilFiveFilt{} (\RMGapFivePP{}).}
\end{frame}

% ---------------------------------------------------------------- 10. Evidencia SII: fig09 LS_t(kappa)
\begin{frame}{Dos tercios del suelo subutilizado están en área rural}
  \framesubtitle{Trayectoria de $LS_t(\kappa)$ y tasas de utilización sobre $LN$ fijo vs.\ $LN(\kappa)$ en RM, 1940--2026}
  \centering
  \includegraphics[width=0.94\textwidth, height=0.61\textheight, keepaspectratio]{fig09_d4_subcuenta_LS_y_tasas_u.png}
  \Takeaway{En 2026, \RMLSkZeroFiveRuralPct{} de \textcolor{cSub}{$LS(0{,}05)$} está en área rural no agrícola ($R$) y \RMGradUnitsFive{} predios graduaron a $\mathcal{P}_{0{,}05}$.}
\end{frame}

% ---------------------------------------------------------------- 11. Diptico 3A: Micro-fundacion
\begin{frame}[t]{Cada línea fechada activa una cuota del terreno predial}
  \framesubtitle{Micro-fundación stock--flujo (\texttt{F01} + \texttt{F02}): de la línea $\ell$ al flujo $FUN_t$ y stock $SUN_t^{\mathrm{obs}}$}
  \vspace{-0.2em}
  \[
    {\color<2>{cHighlight}f_{i\ell,t} = \textcolor{cEff}{a_{i\ell}}\,\mathbf{1}\{y_{i\ell}=t\}}, \qquad
    s_{i\ell,t} = \textcolor{cEff}{a_{i\ell}}\,\mathbf{1}\{y_{i\ell}\le t\}, \qquad
    s_{i,T_{\mathrm{cat}}} = \sum_{\ell\in L_i} a_{i\ell} = \textcolor{cEff}{A_i}
  \]
  \vspace{-0.9em}
  \[
    {\color<3>{cHighlight}\textcolor{cEff}{FUN_t} = \sum_{i\in\mathcal{P}_\kappa}\sum_{\ell\in L_i} f_{i\ell,t}}, \qquad
    \textcolor{cEff}{SUN_t^{\mathrm{obs}}} = LU_{T_{\mathrm{cat}},\kappa} - \sum_{\tau=t+1}^{T_{\mathrm{cat}}}\textcolor{cEff}{FUN_\tau}
  \]
  \vspace{-0.4em}
  \begin{overlayarea}{\textwidth}{0.30\textheight}
    \only<1|handout:0>{%
      \begin{DictBox}{Tiempo 1 · Primitivas temporales del registro SII}
        $y_{i\ell}$: año de construcción de la línea $\ell\in L_i$; $\mathbf{1}\{\cdot\}$ vale $1$ si la condición se cumple y $0$ si no.\\
        $T_{\mathrm{cat}}=2026$: fecha del corte catastral observado; $LU_{T_{\mathrm{cat}},\kappa} = \sum_{i\in\mathcal{P}_\kappa} A_i$ es el ancla terminal.
      \end{DictBox}}
    \only<2|handout:0>{%
      \begin{DictBox}{Paso 1 · Impulso por línea y acumulación predial}
        En el año de recepción $y_{i\ell}=t$, la línea $\ell$ aporta su cuota predial $a_{i\ell}$ al flujo anual ($f_{i,t} = A_i\frac{B_i(t)-B_i(t-1)}{B_i}$).\\
        Al llegar al corte vigente $T_{\mathrm{cat}}$, la suma de cuotas históricas reconstruye exactamente el terreno total $s_{i,T_{\mathrm{cat}}} = A_i$.
      \end{DictBox}}
    \only<3|handout:1>{%
      \begin{DictBox}{Paso 2 · Agregación efectiva e inducción retrospectiva}
        Sumar $f_{i,t}$ sobre $\mathcal{P}_\kappa$ genera \textcolor{cEff}{$FUN_t$} y la identidad $\Delta SUN_t^{\mathrm{obs}} = FUN_t$.\\
        Restar flujos futuros desde $LU_{T_{\mathrm{cat}},\kappa}$ equivale a acumular líneas vigentes, pero omite obras demolidas antes de 2026.
      \end{DictBox}}
  \end{overlayarea}
\end{frame}

% ---------------------------------------------------------------- 12. Diptico 3B: EC-08
\begin{frame}{Un lote por etapas reparte su suelo según avance edificado}
  \framesubtitle{Tiempo 3 · Cable a tierra (\texttt{EC-08}, ejemplo p.\ 6): predio $A_i=5.000\,\mathrm{m}^2$ con 3 líneas constructivas}
  \vspace{4pt}
  \centering
  \resizebox{0.95\textwidth}{!}{%
  \begin{tabular}{lrrrrrr}
    \toprule
    Año $t$ & Obra nueva $b_{i\ell}$ & Acumulado $B_i(t)$ & Peso $b_{i\ell}/B_i$ & Flujo predial \textcolor{cEff}{$f_{i,t}$} & Stock \textcolor{cEff}{$s_{i,t}$} & $\mathrm{FAR}(t)$ \\
    \midrule
    $T=1990$ & $500\,\mathrm{m}^2$ & $500\,\mathrm{m}^2$ & $10\%$ & \textcolor{cEff}{$500\,\mathrm{m}^2$} & $500\,\mathrm{m}^2$ & $0{,}10$ \\
    $T+1=2000$ & $1.500\,\mathrm{m}^2$ & $2.000\,\mathrm{m}^2$ & $30\%$ & \textcolor{cEff}{$1.500\,\mathrm{m}^2$} & $2.000\,\mathrm{m}^2$ & $0{,}40$ \\
    $T+2=2015$ & $3.000\,\mathrm{m}^2$ & $5.000\,\mathrm{m}^2$ & $60\%$ & \textcolor{cEff}{$3.000\,\mathrm{m}^2$} & \textbf{\textcolor{cEff}{$5.000\,\mathrm{m}^2$}} & $1{,}00$ \\
    \bottomrule
  \end{tabular}}
  \Takeaway{En RM, SII \texttt{2026-2} procesa \RMLinesValid{} líneas válidas (y separa \RMLinesYrZero{} líneas con año cero fuera de serie).}
\end{frame}

% ---------------------------------------------------------------- 13. Evidencia SII: fig04 FUN GS vs RM
\begin{frame}{El flujo efectivo se desplazó fuera del Gran Santiago}
  \framesubtitle{Flujo de Utilización Efectivo ($FUN_t$, ha/año), GS vs.\ RM, 1940--2025 ($\kappa=0$ y $\kappa=0{,}01$)}
  \centering
  \includegraphics[width=0.95\textwidth, height=0.61\textheight, keepaspectratio]{fig04_fun_gs_vs_rm.png}
  \TakeawayWithNav{La RM sostiene \FUNRMRecent{} en 2020--25 ($\kappa=0{,}01$), pero la razón \textcolor{cGS}{GS}/\textcolor{cRM}{RM} cae de \RatioSixties{} (1960--69) a \RatioRecent{} (\FUNGSRecent{}).}
  \hypertarget{main:fun}{}%
  \PlaceNav{\hyperlink{app:kappa}{\beamergotobutton{Tabla 2 y filtros FAR}}}
\end{frame}

% ---------------------------------------------------------------- 14. Evidencia SII: Tabla 3 Destinos RM
\begin{frame}{El suelo logístico duplica su peso entre 1980 y 2025}
  \framesubtitle{Stock efectivo observado ($SUN_t^{\mathrm{obs}}$, $\kappa=0{,}01$) en los principales destinos SII de la RM}
  \vspace{4pt}
  \centering
  \begin{threeparttable}
    \small
    \begin{tabular}{lrrrrr}
      \toprule
      Destino SII (RM) & $SUN_{1980}$ (ha) & \% & $SUN_{2025}$ (ha) & \% & Cambio (pp) \\
      \midrule
      Habitacional (H) & 12.682,1 & 73,10 & 51.127,5 & 71,12 & $-1,98$ \\
      \textbf{Bodega y almacenaje (L)} & \textbf{677,5} & \textbf{3,91} & \textbf{5.780,8} & \textbf{8,04} & \textbf{$+4,14$} \\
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
      \item Fuente: \texttt{outputs/tables/tabla3\_sun\_destinos\_1980\_2023\_2025.csv} (excluye destino V: 2.824,6 ha en 2023).
    \end{tablenotes}
  \end{threeparttable}
  \TakeawayWithNav{Mientras vivienda y educación ceden cuota relativa, bodegaje más que duplica su peso en la RM.}
  \hypertarget{main:destinos}{}%
  \PlaceNav{\hyperlink{app:gsdest}{\beamergotobutton{Flujos GS por destino}}}
\end{frame}

% ---------------------------------------------------------------- 15. Diptico 4A: FAC^40 vs Neto
\begin{frame}[t]{La ventana de 40 años difiere del stock efectivo y neto}
  \framesubtitle{Convención \texttt{D6-D} (\texttt{APR-008}): ventana móvil $FAC_t^{40}$, cobertura $\theta_t^{40}$ y objetos netos $\varphi_t, \Phi_t$}
  \vspace{-0.2em}
  \[
    {\color<2>{cHighlight}\textcolor{cWindow}{FAC_t^{40}} = \sum_{k=0}^{39}\textcolor{cEff}{FUN_{t-k}}},
    \qquad
    \theta_t^{40} = \frac{\textcolor{cWindow}{FAC_t^{40}}}{\textcolor{cEff}{SUN_t^{\mathrm{obs}}}}
  \]
  \vspace{-0.9em}
  \[
    {\color<3>{cHighlight}\textcolor{cNet}{\varphi_t} = \textcolor{cEff}{FUN_t} - \textcolor{cNet}{D_t}},
    \qquad
    \textcolor{cWindow}{FAC_t^W} = \textcolor{cNet}{\Phi_t - \Phi_{t-W}} + \sum_{k=0}^{W-1}\textcolor{cNet}{D_{t-k}}
  \]
  \vspace{-0.4em}
  \begin{overlayarea}{\textwidth}{0.30\textheight}
    \only<1|handout:0>{%
      \begin{DictBox}{Tiempo 1 · Primitivas de ventana y demolición}
        \textcolor{cWindow}{$FAC_t^{40}$}: suma móvil de los últimos 40 años (nota 15, p.\ 5); $\theta_t^{40}$: fracción del stock que aún cabe en la ventana.\\
        $\delta_{i\ell,t}=a_{i\ell}\mathbf{1}\{\ell\text{ demolida en }t\}$, \textcolor{cNet}{$D_t$}: salida física por demolición; \textcolor{cNet}{$\varphi_t,\Phi_t$}: flujo y stock \textbf{netos}.
      \end{DictBox}}
    \only<2|handout:0>{%
      \begin{DictBox}{Paso 1 · Ventana móvil efectiva ($FAC_t^{40} \neq$ stock total)}
        Cada año entra $FUN_t$ por la derecha y sale $FUN_{t-40}$ por la izquierda ($FAC_t^{40}=FAC_{t-1}^{40}+FUN_t-FUN_{t-40}$).\\
        Que un edificio cumpla 41 años lo saca de \textcolor{cWindow}{$FAC_t^{40}$} sin que ocurra demolición ni depreciación del suelo.
      \end{DictBox}}
    \only<3|handout:1>{%
      \begin{DictBox}{Paso 2 · Identidad puente con objetos netos de demoliciones (\texttt{D6-D})}
        \textbf{Efectivo} (ex-BNUP) describe $FUN_t, SUN_t^{\mathrm{obs}}, FAC_t^{40}$; \textbf{neto} se reserva a \textcolor{cNet}{$\varphi_t,\Phi_t$} tras restar \textcolor{cNet}{$D_t$}.\\
        La identidad puente muestra que $FAC_t^W$ mezcla variación neta ($\Delta_W\Phi_t$) con reposición de demoliciones ($\sum D$).
      \end{DictBox}}
  \end{overlayarea}
\end{frame}

% ---------------------------------------------------------------- 16. Diptico 4B: EC-05 + EC-08b
\begin{frame}{Salir de la ventana móvil no desocupa ni deprecia el suelo}
  \framesubtitle{Tiempo 3 · Cable a tierra (\texttt{EC-05} + \texttt{EC-08b}): 2 predios de $1.000\,\mathrm{m}^2$ comparados en 2010 y 2025}
  \vspace{4pt}
  \centering
  \resizebox{0.95\textwidth}{!}{%
  \begin{tabular}{llrrrr}
    \toprule
    Predio ilustrativo ($A=1.000\,\mathrm{m}^2$) & Historia física real & $SUN_{2010}^{\mathrm{obs}}$ & $FAC_{2010}^{40}$ & $SUN_{2025}^{\mathrm{obs}}$ & $FAC_{2025}^{40}$ \\
    \midrule
    P1 · Edificio vigente de \textbf{1975} & Sigue en pie en 2025 (50 años) & \textcolor{cEff}{$1.000\,\mathrm{m}^2$} & \textcolor{cWindow}{$1.000\,\mathrm{m}^2$} & \textcolor{cEff}{$1.000\,\mathrm{m}^2$} & \textbf{\textcolor{cWindow}{$0\,\mathrm{m}^2$}} \\
    P2 · Galpón de \textbf{1975} demolido en 2018 & Hoy eriazo (\texttt{W}), $LU\to LV$ & \textcolor{cEff}{$0\,\mathrm{m}^2$} & \textcolor{cWindow}{$0\,\mathrm{m}^2$} & \textcolor{cEff}{$0\,\mathrm{m}^2$} & \textcolor{cWindow}{$0\,\mathrm{m}^2$} \\
    \midrule
    \textbf{Objeto neto verdadero ($\Phi_t$)} & \multicolumn{2}{l}{En 2010: $\Phi_{2010} = \mathbf{2.000\,\mathrm{m}^2}$ (ambos vivos)} & \multicolumn{3}{l}{En 2025: $\Phi_{2025} = \mathbf{1.000\,\mathrm{m}^2}$ ($D_{2018}=1.000$)} \\
    \bottomrule
  \end{tabular}}
  \Takeaway{En P1, $\theta^{40}$ cae a $0\%$ sin pérdida de ocupación; en P2, el corte único 2026 borra el rastro de 1975 ($\Phi_{2010}>SUN_{2010}^{\mathrm{obs}}$).}
\end{frame}

% ---------------------------------------------------------------- 17. Evidencia SII: fig05 FAC^40 vs SUN_obs
\begin{frame}{En el Gran Santiago la ventana ya omite 38,5\% del stock}
  \framesubtitle{GS y RM, 1980--2025 ($\kappa=0{,}01$): ventana móvil ($FAC_t^{40}$) vs.\ stock observado ($SUN_t^{\mathrm{obs}}$)}
  \centering
  \includegraphics[width=0.95\textwidth, height=0.61\textheight, keepaspectratio]{fig05_sun_gs_vs_rm_w40_vs_obs.png}
  \Takeaway{En RM 2023, \RMFacTwentyThree{} ($FAC^{40}$) omiten $19.814{,}3\,\mathrm{ha}$ previas a 1984 aún activas en \RMSunTwentyThree{}.}
\end{frame}

% ---------------------------------------------------------------- 18. Diptico 4bA (Nuevo en V2): Cota de reedificacion Phi_hat(lambda)
\begin{frame}[t]{Una tasa anual de reemplazo acota la sobrescritura pasada}
  \framesubtitle{Inducción retrospectiva con reemplazo $R_\tau$ (\texttt{F03} §1): cota neta ajustada $\hat{\Phi}_t(\lambda)$}
  \vspace{-0.2em}
  \[
    \Phi_t = \textcolor{cEff}{SUN_t^{\mathrm{obs}}} + \underbrace{\sum_{\tau=t+1}^{T_{\mathrm{cat}}} R_\tau}_{\text{sobrescritura } LU\to LU} + \sum_{\tau=t+1}^{T_{\mathrm{cat}}} D_\tau^{\mathrm{out}}
  \]
  \vspace{-0.9em}
  \[
    {\color<2>{cHighlight}\textcolor{cNet}{\hat{\Phi}_t(\lambda)}} = \min\!\left(LU_{T_{\mathrm{cat}},\kappa},\;
      {\color<3>{cHighlight}\frac{\textcolor{cEff}{SUN_t^{\mathrm{obs}}(\kappa)}}{(1-\lambda)^{T_{\mathrm{cat}}-t}}}\right)
  \]
  \vspace{-0.4em}
  \begin{overlayarea}{\textwidth}{0.30\textheight}
    \only<1|handout:0>{%
      \begin{DictBox}{Tiempo 1 · Primitivas de demolición y reemplazo}
        $R_\tau$: suelo ocupado en $t$ cuya estructura fue demolida y reedificada en $\tau > t$ (sobrescribe el año original $y_{i\ell}$).\\
        $D_\tau^{\mathrm{out}}$: demolición sin reemplazo ($LU\to LV$); $\lambda$: tasa anual constante de reemplazo sobre el stock sobreviviente.
      \end{DictBox}}
    \only<2|handout:0>{%
      \begin{DictBox}{Paso 1 · Por qué $SUN_t^{\mathrm{obs}}$ subestima $\Phi_t$ hacia atrás}
        La inducción retrospectiva desde 2026 asume $R_\tau = 0$ en todos los predios reconstruidos.\\
        Mientras más atrás retrocedemos ($T_{\mathrm{cat}}-t$ crece), mayor fracción del stock de $t$ fue reemplazada después.
      \end{DictBox}}
    \only<3|handout:1>{%
      \begin{DictBox}{Paso 2 · Factor de corrección exponencial $(1-\lambda)^{-(T_{\mathrm{cat}}-t)}$}
        Con tasa anual $\lambda\approx 0{,}7\%$ (calibrada 2018--24), cada año corrige la probabilidad $(1-\lambda)$ de sobrevivir sin reedificar.\\
        El mínimo con $LU_{T_{\mathrm{cat}},\kappa}$ impone el techo físico de predios edificables hoy en $\mathcal{P}_\kappa$.
      \end{DictBox}}
  \end{overlayarea}
\end{frame}

% ---------------------------------------------------------------- 19. Diptico 4bB (Nuevo en V2): Cable a Tierra EC-09b
\begin{frame}{Un reemplazo de 0,7\% eleva en 38\% la cota de stock en 1980}
  \framesubtitle{Tiempo 3 · Cable a tierra (\texttt{EC-09b}): efecto compuesto de $46$ años (1980--2026) y cifras SII}
  \vspace{4pt}
  \centering
  \resizebox{0.95\textwidth}{!}{%
  \begin{tabular}{llrrr}
    \toprule
    Escala ($t_0 = 1980 \to T_{\mathrm{cat}} = 2026$, $\kappa=0{,}01$) & Tasa $\lambda$ & Observado \textcolor{cEff}{$SUN_{1980}^{\mathrm{obs}}$} & Cota \textcolor{cNet}{$\hat{\Phi}_{1980}(\lambda)$} & Ajuste \\
    \midrule
    Predio/cohorte ilustrativa ($1.000\,\mathrm{m}^2$ vivos en 2026) & $0{,}7\%$/año & $1.000\,\mathrm{m}^2$ & $1.381\,\mathrm{m}^2$ & $+38{,}1\%$ \\
    \midrule
    \textbf{Gran Santiago (SII \texttt{2026-2})} & $0{,}7\%$/año & \textbf{\GSSunEighty{}} & \textbf{\textcolor{cNet}{\GSPhiEighty{}}} & \textbf{$+38{,}1\%$} \\
    \textbf{Región Metropolitana (SII \texttt{2026-2})} & $0{,}7\%$/año & \textbf{\RMSunEighty{}} & \textbf{\textcolor{cNet}{\RMPhiEighty{}}} & \textbf{$+38{,}1\%$} \\
    \bottomrule
  \end{tabular}}
  \Takeaway{En GS, la tasa de crecimiento logarítmico 1980--2023 cae de \GSLnProp{} (observado) a $0{,}791$ bajo \textcolor{cNet}{$\hat{\Phi}_{1980}(0{,}7\%)$}.}
\end{frame}

% ---------------------------------------------------------------- 20. Diptico 5A: Avenida 4
\begin{frame}[t]{La primera obra acota la activación en lotes multi-año}
  \framesubtitle{Avenida 4 (\texttt{D5-A}, \texttt{F03}): estimador central $SUN_t^{\mathrm{prop}}$, cota $SUN_t^{\mathrm{prim}}$ y brecha $R_{t_0}^{\mathrm{intra}}$}
  \vspace{-0.2em}
  \[
    {\color<2>{cHighlight}\textcolor{cPrim}{SUN_t^{\mathrm{prim}}(\kappa)} = \sum_{i\in\mathcal{P}_\kappa} A_i\,\mathbf{1}\{y_i^{\min}\le t\}}
  \]
  \vspace{-0.9em}
  \[
    {\color<3>{cHighlight}\textcolor{cPrim}{R_{t_0}^{\mathrm{intra}}(\kappa)} \equiv \textcolor{cPrim}{SUN_{t_0}^{\mathrm{prim}}(\kappa)} - \textcolor{cEff}{SUN_{t_0}^{\mathrm{prop}}(\kappa)}
    = \sum_{y_i^{\min}\le t_0}\big(A_i - s_{i,t_0}^{\mathrm{prop}}\big) \ge 0}
  \]
  \vspace{-0.4em}
  \begin{overlayarea}{\textwidth}{0.30\textheight}
    \only<1|handout:0>{%
      \begin{DictBox}{Tiempo 1 · Primitivas de inicialización en $t_0$}
        $y_i^{\min} = \min_{\ell\in L_i} y_{i\ell}$: año de la primera línea sobreviviente en el predio $i$.\\
        $SUN_t^{\mathrm{prop}}$ mantiene $a_{i\ell}=A_i b_{i\ell}/B_i$ ($\Delta SUN^{\mathrm{prop}}=FUN_t$); \textcolor{cPrim}{$SUN_t^{\mathrm{prim}}$} asigna todo $A_i$ a $y_i^{\min}$.
      \end{DictBox}}
    \only<2|handout:0>{%
      \begin{DictBox}{Paso 1 · Cota superior micro-predial $SUN_t^{\mathrm{prim}}$}
        Asigna el 100\% del terreno desde su primera estructura vigente, evitando omisión retrospectiva en ampliaciones.\\
        Advertencia (Leyk--Uhl '18): si un lote grande tuvo solo un galpón mínimo en $t_0$, puede cometer sobre-atribución temprana.
      \end{DictBox}}
    \only<3|handout:1>{%
      \begin{DictBox}{Paso 2 · Activación intra-predial pos-$t_0$ ($R_{t_0}^{\mathrm{intra}}$)}
        \textcolor{cPrim}{$R_{t_0}^{\mathrm{intra}}$} mide cuánto flujo posterior a $t_0$ ocurre dentro de lotes ya iniciados antes de $t_0$.\\
        Opera como cota micro-predial de activación escalonada, sin reclasificar la serie actual en márgenes extensivo/intensivo.
      \end{DictBox}}
  \end{overlayarea}
  \hypertarget{main:init}{}%
  \PlaceNav{\hyperlink{app:init}{\beamergotobutton{Matriz multi-t0}}}
\end{frame}

% ---------------------------------------------------------------- 21. Diptico 5B: EC-02
\begin{frame}{Setenta y dos por ciento tiene brecha intra-predial cero}
  \framesubtitle{Tiempo 3 · Cable a tierra (\texttt{EC-02} + \texttt{EC-03}): 1 lote multi-año ($A_i=1.000\,\mathrm{m}^2$) evaluado en $t_0=1980$}
  \vspace{4pt}
  \centering
  \resizebox{0.95\textwidth}{!}{%
  \begin{tabular}{llrrr}
    \toprule
    Estimador en $t_0=1980$ & Lote con $200\,\mathrm{m}^2$ (1970) + $800\,\mathrm{m}^2$ (2010) & Stock en 1980 & Flujo en 2010 & Stock 2023 \\
    \midrule
    \textcolor{cEff}{$SUN^{\mathrm{prop}}$ (estimador central)} & Asigna $20\%$ del suelo a 1970 y $80\%$ a 2010 & \textcolor{cEff}{$200\,\mathrm{m}^2$} & $+800\,\mathrm{m}^2$ & $1.000\,\mathrm{m}^2$ \\
    \textcolor{cPrim}{$SUN^{\mathrm{prim}}$ (primera obra $y_i^{\min}$)} & Asigna $100\%$ del lote a la obra de 1970 & \textcolor{cPrim}{$1.000\,\mathrm{m}^2$} & $+0\,\mathrm{m}^2$ & $1.000\,\mathrm{m}^2$ \\
    \midrule
    \textbf{Brecha \textcolor{cPrim}{$R_{1980}^{\mathrm{intra}}$}} & Activación pos-1980 en predio pre-1980 & \textbf{\textcolor{cPrim}{$800\,\mathrm{m}^2$}} & --- & $0\,\mathrm{m}^2$ \\
    \bottomrule
  \end{tabular}}
  \Takeaway{En RM, \RMUniYearTotalPct{} de predios (\RMOneLinePct{} 1 línea + \RMSameYearMultiPct{} mismo año) da $R^{\mathrm{intra}}=0$; toda la brecha viene del \RMMultiYearPct{} multi-año.}
\end{frame}

% ---------------------------------------------------------------- 22. Evidencia SII: fig06 Crecimiento logaritmico
\begin{frame}{La activación pos-1980 explica 12,4\% del flujo en GS}
  \framesubtitle{Crecimiento logarítmico 1980--2025 ($\kappa=0{,}01$) bajo cuatro reglas de inicialización}
  \centering
  \includegraphics[width=0.94\textwidth, height=0.61\textheight, keepaspectratio]{fig06_ln_growth_sensitivity.png}
  \Takeaway{En GS ($t_0=1980$), $R_{1980}^{\mathrm{intra}} =$ \GSRIntraHa{} (\GSRIntraPct{} del flujo pos-1980) y $\ln(S_{2023}/S_{1980})$ baja de \GSLnProp{} (\texttt{prop}) a \GSLnPrim{} (\texttt{prim}).}
\end{frame}

% ---------------------------------------------------------------- 23. Diptico 5bA (Nuevo en V2): Sesgo look-back beta_it y rho_t
\begin{frame}[t]{Toda ampliación posterior comprime la cuota del pasado}
  \framesubtitle{Formalización exacta del sesgo \textit{look-back} (\texttt{F02}): diferencia entre flujo \textit{ex-ante} y \textit{ex-post}}
  \vspace{-0.2em}
  \[
    {\color<2>{cHighlight}\textcolor{cSub}{\beta_{i,t}}} = f_{i,t}^{\text{ex-ante}} - \textcolor{cEff}{f_{i,t}}
    = A_i\,\Delta B_i(t)\left(\frac{1}{B_i(t)} - \frac{1}{B_i}\right) \ge 0
  \]
  \vspace{-0.9em}
  \[
    {\color<3>{cHighlight}\textcolor{cSub}{\rho_t} = \frac{\sum_{i\in\mathcal{P}_\kappa}\textcolor{cSub}{\beta_{i,t}}}{FUN_t^{\text{ex-ante}}}},
    \qquad
    \beta_{i,T_{\mathrm{cat}}} = 0
  \]
  \vspace{-0.4em}
  \begin{overlayarea}{\textwidth}{0.30\textheight}
    \only<1|handout:0>{%
      \begin{DictBox}{Tiempo 1 · Primitivas de comparación intertemporal}
        $f_{i,t}^{\text{ex-ante}} = A_i\frac{\Delta B_i(t)}{B_i(t)}$: terreno que habría asignado el catastro observado en el propio año $t$.\\
        $f_{i,t} = A_i\frac{\Delta B_i(t)}{B_i}$: flujo asignado retrospectivamente desde $T_{\mathrm{cat}}=2026$ ($\Delta B_i(t)=B_i(t)-B_i(t-1)$).
      \end{DictBox}}
    \only<2|handout:0>{%
      \begin{DictBox}{Paso 1 · Signo no negativo de la compresión retrospectiva}
        Como la superficie construida acumulada nunca decrece sin demoliciones ($B_i(t)\le B_i$), se cumple $1/B_i(t)\ge 1/B_i$.\\
        Por tanto \textcolor{cSub}{$\beta_{i,t}\ge 0$} siempre, con igualdad exacta en el corte final ($\beta_{i,2026}=0$) o en predios uni-año.
      \end{DictBox}}
    \only<3|handout:1>{%
      \begin{DictBox}{Paso 2 · Tasa agregada de sesgo \textit{look-back} $\rho_t$}
        \textcolor{cSub}{$\rho_t$} mide qué fracción del flujo observado \textit{ex-ante} desaparece hacia atrás por ampliaciones posteriores.\\
        Cuanto más lejos del corte vigente, mayor proporción de predios sufrió ampliaciones pos-$t$ que comprimen $f_{i,t}$.
      \end{DictBox}}
  \end{overlayarea}
\end{frame}

% ---------------------------------------------------------------- 24. Diptico 5bB (Nuevo en V2): Cable a Tierra EC-09a
\begin{frame}{Cómo una ampliación en 2010 reescribe la historia de 1970}
  \framesubtitle{Tiempo 3 · Cable a tierra (\texttt{EC-09a}): cálculo de $\beta_{i,1970}$ y trayectoria empírica de $\rho_t$}
  \vspace{4pt}
  \centering
  \resizebox{0.95\textwidth}{!}{%
  \begin{tabular}{llrrrr}
    \toprule
    Lote ilustrativo ($A_i=1.000\,\mathrm{m}^2$) & Obra en 1970 & Obra en 2010 & Flujo $1970$ (\textit{ex-ante}) & Flujo $1970$ (\textit{ex-post}) & Sesgo \textcolor{cSub}{$\beta_{i,1970}$} \\
    \midrule
    Escenario A (sin ampliar luego) & $200\,\mathrm{m}^2$ & $0\,\mathrm{m}^2$ & $1.000\,\mathrm{m}^2$ & $1.000\,\mathrm{m}^2$ & $0\,\mathrm{m}^2$ \\
    Escenario B (ampliación en 2010) & $200\,\mathrm{m}^2$ & $+800\,\mathrm{m}^2$ & $1.000\,\mathrm{m}^2$ & $200\,\mathrm{m}^2$ & \textbf{\textcolor{cSub}{$800\,\mathrm{m}^2$}} \\
    \midrule
    \textbf{Tasa RM $\rho_t$ (SII \texttt{2026-2})} & \multicolumn{2}{l}{$1940:\; \mathbf{40{,}7\%}$} & \multicolumn{2}{l}{$1980:\; \mathbf{28{,}0\%}$} & $2023:\; \mathbf{3{,}9\%}\;\to\;0\%$ \\
    \bottomrule
  \end{tabular}}
  \Takeaway{En 1980 en RM ($\kappa=0{,}01$), la brecha agregada $\beta_{1980}=488{,}6\,\mathrm{ha}$ explica $\rho_{1980}=28{,}0\%$ del flujo \textit{ex-ante}.}
\end{frame}

% ---------------------------------------------------------------- 25. Sintesis contable
\begin{frame}{Síntesis contable: qué identifica y qué acota un corte}
  \framesubtitle{Balance metodológico completo de los siete bloques sobre SII \texttt{2026-2}}
  \vspace{4pt}
  \centering
  \resizebox{0.96\textwidth}{!}{%
  \begin{tabular}{llp{5.5cm}p{5.0cm}}
    \toprule
    Bloque & Acuerdo & Qué identifica exactamente SII \texttt{2026-2} & Límite del corte transversal único \\
    \midrule
    1--2 · Unidad / $LN$ & \texttt{D1}--\texttt{D4} & $\mathcal{P}_\kappa$ (\texttt{9xxxx}), $LN$ fijo y $LS_t(\kappa)$ & $\mathrm{FAR}_i$ evaluado solo en 2026 \\
    3--4 · Flujos / Ventana & \texttt{D6-D} & $FUN_t, SUN_t^{\mathrm{obs}}$ ex-BNUP y $FAC_t^{40}$ & Demoliciones ($D_t$) sin observación directa \\
    4b · Reedificación & \texttt{F03} §1 & Cota exponencial $\hat{\Phi}_t(\lambda)$ ($\lambda=0{,}7\%$) & Supone tasa $\lambda$ homogénea en el tiempo \\
    5 · Av.\ 4 y \textit{look-back} & \texttt{D5-A}, \texttt{F02} & $SUN_t^{\mathrm{prim}}$, $R_{t_0}^{\mathrm{intra}}$ y sesgo exacto $\beta_{i,t},\rho_t$ & Sobrescritura total de año ($LU\to LU$) \\
    \bottomrule
  \end{tabular}}
  \Takeaway{Cada límite de un corte único queda formalmente acotado mientras se construye el panel multi-catastro.}
\end{frame}

% ---------------------------------------------------------------- 26. Futuras investigaciones
\begin{frame}[t]{Futuras investigaciones}
  \framesubtitle{Extensiones teóricas, longitudinales y espaciales acordadas con el equipo}
  \medskip
  \begin{enumerate}\setlength{\itemsep}{0.95em}
    \item \KeyIdea{Márgenes extensivo e intensivo de densificación (\texttt{D5-C}):} no adoptado en la estimación actual.
      \begin{itemize}\setlength{\itemsep}{0.32em}
        \item Formalizar por separado el stock de incorporación predial ($SUN^{\mathrm{prim}}$) y el flujo de densificación ($\Delta\mathrm{FAR}$).
      \end{itemize}
    \item \textbf{Panel longitudinal multi-catastro para demoliciones:} superar el corte transversal único del SII.
      \begin{itemize}\setlength{\itemsep}{0.32em}
        \item Integrar todas las bases históricas disponibles para identificar salidas ($LU \to LV$) y reedificaciones ($LU \to LU$).
      \end{itemize}
    \item \textbf{Grilla espacial $1\times 1\,\mathrm{km}$ e índice \texttt{IPU}:} pendiente de base geocodificada y auditoría de Tabla 1.
      \begin{itemize}\setlength{\itemsep}{0.32em}
        \item Agregar predios efectivos a celdas métricas con control geométrico de incertidumbre (\texttt{[DEPENDENCIA EXTERNA]}).
      \end{itemize}
  \end{enumerate}
\end{frame}

% ---------------------------------------------------------------- 27. Conclusion
\begin{frame}{Conclusión}
  \medskip
  \begin{itemize}\setlength{\itemsep}{0.95em}
    \item \KeyIdea{El flujo efectivo de la RM sigue en \FUNRMRecent, pero el Gran Santiago cayó de \RatioSixties{} a \RatioRecent{} del total.}
    \item \textbf{Rigor contable y sesgos:} mantener $LN$ fijo visibiliza \RMLSkZeroFiveHa{} subutilizadas ($\kappa=0{,}05$) y acota $\hat{\Phi}_t(\lambda)$ y $\beta_{i,t}$.
  \end{itemize}
  \bigskip
  \textbf{Implicación:} \ResultImplicationSlide
\end{frame}

% ================================================================ Apendice
\appendix
\begin{frame}[plain]\centering\vfill{\Huge\bfseries Apéndice}\vfill\end{frame}
\addtocounter{framenumber}{-1}

% A1. Dotaciones L1-L4 y cuenta NBY
\begin{frame}{Dotaciones de suelo potencial y cuenta sin fecha (NBY)}
  \hypertarget{app:dotaciones}{}%
  \framesubtitle{Catastro SII \texttt{2026-2} (hectáreas; $\kappa=0{,}01$ y $\kappa=0{,}05$)}
  \vspace{4pt}
  \centering
  \resizebox{0.94\textwidth}{!}{%
  \begin{threeparttable}
    \begin{tabular}{lrrrr}
      \toprule
      Categoría de suelo (ha) & Gran Santiago & RM Resto & RM Total & Nacional \\
      \midrule
      $LU$ con líneas ($\kappa=0$) & 48.237,9 & 36.785,3 & 85.023,2 & 513.099,3 \\
      $LU$ sin líneas fechadas (NBY, no-$W$) & 4.530,2 & 2.233,4 & 6.763,6 & 81.482,2 \\
      Sitios eriazos $LV_W$ (destino $W$) & 9.414,5 & 21.763,2 & 31.177,6 & 1.076.400,3 \\
      \midrule
      \textbf{Potencial neto no agrícola $LN$ ($L_1$)} & \textbf{62.182,4} & \textbf{60.780,8} & \textbf{122.963,2} & \textbf{1.670.967,3} \\
      Subutilizado $LS(0{,}01)$ & 3.015,2 & 6.970,2 & 9.985,4 & 223.009,8 \\
      Subutilizado $LS(0{,}05)$ & 7.076,6 & 20.687,5 & 27.764,2 & 332.393,3 \\
      Potencial filtrado $LN(0{,}01)$ ($L_4$) & 59.167,2 & 53.810,6 & 112.977,8 & 1.447.957,5 \\
      Suelo agrícola total (fuera de $LN$) & 146.667,2 & 1.280.246,9 & 1.426.914,1 & 54.520.887,5 \\
      \bottomrule
    \end{tabular}
    \begin{tablenotes}\footnotesize
      \item Fuente: \texttt{outputs/tables/dotaciones\_potencial\_suelo\_2026\_2.csv}.
    \end{tablenotes}
  \end{threeparttable}}
  \TakeawayWithNav{GS y RM Resto poseen un $LN$ similar, pero RM Resto concentra el 69,8\% de eriazos y de $LS(0{,}01)$.}
  \PlaceNav{\hyperlink{main:datos}{\beamerreturnbutton{Volver}}}
\end{frame}

% A2. Diagnosticos formales, D1-C y graduacion
\begin{frame}{Diagnósticos formales, filtro dinámico D1-C y graduación}
  \hypertarget{app:diag}{}%
  \framesubtitle{Cobertura $\theta_t^{40}$, sesgo \textit{look-back} $\rho_t$ y contraste con filtro FAR anual acumulado}
  \centering
  \includegraphics[width=0.90\textwidth, height=0.58\textheight, keepaspectratio]{fig_diag_sesgos_y_potencial.png}
  \TakeawayWithNav{El filtro global en 2026 difiere en $<3\%$ del filtro dinámico `D1-C`, y \RMGradUnitsFive{} predios graduaron a $\mathcal{P}_{0{,}05}$.}
  \PlaceNav{\hyperlink{main:jerarquia}{\beamerreturnbutton{Volver}}}
\end{frame}

% A3. Sensibilidad a kappa y Tabla 2
\begin{frame}{Sensibilidad de flujos a los umbrales de constructibilidad}
  \hypertarget{app:kappa}{}%
  \framesubtitle{FUN RM 1940--2025 bajo $\kappa=0$, $\kappa=0{,}01$ y $\kappa=0{,}05$ (Gráfico 1 actualizado)}
  \centering
  \includegraphics[width=0.88\textwidth, height=0.58\textheight, keepaspectratio]{fig01_fun_rm_far_filters.png}
  \TakeawayWithNav{En 2020--25 la razón GS/RM permanece en \RatioRecent{} bajo $\kappa=0$ y $\kappa=0{,}01$; $\kappa=0{,}05$ recorta grandes lotes periurbanos.}
  \PlaceNav{\hyperlink{main:fun}{\beamerreturnbutton{Volver}}}
\end{frame}

% A4. Destinos en GS
\begin{frame}{Flujos anuales por destino en Gran Santiago}
  \hypertarget{app:gsdest}{}%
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
  \TakeawayWithNav{El descenso reciente del flujo en GS abarca tanto vivienda como destinos comerciales e industriales.}
  \PlaceNav{\hyperlink{main:destinos}{\beamerreturnbutton{Volver}}}
\end{frame}

% A5. Matriz de inicializacion
\begin{frame}{Sensibilidad del stock inicial a distintos años base}
  \hypertarget{app:init}{}%
  \framesubtitle{Cortes $t_0 \in \{1940, 1946, 1980\}$ con $\kappa=0{,}01$ (RM y GS)}
  \vspace{4pt}
  \centering
  \resizebox{0.93\textwidth}{!}{%
  \begin{threeparttable}
    \begin{tabular}{lrrrrrrr}
      \toprule
      Escala / $t_0$ & $SUN_{t_0}^{\mathrm{prop}}$ & $SUN_{t_0}^{\mathrm{prim}}$ & $FAC_{t_0}^{40}$ & $\hat{\Phi}_{t_0}(0{,}7\%)$ & $R_{t_0}^{\mathrm{intra}}/\text{Flujo}$ & $\ln_{80-23}^{\mathrm{prop}}$ & $\ln_{80-23}^{\mathrm{prim}}$ \\
      \midrule
      GS · 1940 & 2.087,9 & 3.163,5 & 1.942,8 & 3.820,1 & 2,49\% & 3,057 & 2,647 \\
      GS · 1946 & 2.698,2 & 3.979,8 & 2.494,3 & 4.733,0 & 3,01\% & 2,801 & 2,417 \\
      \textbf{GS · 1980} & \textbf{14.573,3} & \textbf{18.367,6} & \textbf{12.485,4} & \textbf{20.132,3} & \textbf{\GSRIntraPct} & \textbf{\GSLnProp} & \textbf{\GSLnPrim} \\
      \midrule
      RM · 1940 & 2.807,4 & 4.226,9 & 2.567,6 & 5.136,5 & 1,97\% & 3,250 & 2,847 \\
      RM · 1946 & 3.525,1 & 5.186,2 & 3.188,8 & 6.183,5 & 2,32\% & 3,022 & 2,642 \\
      \textbf{RM · 1980} & \textbf{17.791,6} & \textbf{22.399,2} & \textbf{14.984,2} & \textbf{24.578,1} & \textbf{\RMRIntraPct} & \textbf{1,404} & \textbf{1,179} \\
      \bottomrule
    \end{tabular}
    \begin{tablenotes}\footnotesize
      \item Fuente: \texttt{outputs/tables/sensibilidad\_inicializacion\_SUN\_t0.csv} (hectáreas y tasas logarítmicas a 2023).
    \end{tablenotes}
  \end{threeparttable}}
  \TakeawayWithNav{Las cotas de reedificación $\hat{\Phi}_t(\lambda)$ y $SUN^{\mathrm{prim}}$ acotan el rango histórico sobreviviente.}
  \PlaceNav{\hyperlink{main:init}{\beamerreturnbutton{Volver}}}
\end{frame}

% A6. Auditoria forense Tabla 1 + IPU
\begin{frame}{Auditoría forense de la Tabla 1 y diseño IPU}
  \hypertarget{app:tabla1}{}%
  \framesubtitle{Reconciliación contable de Tabla 1 (p.\ 6) frente al desglose de roles SII \texttt{2026-2} en RM}
  \vspace{4pt}
  \centering
  \resizebox{0.93\textwidth}{!}{%
  \begin{threeparttable}
    \begin{tabular}{lrrl}
      \toprule
      Partida auditada & Registros & \% s/ 3.213.046 & Diagnóstico \\
      \midrule
      Localizados (ArcGIS + MyMaps + Manual) & 3.172.662 & 98,74\% & Suma exacta de las 3 filas \\
      Faltantes impresos en Tabla 1 & 3.421 & 0,11\% & Impreso junto a etiqueta «1,26\%» \\
      Faltantes reales ($3.213.046 - 3.172.662$) & 40.384 & 1,26\% & Complemento exacto no localizado \\
      \textbf{Discrepancia omitida en tabla} & \textbf{36.963} & \textbf{1,15\%} & Diferencia entre suma impresa y total \\
      \midrule
      Roles RM totales en SII \texttt{2026-2} & \RMRolesTotal & 116,02\% & \RMAreaPosRoles{} terreno$>0$ $+$ \RMAreaZeroRoles{} área$=0$ \\
      \bottomrule
    \end{tabular}
    \begin{tablenotes}\footnotesize
      \item Fuente: \texttt{outputs/tables/d7\_auditoria\_tabla1\_y\_roles\_rm.csv}. Grilla $1\times 1\,\mathrm{km}$ + índice \texttt{IPU} (Leyk--Uhl '18) en espera de geocodificación.
    \end{tablenotes}
  \end{threeparttable}}
  \TakeawayWithNav{No altera las series agregadas no espaciales, pero exige controlar subcobertura periférica en futuros mapas.}
  \PlaceNav{\hyperlink{main:datos}{\beamerreturnbutton{Volver}}}
\end{frame}

\end{document}

`
