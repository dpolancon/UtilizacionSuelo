# -*- coding: utf-8 -*-
"""
Genera las figuras reproducidas y actualizadas (Catastro SII 2026-2) + diagnosticos formales de inicializacion.
Usa mathtext de Matplotlib para subindices, superindices y letras griegas sin cajas de glifos faltantes.
"""
import math
import pathlib
import pandas as pd
import matplotlib.pyplot as plt

REPO = pathlib.Path(r"C:\ReposGitHub\UtilizacionSuelo")
OUT_TAB = REPO / "outputs" / "tables"
OUT_FIG = REPO / "outputs" / "figures"
OUT_FIG.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.5,
    "figure.dpi": 180,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def main():
    df = pd.read_csv(OUT_TAB / "series_anuales_1940_2025.csv")

    # 1. Grafico 1: FUN RM 1940-2025 aplicando restricciones por FAR
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    ax.plot(df["year"], df["FUN_RM_k00"], ls="--", lw=1.4, color="#222222", label=r"FUN 2026-2 (sin filtro, $\kappa=0$)")
    ax.plot(df["year"], df["FUN_RM_k01"], lw=1.6, color="#c0392b", label=r"Exc 1% ($\mathrm{FAR} \geq 0{,}01$)")
    ax.plot(df["year"], df["FUN_RM_k05"], lw=1.6, color="#2980b9", label=r"Exc 5% ($\mathrm{FAR} \geq 0{,}05$)")
    ax.axvline(2020, color="gray", ls=":", lw=0.9, label="Corte original doc. (2020)")
    ax.set_title("Gráfico 1 (Replicado y actualizado). FUN RM 1940–2025 según umbral FAR predial")
    ax.set_xlabel("Año de construcción")
    ax.set_ylabel("Hectáreas de suelo anuales (ha)")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig01_fun_rm_far_filters.png")
    plt.close(fig)

    # 2. Figura 4: FUN anual Gran Santiago vs RM (1940-2025, k=0.00 y k=0.01)
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), sharey=True)
    for ax, klbl, ttl in [
        (axes[0], "k00", r"Panel A: Sin filtro FAR ($\kappa = 0$, especificación Tabla 2)"),
        (axes[1], "k01", r"Panel B: Armonizado con filtro $\mathrm{FAR} \geq 1\%$ ($\kappa = 0{,}01$)"),
    ]:
        ax.fill_between(df["year"], 0, df[f"FUN_RM_{klbl}"], color="#b83b5e", alpha=0.85, label="Región Metropolitana (total)")
        ax.fill_between(df["year"], 0, df[f"FUN_GS_{klbl}"], color="#2d82df", alpha=0.92, label="Gran Santiago")
        ax.set_title(ttl)
        ax.set_xlabel("Año")
        ax.grid(axis="y", alpha=0.25)
        ax.legend(frameon=False, loc="upper left")
    axes[0].set_ylabel("FUN anual (hectáreas)")
    fig.suptitle("Figura 4 (Replicada y armonizada). Flujo de Utilización (FUN, suelo efectivo ex-BNUP) en GS y RM, 1940–2025", y=1.02)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig04_fun_gs_vs_rm.png", bbox_inches="tight")
    plt.close(fig)

    # 3. Figura 5: Comparacion FAC^40 vs SUN_obs completo (1980-2025, k=0.01)
    d80 = df[df["year"] >= 1980].copy()
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.5), sharey=True)
    axes[0].bar(d80["year"], d80["FAC40_RM_k01"], width=0.85, color="#b83b5e", label="Región Metropolitana")
    axes[0].bar(d80["year"], d80["FAC40_GS_k01"], width=0.85, color="#2d82df", label="Gran Santiago")
    axes[0].set_title(r"Panel A: Ventana móvil $W=40$ ($FAC_t^{40}$, Figura 5 original)")
    axes[0].set_xlabel("Año")
    axes[0].set_ylabel("Hectáreas acumuladas (ha)")
    axes[0].grid(axis="y", alpha=0.25)
    axes[0].legend(frameon=False, loc="upper left")

    axes[1].bar(d80["year"], d80["SUN_obs_RM_k01"], width=0.85, color="#b83b5e", label=r"RM — $SUN_t^{\mathrm{obs}}$ completo (efectivo ex-BNUP)")
    axes[1].bar(d80["year"], d80["SUN_obs_GS_k01"], width=0.85, color="#2d82df", label=r"GS — $SUN_t^{\mathrm{obs}}$ completo (efectivo ex-BNUP)")
    axes[1].plot(d80["year"], d80["Phi_lam007_RM_k01"], color="#5a1026", lw=1.6, ls="--", label=r"RM — Cota neta $\hat{\Phi}_t$ ($\lambda=0{,}7\%$/año)")
    axes[1].plot(d80["year"], d80["Phi_lam007_GS_k01"], color="#0c356a", lw=1.6, ls="--", label=r"GS — Cota neta $\hat{\Phi}_t$ ($\lambda=0{,}7\%$/año)")
    axes[1].set_title(r"Panel B: Stock observado $SUN_t^{\mathrm{obs}}$ (Tabla 3) y cota neta $\hat{\Phi}_t$")
    axes[1].set_xlabel("Año")
    axes[1].grid(axis="y", alpha=0.25)
    axes[1].legend(frameon=False, loc="upper left")
    fig.suptitle(r"Figura 5 (Reconciliada, $\kappa=0{,}01$). Ventana móvil $W=40$ vs. Stock de Utilización Observado, 1980–2025", y=1.02)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig05_sun_gs_vs_rm_w40_vs_obs.png", bbox_inches="tight")
    plt.close(fig)

    # 4. Figura 6: Crecimiento en logaritmo natural (1980=0) bajo 4 reglas de inicializacion (k=0.01)
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6), sharey=True)
    specs_rm_gs = [
        ("FAC40", r"$FAC_t^{40}$ (ventana 40 años, Fig. 6 original)", "-", 1.8),
        ("SUN_obs", r"$SUN_t^{\mathrm{obs}}$ (ancla catastral $t_0=1980$)", "--", 1.6),
        ("Phi_lam007", r"$\hat{\Phi}_t$ (corregido reedificación $\lambda=0{,}7\%$/año)", "-.", 1.6),
        ("SUN_FBUY", r"$SUN_t^{\mathrm{FBUY}}$ (primera línea predial $y_i^{\min}$)", ":", 1.8),
    ]
    for col_prefix, lbl, ls, lw in specs_rm_gs:
        base_gs = d80[f"{col_prefix}_GS_k01"].iloc[0]
        base_rm = d80[f"{col_prefix}_RM_k01"].iloc[0]
        axes[0].plot(d80["year"], (d80[f"{col_prefix}_GS_k01"] / base_gs).apply(math.log), ls=ls, lw=lw, label=lbl)
        axes[1].plot(d80["year"], (d80[f"{col_prefix}_RM_k01"] / base_rm).apply(math.log), ls=ls, lw=lw, label=lbl)
    for ax, ttl in [(axes[0], "Panel A: Gran Santiago (GS)"), (axes[1], "Panel B: Región Metropolitana (RM)")]:
        ax.axhline(1.0, color="gray", ls=":", lw=0.9)
        ax.set_title(ttl)
        ax.set_xlabel("Año")
        ax.grid(alpha=0.25)
        ax.legend(frameon=False, loc="upper left")
    axes[0].set_ylabel(r"$\ln(\mathrm{Stock}_t \,/\, \mathrm{Stock}_{1980})$")
    fig.suptitle(r"Figura 6 (Sensibilidad a inicialización, $\kappa=0{,}01$). Crecimiento acumulado en logaritmo natural, 1980–2025", y=1.02)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig06_ln_growth_sensitivity.png", bbox_inches="tight")
    plt.close(fig)

    # 5. Figura 7: FUN total vs Habitacional en Gran Santiago (1940-2025, k=0.01)
    fig, ax = plt.subplots(figsize=(8.2, 4.3))
    ax.fill_between(df["year"], 0, df["FUN_GS_k01"], color="#555555", alpha=0.85, label=r"Total no agrícola ($\kappa=0{,}01$)")
    ax.fill_between(df["year"], 0, df["FUN_GS_H_k01"], color="#e68a2e", alpha=0.95, label="Habitacional (H)")
    ax.set_title("Figura 7 (Replicada y actualizada). FUN total y habitacional en Gran Santiago, 1940–2025")
    ax.set_xlabel("Año")
    ax.set_ylabel("Hectáreas anuales (ha)")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig07_fun_gs_total_vs_hab.png")
    plt.close(fig)

    # 6. Figura 8: FUN segun usos no habitacionales en Gran Santiago (1940-2025, k=0.01)
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    palette = [
        ("L", "Bodegas (L)", "#6b8e23"),
        ("C", "Comercio (C)", "#1f77b4"),
        ("I", "Industria (I)", "#a52a2a"),
        ("E", "Educación (E)", "#2f4f4f"),
        ("O", "Oficinas (O)", "#d4a017"),
        ("D", "Deporte (D)", "#17becf"),
        ("S", "Salud (S)", "#9467bd"),
    ]
    for dc, lbl, col in palette:
        ax.plot(df["year"], df[f"FUN_GS_{dc}_k01"], lw=1.4, color=col, label=lbl)
    ax.set_title("Figura 8 (Replicada y actualizada). FUN según destinos no habitacionales en Gran Santiago, 1940–2025")
    ax.set_xlabel("Año")
    ax.set_ylabel("Hectáreas anuales (ha)")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False, ncol=3, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig08_fun_gs_no_hab_destinos.png")
    plt.close(fig)

    # 7. Diagnostico Formal: Razon theta_t^40 y Sesgo Look-Back vs Filtro FAR Global/Anual
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4))
    theta_gs = 100.0 * d80["FAC40_GS_k01"] / d80["SUN_obs_GS_k01"]
    theta_rm = 100.0 * d80["FAC40_RM_k01"] / d80["SUN_obs_RM_k01"]
    axes[0].plot(d80["year"], theta_rm, lw=1.8, color="#b83b5e", label=r"RM: $\theta_t^{40} = FAC_t^{40} / SUN_t^{\mathrm{obs}}$ (%)")
    axes[0].plot(d80["year"], theta_gs, lw=1.8, color="#2d82df", label=r"GS: $\theta_t^{40} = FAC_t^{40} / SUN_t^{\mathrm{obs}}$ (%)")
    axes[0].set_title(r"Panel A: Caída de proporción cubierta por ventana $W=40$ ($\theta_t^{40}$)")
    axes[0].set_xlabel("Año")
    axes[0].set_ylabel("Porcentaje del stock observado (%)")
    axes[0].grid(alpha=0.25)
    axes[0].legend(frameon=False, loc="lower left")

    axes[1].plot(df["year"], df["FUN_RM_k05"], lw=1.6, color="#2980b9", label=r"Filtro FAR global 2026 ($\kappa=0{,}05$)")
    axes[1].plot(df["year"], df["FUN_dynFAR_RM_k05"], lw=1.5, ls="--", color="#111111", label=r"Filtro FAR acumulado anual $B_i(t)/A_i \geq 0{,}05$")
    ax2 = axes[1].twinx()
    ax2.plot(df["year"], df["rho_pct_RM_k01"], lw=1.3, ls=":", color="#c0392b", label=r"Sesgo look-back $\rho_t$ (%, eje der.)")
    ax2.set_ylabel(r"Sesgo look-back $\rho_t = \beta_t / FUN_t^{\mathrm{ex\text{-}ante}}$ (%)", color="#c0392b")
    axes[1].set_title(r"Panel B: Filtro FAR global vs. anual ($\kappa=0{,}05$) y sesgo look-back $\rho_t$")
    axes[1].set_xlabel("Año")
    axes[1].set_ylabel("FUN RM (ha)")
    axes[1].grid(alpha=0.25)
    lines1, labels1 = axes[1].get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    axes[1].legend(lines1 + lines2, labels1 + labels2, frameon=False, loc="upper left", fontsize=8)
    fig.suptitle("Diagnósticos Formales sobre Microdatos SII 2026-2 (F02, F03 y Discusiones)", y=1.02)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig_diag_sesgos_y_potencial.png", bbox_inches="tight")
    plt.close(fig)

    # 8. D4-A & D4-C: Subcuenta de suelo subutilizado LS_t(kappa) y sensibilidad u_t (LN fijo vs LN(kappa))
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.5))
    ls_rm_resto_k05 = df["LS_acum_RM_k05"] - df["LS_acum_GS_k05"]
    ls_rm_resto_k01 = df["LS_acum_RM_k01"] - df["LS_acum_GS_k01"]
    axes[0].fill_between(df["year"], 0, df["LS_acum_RM_k05"], color="#e69f00", alpha=0.25, label=r"RM total ($\kappa=0{,}05$)")
    axes[0].plot(df["year"], df["LS_acum_RM_k05"], lw=1.8, color="#d55e00", label=r"RM total ($\kappa=0{,}05$)")
    axes[0].plot(df["year"], ls_rm_resto_k05, lw=1.6, ls="--", color="#009e73", label=r"RM Resto ($\kappa=0{,}05$)")
    axes[0].plot(df["year"], df["LS_acum_GS_k05"], lw=1.6, ls="-.", color="#0072b2", label=r"Gran Santiago ($\kappa=0{,}05$)")
    axes[0].plot(df["year"], df["LS_acum_RM_k01"], lw=1.4, ls=":", color="#222222", label=r"RM total ($\kappa=0{,}01$)")
    axes[0].set_title(r"Panel A: Trayectoria de subcuenta $LS_t(\kappa)$ (D4-A)")
    axes[0].set_xlabel("Año")
    axes[0].set_ylabel("Hectáreas subutilizadas acumuladas (ha)")
    axes[0].grid(alpha=0.25)
    axes[0].legend(frameon=False, loc="upper left", fontsize=8)

    axes[1].plot(d80["year"], d80["u_LN_fijo_GS_k05_pct"], lw=1.8, color="#0072b2", label=r"GS: $u_t$ sobre $LN$ fijo ($\kappa=0{,}05$)")
    axes[1].plot(d80["year"], d80["u_LN_kap_GS_k05_pct"], lw=1.6, ls="--", color="#0072b2", label=r"GS: $u_t$ sobre $LN(\kappa)$ ($\kappa=0{,}05$)")
    axes[1].plot(d80["year"], d80["u_LN_fijo_RM_k05_pct"], lw=1.8, color="#d55e00", label=r"RM: $u_t$ sobre $LN$ fijo ($\kappa=0{,}05$)")
    axes[1].plot(d80["year"], d80["u_LN_kap_RM_k05_pct"], lw=1.6, ls="--", color="#d55e00", label=r"RM: $u_t$ sobre $LN(\kappa)$ ($\kappa=0{,}05$)")
    axes[1].plot(d80["year"], d80["u_LN_fijo_RM_k01_pct"], lw=1.3, ls=":", color="#444444", label=r"RM: $u_t$ sobre $LN$ fijo ($\kappa=0{,}01$)")
    axes[1].set_title(r"Panel B: Sensibilidad de utilización $u_t$ ($LN$ fijo vs. $LN(\kappa)$)")
    axes[1].set_xlabel("Año")
    axes[1].set_ylabel("Tasa de utilización (%)")
    axes[1].grid(alpha=0.25)
    axes[1].legend(frameon=False, loc="upper left", fontsize=8)
    fig.suptitle(r"Subcuenta de Suelo Subutilizado $LS_t(\kappa)$ y Sensibilidad del Denominador ($D4\text{-}A$ vs. $D4\text{-}C$)", y=1.02)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "fig09_d4_subcuenta_LS_y_tasas_u.png", bbox_inches="tight")
    plt.close(fig)
    print("8 figuras re-exportadas con mathtext limpio.")


if __name__ == "__main__":
    main()
