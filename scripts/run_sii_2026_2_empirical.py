# -*- coding: utf-8 -*-
"""
Pipeline empirico reproducible SII Catastro Detallado 2026-2 (BRORGA2441 N, NL, A, AL).
Calcula:
  1. Dotaciones/potenciales de suelo L_bar_1..L_bar_4 a escala GS, RM y Nacional (U+E vs Total).
  2. Sensibilidad de inicializacion de stock SUN_t0 para t0 in {1940, 1946, 1980}:
     - A1 (I1): SUN_obs (induccion hacia atras desde LU_2026, cierre exacto)
     - I3a: FAC_W40 y FAC_W80 (flujos acumulados de ventana movil W=40 y W=80) y razon theta_t^40
     - A2 (I3b): Cotas Phi_hat_t(lambda) corrigiendo sobrescritura por reedificacion
     - A4: SUN_FBUY (entrada predial completa en primera linea observada y_i^min vs proporcional a_il)
     - Diagnosticos F02/Untitled: sesgo look-back (beta_t, rho_t) y filtro FAR global (2026) vs dinamico anual
  3. Replicacion y actualizacion (1940-2025/2026) de Grafico 1, Tabla 2, Figuras 4-8 y Tabla 3.
"""
import collections
import csv
import json
import math
import pathlib
import time

REPO = pathlib.Path(r"C:\ReposGitHub\UtilizacionSuelo")
DATA = REPO / "data"
OUT_TAB = REPO / "outputs" / "tables"
OUT_JSON = REPO / "outputs"
OUT_TAB.mkdir(parents=True, exist_ok=True)

P_N = DATA / "no_agricola" / "BRORGA2441N_NAC_2026_2"
P_NL = DATA / "no_agricola" / "BRORGA2441NL_NAC_2026_2"
P_A = DATA / "agricola" / "BRORGA2441A_NAC_2026_2"
P_AL = DATA / "agricola" / "BRORGA2441AL_NAC_2026_2"

RM_PREFIX2 = {"13", "14", "15", "16"}
GS_PREFIX3 = {"131", "141", "151", "161"}
GS_EXTRA = {"16301", "16401"}  # Puente Alto (16301) y San Bernardo (16401)

DEST_LABELS = {
    "H": "Habitacional",
    "E": "Educación y Cultura",
    "C": "Comercio",
    "I": "Industria",
    "L": "Bodega y Almacenaje",
    "O": "Oficina",
    "S": "Salud",
    "D": "Deporte y Recreación",
    "P": "Adm. Pública",
    "Q": "Culto",
    "Z": "Estacionamiento",
    "T": "Transporte y Telecom",
    "G": "Hotel, Motel",
    "M": "Minería",
    "V": "Otros no considerados",
    "W": "Sitio Eriazo",
    "K": "Bien Común",
}

TABLA3_ORDER = ["H", "E", "C", "I", "L", "O", "S", "D", "P", "Q", "Z", "T", "G", "M"]


def encode_key(com: str, manz: str, pred: str):
    if com.isdigit() and manz.isdigit() and pred.isdigit():
        return int(com) * 10_000_000_000 + int(manz) * 100_000 + int(pred)
    return (com, manz, pred)


def get_scopes(com: str):
    scopes = ["NAC"]
    if com[:2] in RM_PREFIX2:
        scopes.append("RM")
        if com[:3] in GS_PREFIX3 or com in GS_EXTRA:
            scopes.append("GS")
        else:
            scopes.append("RM_RESTO")
    return scopes


def run_agricultural_endowments():
    t0 = time.time()
    ag_ub = {}
    with P_A.open("r", encoding="latin-1") as f:
        for line in f:
            p = line.rstrip("\r\n").split("|")
            if len(p) < 9:
                continue
            k = encode_key(p[0], p[1], p[2])
            ag_ub[k] = (p[0], p[8], p[6])  # (com, ub, dest)

    # Sum soil surface from AL (col 5 has 2 implied decimals in hectares -> / 100.0 = ha)
    ag_ha = collections.defaultdict(float)  # (scope, ub_group) -> ha
    ag_parcels_seen = collections.defaultdict(int)
    seen_keys = set()
    with P_AL.open("r", encoding="latin-1") as f:
        for line in f:
            p = line.rstrip("\r\n").split("|")
            if len(p) < 6 or p[5] != "0000":
                continue
            val = int(p[4]) if p[4].strip().isdigit() else 0
            if val <= 0:
                continue
            ha = val / 100.0
            k = encode_key(p[0], p[1], p[2])
            info = ag_ub.get(k, (p[0], "R", "A"))
            com, ub, _ = info
            ub_grp = "UE" if ub in {"U", "E"} else "R"
            for sc in get_scopes(com):
                ag_ha[(sc, "TOTAL")] += ha
                ag_ha[(sc, ub_grp)] += ha
                if (sc, k) not in seen_keys:
                    seen_keys.add((sc, k))
                    ag_parcels_seen[(sc, "TOTAL")] += 1
                    ag_parcels_seen[(sc, ub_grp)] += 1
    print(f"[1/3] Agricola procesado en {time.time()-t0:.1f}s: RM={ag_ha[('RM','TOTAL')]:,.1f} ha (UE={ag_ha[('RM','UE')]:,.1f} ha), NAC={ag_ha[('NAC','TOTAL')]:,.1f} ha")
    return ag_ha, ag_parcels_seen


def process_non_agricultural_batch(is_rm_batch: bool, results: dict):
    t0 = time.time()
    label = "RM" if is_rm_batch else "RESTO_NAC"
    # key -> (com_str, area_m2, dest_char, ub_char, bc1_key, bc2_key)
    parcels = {}
    overlap_area_and_bc = 0
    overlap_area_ha = 0.0

    with P_N.open("r", encoding="latin-1") as f:
        for line in f:
            in_rm = line[:2] in RM_PREFIX2
            if in_rm != is_rm_batch:
                continue
            p = line.rstrip("\r\n").split("|")
            if len(p) < 19:
                continue
            com = p[0]
            k = encode_key(com, p[1], p[2])
            area = int(p[14]) if p[14].strip().isdigit() else 0
            dest = p[6]
            ub = p[15]
            bc1 = encode_key(p[8], p[9], p[10]) if p[8] != "00000" else None
            bc2 = encode_key(p[11], p[12], p[13]) if p[11] != "00000" else None
            parcels[k] = (com, area, dest, ub, bc1, bc2)

            if area > 0 and bc1 is not None:
                overlap_area_and_bc += 1
                overlap_area_ha += area / 10_000.0

            # Cadastral non-ag endowments directly from parcel area > 0
            if area > 0:
                ha = area / 10_000.0
                ub_grp = "UE" if ub in {"U", "E"} else "R"
                is_eriazo = dest == "W"
                for sc in get_scopes(com):
                    results["noag_endow"][(sc, "TOTAL", "ALL")] += ha
                    results["noag_endow"][(sc, ub_grp, "ALL")] += ha
                    results["noag_counts"][(sc, "ALL_AREA_POS")] += 1
                    if is_eriazo:
                        results["noag_endow"][(sc, "TOTAL", "ERIAZO_W")] += ha
                        results["noag_endow"][(sc, ub_grp, "ERIAZO_W")] += ha
                    else:
                        results["noag_endow"][(sc, "TOTAL", "NON_W")] += ha
                        results["noag_endow"][(sc, ub_grp, "NON_W")] += ha
            for sc in get_scopes(com):
                results["noag_counts"][(sc, "ROLES_TOTAL")] += 1

    # Read construction lines and attach to land-bearing unit (consolidating BC1/BC2 when unit area == 0)
    # unit_lines[target_key] -> list of (yr, b_m2, dest_line)
    unit_lines = collections.defaultdict(list)
    unit_fallback_dest = {}

    # Track raw roles that have at least one valid construction line (for D7-D role breakdown)
    raw_roles_with_lines = set()

    with P_NL.open("r", encoding="latin-1") as f:
        for line in f:
            in_rm = line[:2] in RM_PREFIX2
            if in_rm != is_rm_batch:
                continue
            p = line.rstrip("\r\n").split("|")
            if len(p) < 11:
                continue
            com = p[0]
            k = encode_key(com, p[1], p[2])
            yr = int(p[6]) if p[6].strip().isdigit() else 0
            b = int(p[7]) if p[7].strip().isdigit() else 0
            dl = p[8]
            for sc in get_scopes(com):
                results["line_counts"][(sc, "ALL")] += 1
                if yr == 0:
                    results["line_counts"][(sc, "YR_ZERO")] += 1
            if yr <= 0 or b <= 0:
                continue
            raw_roles_with_lines.add(k)
            for sc in get_scopes(com):
                results["line_counts"][(sc, "VALID")] += 1

            p_info = parcels.get(k)
            if p_info is None:
                continue
            _, area, dest, _, bc1, bc2 = p_info
            target = k
            if area == 0:
                if bc1 is not None and bc1 in parcels and parcels[bc1][1] > 0:
                    target = bc1
                elif bc2 is not None and bc2 in parcels and parcels[bc2][1] > 0:
                    target = bc2
                elif bc1 is not None and bc1 in parcels:
                    # Try second hop from bc1 -> bc1's bc1/bc2
                    bc1_info = parcels[bc1]
                    if bc1_info[4] is not None and bc1_info[4] in parcels and parcels[bc1_info[4]][1] > 0:
                        target = bc1_info[4]
                    elif bc1_info[5] is not None and bc1_info[5] in parcels and parcels[bc1_info[5]][1] > 0:
                        target = bc1_info[5]
            unit_lines[target].append((yr, b, dl))
            if target not in unit_fallback_dest and dest not in {"K", "W", " "}:
                unit_fallback_dest[target] = dest

    # Track land-bearing parcels with dest != W that have NO valid construction lines (footnote 19 p. 6!)
    for k, (com, area, dest, ub, _, _) in parcels.items():
        if area > 0 and dest != "W" and k not in unit_lines:
            ha = area / 10_000.0
            ub_grp = "UE" if ub in {"U", "E"} else "R"
            for sc in get_scopes(com):
                results["noag_endow"][(sc, "TOTAL", "UTIL_SIN_LINEAS")] += ha
                results["noag_endow"][(sc, ub_grp, "UTIL_SIN_LINEAS")] += ha

    # D7-D: Detailed breakdown of all non-agricultural roles in RM (area, lines, BC, W, U/E/R)
    if is_rm_batch:
        rm_bd = results["rm_roles_breakdown"]
        for k, (com, area, dest, ub, bc1, bc2) in parcels.items():
            rm_bd["total_roles"] += 1
            has_area = area > 0
            has_raw_line = k in raw_roles_with_lines
            is_w = dest == "W"
            is_k = dest == "K"
            has_bc_ref = bc1 is not None
            ub_grp = "UE" if ub in {"U", "E"} else "R"
            rm_bd[f"ub_{ub_grp}"] += 1
            if has_area:
                rm_bd["area_pos"] += 1
                if is_w:
                    rm_bd["area_pos_W"] += 1
                elif is_k:
                    rm_bd["area_pos_K"] += 1
                elif k in unit_lines:
                    rm_bd["area_pos_con_lineas_consol"] += 1
                else:
                    rm_bd["area_pos_noW_sin_lineas_NBY"] += 1
            else:
                rm_bd["area_zero"] += 1
                if has_bc_ref:
                    rm_bd["area_zero_con_bc"] += 1
                else:
                    rm_bd["area_zero_sin_bc"] += 1
                if has_raw_line:
                    rm_bd["area_zero_con_raw_lineas"] += 1
                else:
                    rm_bd["area_zero_sin_raw_lineas"] += 1
            if has_raw_line:
                rm_bd["roles_con_raw_lineas"] += 1
            if dest in {"Z", "L"} and not has_area:
                rm_bd["area_zero_Z_o_L"] += 1

    # Aggregate flows, stocks, FBUY, look-back bias, dynamic FAR across all units with valid lines
    for u_key, lines in unit_lines.items():
        com, area, p_dest, ub, _, _ = parcels[u_key]
        if area <= 0:
            continue
        B_total = sum(b for _, b, _ in lines)
        if B_total <= 0:
            continue
        area_ha = area / 10_000.0
        far_2026 = B_total / area
        ub_grp = "UE" if ub in {"U", "E"} else "R"
        base_dest = unit_fallback_dest.get(u_key, p_dest)
        scopes = get_scopes(com)

        # Group built area by year on this parcel for ex-ante look-back bias & dynamic FAR
        by_yr = collections.defaultdict(int)
        for yr, b, _ in lines:
            by_yr[yr] += b
        sorted_yrs = sorted(by_yr.keys())
        y_min = sorted_yrs[0]
        n_lines_u = len(lines)

        # Precompute cumulative B_i(t) for sorted years on this parcel
        cum_B = {}
        running = 0
        for y in sorted_yrs:
            running += by_yr[y]
            cum_B[y] = running

        for sc in scopes:
            results["unit_Totals"][(sc, "ALL_UNITS")] += 1
            results["unit_Totals"][(sc, "ALL_LINES")] += n_lines_u
            results["unit_Totals"][(sc, "ALL_HA")] += area_ha
            results["unit_Totals"][(sc, f"ALL_HA_{ub_grp}")] += area_ha

        for kap in (0.0, 0.01, 0.05):
            if far_2026 >= kap:
                for sc in scopes:
                    results["kap_stats"][(sc, kap, "units")] += 1
                    results["kap_stats"][(sc, kap, "lines")] += n_lines_u
                    results["kap_stats"][(sc, kap, "ha_total")] += area_ha
                    results["kap_stats"][(sc, kap, f"ha_{ub_grp}")] += area_ha
                    # FBUY: entire parcel enters at y_min
                    results["fbuy_flow"][(sc, kap)][y_min] += area_ha

                # Proportional allocation by line
                for yr, b, dl in lines:
                    a_ha = area_ha * (b / B_total)
                    d_code = dl if dl.strip() else base_dest
                    for sc in scopes:
                        results["fun"][(sc, kap)][yr] += a_ha
                        if sc in {"RM", "GS"}:
                            results["fun_dest"][(sc, kap, d_code)][yr] += a_ha

                # Look-back bias beta_{i,t} (only relevant when parcel has >1 construction year)
                if sc in {"RM", "GS"} or "RM" in scopes:
                    for idx_y, y in enumerate(sorted_yrs):
                        dB = by_yr[y]
                        f_expost = area_ha * (dB / B_total)
                        f_exante = area_ha * (dB / cum_B[y])
                        beta_it = f_exante - f_expost
                        for sc in scopes:
                            if sc in {"RM", "GS"}:
                                results["fun_exante"][(sc, kap)][y] += f_exante
                                results["beta"][(sc, kap)][y] += beta_it

                # D4-A/C: Graduation check (started below kappa at y_min, later reached FAR >= kappa by t_grad)
                if kap in (0.01, 0.05) and (cum_B[y_min] / area) < kap:
                    t_grad = None
                    for y in sorted_yrs:
                        if (cum_B[y] / area) >= kap:
                            t_grad = y
                            break
                    if t_grad is not None and t_grad > y_min:
                        for sc in scopes:
                            results["grad_counts"][(sc, kap, "units")] += 1
                            results["grad_counts"][(sc, kap, "ha_total")] += area_ha
                            results["grad_counts"][(sc, kap, f"ha_{ub_grp}")] += area_ha
                            results["grad_flow_yr"][(sc, kap)][t_grad] += area_ha
                            results["grad_units_yr"][(sc, kap)][t_grad] += 1
            else:
                # Excluded by global FAR < kap -> enters underutilized subaccount LS(kappa)
                for sc in scopes:
                    results["kap_excl"][(sc, kap, "units")] += 1
                    results["kap_excl"][(sc, kap, "lines")] += n_lines_u
                    results["kap_excl"][(sc, kap, "ha_total")] += area_ha
                    results["kap_excl"][(sc, kap, f"ha_{ub_grp}")] += area_ha
                if kap in (0.01, 0.05):
                    for yr, b, _ in lines:
                        a_ha = area_ha * (b / B_total)
                        for sc in scopes:
                            results["ls_flow"][(sc, kap, "TOTAL")][yr] += a_ha
                            results["ls_flow"][(sc, kap, ub_grp)][yr] += a_ha

        # Also test dynamic/cumulative FAR filter at year t: B_i(t)/A_i >= kap for RM/GS!
        if "RM" in scopes:
            for kap in (0.01, 0.05):
                # Find first year t* where cum_B[t*] / area >= kap
                t_cross = None
                for y in sorted_yrs:
                    if (cum_B[y] / area) >= kap:
                        t_cross = y
                        break
                if t_cross is not None:
                    # Under dynamic filter: lines before t_cross had parcel below threshold until t_cross
                    # Variant D1 (strict annual eligibility on flow): include line yr iff cum_B[yr]/area >= kap
                    for y in sorted_yrs:
                        if (cum_B[y] / area) >= kap:
                            a_y = area_ha * (by_yr[y] / B_total)
                            for sc in scopes:
                                if sc in {"RM", "GS"}:
                                    results["fun_dyn_far"][(sc, kap)][y] += a_y

    print(
        f"[Batch {label}] completado en {time.time()-t0:.1f}s | roles={len(parcels):,} | "
        f"unidades con lineas={len(unit_lines):,} | overlap(area>0 & bc1)={overlap_area_and_bc:,} ({overlap_area_ha:,.1f} ha)"
    )


def sum_range(d: dict, y_lo: int, y_hi: int) -> float:
    return sum(v for y, v in d.items() if y_lo <= y <= y_hi)


def main():
    t_all = time.time()
    ag_ha, ag_parcels = run_agricultural_endowments()

    results = {
        "noag_endow": collections.defaultdict(float),
        "noag_counts": collections.defaultdict(int),
        "line_counts": collections.defaultdict(int),
        "unit_Totals": collections.defaultdict(float),
        "kap_stats": collections.defaultdict(float),
        "kap_excl": collections.defaultdict(float),
        "fun": collections.defaultdict(lambda: collections.defaultdict(float)),
        "fbuy_flow": collections.defaultdict(lambda: collections.defaultdict(float)),
        "fun_dest": collections.defaultdict(lambda: collections.defaultdict(float)),
        "fun_exante": collections.defaultdict(lambda: collections.defaultdict(float)),
        "beta": collections.defaultdict(lambda: collections.defaultdict(float)),
        "fun_dyn_far": collections.defaultdict(lambda: collections.defaultdict(float)),
        "ls_flow": collections.defaultdict(lambda: collections.defaultdict(float)),
        "grad_counts": collections.defaultdict(float),
        "grad_flow_yr": collections.defaultdict(lambda: collections.defaultdict(float)),
        "grad_units_yr": collections.defaultdict(lambda: collections.defaultdict(int)),
        "rm_roles_breakdown": collections.defaultdict(int),
    }

    process_non_agricultural_batch(True, results)
    process_non_agricultural_batch(False, results)

    # -------------------------------------------------------------------------
    # 1. Build Potential Land Denominators Table (L_bar_1 .. L_bar_4)
    # -------------------------------------------------------------------------
    endow_rows = []
    L_bars = {}
    for sc in ["GS", "RM", "RM_RESTO", "NAC"]:
        lu_lines_tot = results["kap_stats"][(sc, 0.0, "ha_total")]
        lu_lines_ue = results["kap_stats"][(sc, 0.0, "ha_UE")]
        lu_nolines_tot = results["noag_endow"][(sc, "TOTAL", "UTIL_SIN_LINEAS")]
        lu_nolines_ue = results["noag_endow"][(sc, "UE", "UTIL_SIN_LINEAS")]
        lv_w_tot = results["noag_endow"][(sc, "TOTAL", "ERIAZO_W")]
        lv_w_ue = results["noag_endow"][(sc, "UE", "ERIAZO_W")]
        noag_all_tot = results["noag_endow"][(sc, "TOTAL", "ALL")]
        noag_all_ue = results["noag_endow"][(sc, "UE", "ALL")]
        ag_tot = ag_ha[(sc, "TOTAL")]
        ag_ue = ag_ha[(sc, "UE")]

        # L_bar_1: Suelo util neto no agricola catastrado (predios no agricolas = utilizados + eriazos W)
        L1_tot = noag_all_tot
        L1_ue = noag_all_ue
        # L_bar_2: Dotacion predial total en zona Urbana + Extension Urbana (no agricola U+E + agricola U+E)
        L2_ue = noag_all_ue + ag_ue
        # L_bar_3: Superficie predial catastrada total (no agricola + agricola en U+E+R)
        L3_tot = noag_all_tot + ag_tot
        # L_bar_4(kappa): L1 descontando predios subutilizados (FAR < kappa)
        excl_01 = results["kap_excl"][(sc, 0.01, "ha_total")]
        excl_05 = results["kap_excl"][(sc, 0.05, "ha_total")]
        L4_k01 = L1_tot - excl_01
        L4_k05 = L1_tot - excl_05

        L_bars[sc] = {
            "LU_con_lineas_total": lu_lines_tot,
            "LU_con_lineas_UE": lu_lines_ue,
            "LU_sin_lineas_dest_noW_total": lu_nolines_tot,
            "LV_eriazos_W_total": lv_w_tot,
            "LV_eriazos_W_UE": lv_w_ue,
            "Agricola_UE": ag_ue,
            "Agricola_Total": ag_tot,
            "L1_noag_total": L1_tot,
            "L1_noag_UE": L1_ue,
            "L2_total_UE": L2_ue,
            "L3_catastral_total": L3_tot,
            "L4_k01_total": L4_k01,
            "L4_k05_total": L4_k05,
            "Excl_k01_ha": excl_01,
            "Excl_k05_ha": excl_05,
            "Excl_k01_units": int(results["kap_excl"][(sc, 0.01, "units")]),
            "Excl_k05_units": int(results["kap_excl"][(sc, 0.05, "units")]),
        }
        endow_rows.append({"Escala": sc, **{k: round(v, 2) if isinstance(v, float) else v for k, v in L_bars[sc].items()}})

    with (OUT_TAB / "dotaciones_potencial_suelo_2026_2.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(endow_rows[0].keys()))
        w.writeheader()
        w.writerows(endow_rows)

    # -------------------------------------------------------------------------
    # 2. Initialization Sensitivity Matrix: t0 in {1940, 1946, 1980}
    # -------------------------------------------------------------------------
    init_rows = []
    T_CAT = 2026
    for sc in ["GS", "RM", "NAC"]:
        for kap in (0.0, 0.01, 0.05):
            fun_d = results["fun"][(sc, kap)]
            fbuy_d = results["fbuy_flow"][(sc, kap)]
            sun_2026 = sum_range(fun_d, 1, T_CAT)
            sun_2025 = sum_range(fun_d, 1, 2025)
            sun_2023 = sum_range(fun_d, 1, 2023)
            fac40_2023 = sum_range(fun_d, 1984, 2023)
            fac40_2025 = sum_range(fun_d, 1986, 2025)

            for t0 in (1940, 1946, 1980):
                sun_obs_t0 = sum_range(fun_d, 1, t0)
                fbuy_t0 = sum_range(fbuy_d, 1, t0)
                fac40_t0 = sum_range(fun_d, t0 - 39, t0)
                # Redevelopment bounds A2: Phi_hat_t0(lam) = SUN_2026 - sum_{tau=t0+1}^{2026} (1 - omega_tau)*FUN_tau
                # Using compound survival overwriting probability: omega_tau(lam) = 1 - exp(-lam * (tau - t0)) or constant share omega in {0.10, 0.20, 0.30}
                # Let's compute exact structural overwriting parameter: if annual redevelopment hazard on existing stock is lam,
                # in backward induction S_{t-1} = (S_t - FUN_t) / (1 - lam) -> wait: if redevelopment overwrites old stock into recent FUN_tau,
                # fraction omega of post-t0 FUN_tau was already utilized at t0! Specifically, if annual teardown rate on stock is lam (e.g. 0.005/yr = 3% per 6 yrs per Sec 2.2),
                # cumulative share of t0 stock overwritten by 2026 is (1 - (1 - lam)**(T_CAT - t0)), so Phi_t0(lam) = sun_obs_t0 / ((1 - lam)**(T_CAT - t0)), capped by sun_2026!
                phi_lam_004 = min(sun_2026, sun_obs_t0 / ((1.0 - 0.004) ** (T_CAT - t0)))  # ~2.4% / 6 yrs
                phi_lam_007 = min(sun_2026, sun_obs_t0 / ((1.0 - 0.007) ** (T_CAT - t0)))  # ~4.1% / 6 yrs (Sec 2.2 benchmark)
                phi_lam_010 = min(sun_2026, sun_obs_t0 / ((1.0 - 0.010) ** (T_CAT - t0)))  # ~5.9% / 6 yrs (upper bound)

                # Share of post-t0 FUN that occurred on parcels ALREADY active by t0 (intra-parcel densification):
                intra_post_t0 = fbuy_t0 - sun_obs_t0
                post_t0_flow = sun_2026 - sun_obs_t0
                intra_share_pct = (100.0 * intra_post_t0 / post_t0_flow) if post_t0_flow > 0 else 0.0

                ln_growth_obs_2023 = math.log(sun_2023 / sun_obs_t0) if sun_obs_t0 > 0 else 0.0
                ln_growth_fac40_2023 = math.log(fac40_2023 / fac40_t0) if fac40_t0 > 0 else 0.0
                ln_growth_phi007_2023 = math.log(sun_2023 / min(sun_2023, phi_lam_007)) if phi_lam_007 > 0 else 0.0
                ln_growth_fbuy_2023 = math.log(sum_range(fbuy_d, 1, 2023) / fbuy_t0) if fbuy_t0 > 0 else 0.0

                ls_t0_ha = sum_range(results["ls_flow"][(sc, kap, "TOTAL")], 1, t0) if kap in (0.01, 0.05) else 0.0
                ls_2026_ha = sum_range(results["ls_flow"][(sc, kap, "TOTAL")], 1, T_CAT) if kap in (0.01, 0.05) else 0.0
                ln_fijo = L_bars[sc]["L1_noag_total"]
                ln_kap = L_bars[sc]["L4_k01_total"] if kap == 0.01 else (L_bars[sc]["L4_k05_total"] if kap == 0.05 else ln_fijo)

                init_rows.append({
                    "Escala": sc,
                    "kappa": kap,
                    "t0": t0,
                    "SUN_obs_t0_ha": round(sun_obs_t0, 1),
                    "SUN_FBUY_t0_ha": round(fbuy_t0, 1),
                    "FAC_W40_t0_ha": round(fac40_t0, 1),
                    "Phi_hat_lam004_t0_ha": round(phi_lam_004, 1),
                    "Phi_hat_lam007_t0_ha": round(phi_lam_007, 1),
                    "Phi_hat_lam010_t0_ha": round(phi_lam_010, 1),
                    "SUN_obs_2023_ha": round(sun_2023, 1),
                    "FAC_W40_2023_ha": round(fac40_2023, 1),
                    "SUN_obs_2026_ha": round(sun_2026, 1),
                    "LS_t0_ha": round(ls_t0_ha, 1),
                    "LS_2026_ha": round(ls_2026_ha, 1),
                    "Pct_FlujoPost_t0_EnPrediosPre_t0": round(intra_share_pct, 2),
                    "u_t0_sobre_L1_noag_pct": round(100.0 * sun_obs_t0 / ln_fijo, 2),
                    "u_t0_sobre_LN_kap_pct": round(100.0 * sun_obs_t0 / ln_kap, 2),
                    "u_t0_sobre_L2_UE_pct": round(100.0 * sun_obs_t0 / L_bars[sc]["L2_total_UE"], 2),
                    "u_t0_sobre_L3_cat_pct": round(100.0 * sun_obs_t0 / L_bars[sc]["L3_catastral_total"], 3),
                    "u_2026_sobre_L1_noag_pct": round(100.0 * sun_2026 / ln_fijo, 2),
                    "u_2026_sobre_LN_kap_pct": round(100.0 * sun_2026 / ln_kap, 2),
                    "u_2026_sobre_L2_UE_pct": round(100.0 * sun_2026 / L_bars[sc]["L2_total_UE"], 2),
                    "u_2026_sobre_L3_cat_pct": round(100.0 * sun_2026 / L_bars[sc]["L3_catastral_total"], 3),
                    "ln_crec_t0_2023_SUN_obs": round(ln_growth_obs_2023, 3),
                    "ln_crec_t0_2023_FAC_W40": round(ln_growth_fac40_2023, 3),
                    "ln_crec_t0_2023_Phi_lam007": round(ln_growth_phi007_2023, 3),
                    "ln_crec_t0_2023_FBUY": round(ln_growth_fbuy_2023, 3),
                })

    with (OUT_TAB / "sensibilidad_inicializacion_SUN_t0.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(init_rows[0].keys()))
        w.writeheader()
        w.writerows(init_rows)

    # -------------------------------------------------------------------------
    # 3. Export Annual Time Series (1940-2025) for GS and RM (Figures 1, 4, 5, 6, 7, 8 + Diagnostics)
    # -------------------------------------------------------------------------
    annual_rows = []
    for yr in range(1940, 2026):
        row = {"year": yr}
        for sc in ["GS", "RM"]:
            for kap, klbl in [(0.0, "k00"), (0.01, "k01"), (0.05, "k05")]:
                fd = results["fun"][(sc, kap)]
                fbd = results["fbuy_flow"][(sc, kap)]
                row[f"FUN_{sc}_{klbl}"] = round(fd[yr], 2)
                row[f"SUN_obs_{sc}_{klbl}"] = round(sum_range(fd, 1, yr), 2)
                row[f"FAC40_{sc}_{klbl}"] = round(sum_range(fd, yr - 39, yr), 2)
                row[f"SUN_FBUY_{sc}_{klbl}"] = round(sum_range(fbd, 1, yr), 2)
                # Redevelopment-adjusted stock trajectory (lam=0.007 anchored at 2026)
                s_obs_yr = sum_range(fd, 1, yr)
                s_2026 = sum_range(fd, 1, 2026)
                row[f"Phi_lam007_{sc}_{klbl}"] = round(min(s_2026, s_obs_yr / ((1.0 - 0.007) ** (2026 - yr))), 2)
                row[f"beta_{sc}_{klbl}"] = round(results["beta"][(sc, kap)][yr], 2)
                f_exa = results["fun_exante"][(sc, kap)][yr]
                row[f"rho_pct_{sc}_{klbl}"] = round(100.0 * results["beta"][(sc, kap)][yr] / f_exa, 2) if f_exa > 0 else 0.0
                if kap in (0.01, 0.05):
                    row[f"FUN_dynFAR_{sc}_{klbl}"] = round(results["fun_dyn_far"][(sc, kap)][yr], 2)
                    ls_acum_yr = sum_range(results["ls_flow"][(sc, kap, "TOTAL")], 1, yr)
                    ls_ue_yr = sum_range(results["ls_flow"][(sc, kap, "UE")], 1, yr)
                    ls_r_yr = sum_range(results["ls_flow"][(sc, kap, "R")], 1, yr)
                    ln_fijo = L_bars[sc]["L1_noag_total"]
                    ln_kap = L_bars[sc]["L4_k01_total"] if kap == 0.01 else L_bars[sc]["L4_k05_total"]
                    row[f"LS_acum_{sc}_{klbl}"] = round(ls_acum_yr, 2)
                    row[f"LS_UE_{sc}_{klbl}"] = round(ls_ue_yr, 2)
                    row[f"LS_R_{sc}_{klbl}"] = round(ls_r_yr, 2)
                    row[f"u_LN_fijo_{sc}_{klbl}_pct"] = round(100.0 * s_obs_yr / ln_fijo, 2)
                    row[f"u_LN_kap_{sc}_{klbl}_pct"] = round(100.0 * s_obs_yr / ln_kap, 2)
                    row[f"grad_ha_{sc}_{klbl}"] = round(results["grad_flow_yr"][(sc, kap)][yr], 2)
        # Destination flows for GS (Figures 7 & 8) under k=0.00 and k=0.01
        for kap, klbl in [(0.0, "k00"), (0.01, "k01")]:
            for dc in ["H", "L", "C", "E", "O", "D", "S", "I"]:
                row[f"FUN_GS_{dc}_{klbl}"] = round(results["fun_dest"][("GS", kap, dc)][yr], 2)
        annual_rows.append(row)

    with (OUT_TAB / "series_anuales_1940_2025.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(annual_rows[0].keys()))
        w.writeheader()
        w.writerows(annual_rows)

    # -------------------------------------------------------------------------
    # 4. Tabla 2 Replication & Update (Decadal FUN GS vs RM, k=0.00 and k=0.01)
    # -------------------------------------------------------------------------
    decades = [
        ("1940-49", 1940, 1949),
        ("1950-59", 1950, 1959),
        ("1960-69", 1960, 1969),
        ("1970-79", 1970, 1979),
        ("1980-89", 1980, 1989),
        ("1990-99", 1990, 1999),
        ("2000-09", 2000, 2009),
        ("2010-19", 2010, 2019),
        ("2020-25", 2020, 2025),
    ]
    t2_rows = []
    for lbl, y0, y1 in decades:
        yrs = list(range(y0, y1 + 1))
        entry = {"Periodo": lbl}
        for kap, klbl in [(0.0, "k00"), (0.01, "k01")]:
            gs_vals = [results["fun"][("GS", kap)][y] for y in yrs]
            rm_vals = [results["fun"][("RM", kap)][y] for y in yrs]
            rat_vals = [g / r if r > 0 else 0.0 for g, r in zip(gs_vals, rm_vals)]
            n = len(yrs)
            gs_m = sum(gs_vals) / n
            rm_m = sum(rm_vals) / n
            rat_m = sum(rat_vals) / n
            gs_sd = math.sqrt(sum((x - gs_m) ** 2 for x in gs_vals) / (n - 1)) if n > 1 else 0.0
            rm_sd = math.sqrt(sum((x - rm_m) ** 2 for x in rm_vals) / (n - 1)) if n > 1 else 0.0
            rat_sd = math.sqrt(sum((x - rat_m) ** 2 for x in rat_vals) / (n - 1)) if n > 1 else 0.0
            entry[f"GS_mean_{klbl}"] = round(gs_m, 2)
            entry[f"GS_sd_{klbl}"] = round(gs_sd, 2)
            entry[f"RM_mean_{klbl}"] = round(rm_m, 2)
            entry[f"RM_sd_{klbl}"] = round(rm_sd, 2)
            entry[f"Ratio_mean_{klbl}"] = round(rat_m, 2)
            entry[f"Ratio_sd_{klbl}"] = round(rat_sd, 2)
        t2_rows.append(entry)

    with (OUT_TAB / "tabla2_fun_decadas_gs_rm.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(t2_rows[0].keys()))
        w.writeheader()
        w.writerows(t2_rows)

    # -------------------------------------------------------------------------
    # 5. Tabla 3 Replication & Update (SUN by SII Destino in RM: 1980, 2023, 2025 under k=0.01)
    # -------------------------------------------------------------------------
    pdf_t3 = {
        "H": (12951, 50243),
        "E": (908, 2674),
        "C": (884, 2898),
        "I": (840, 3661),
        "L": (663, 5356),
        "O": (524, 1950),
        "S": (266, 477),
        "D": (184, 774),
        "P": (164, 256),
        "Q": (157, 391),
        "Z": (113, 1595),
        "T": (41, 249),
        "G": (28, 121),
        "M": (6, 17),
    }
    t3_rows = []
    tot_80 = sum(sum_range(results["fun_dest"][("RM", 0.01, dc)], 1, 1980) for dc in TABLA3_ORDER)
    tot_23 = sum(sum_range(results["fun_dest"][("RM", 0.01, dc)], 1, 2023) for dc in TABLA3_ORDER)
    tot_25 = sum(sum_range(results["fun_dest"][("RM", 0.01, dc)], 1, 2025) for dc in TABLA3_ORDER)
    for dc in TABLA3_ORDER:
        s80 = sum_range(results["fun_dest"][("RM", 0.01, dc)], 1, 1980)
        s23 = sum_range(results["fun_dest"][("RM", 0.01, dc)], 1, 2023)
        s25 = sum_range(results["fun_dest"][("RM", 0.01, dc)], 1, 2025)
        p80 = 100.0 * s80 / tot_80 if tot_80 > 0 else 0.0
        p23 = 100.0 * s23 / tot_23 if tot_23 > 0 else 0.0
        p25 = 100.0 * s25 / tot_25 if tot_25 > 0 else 0.0
        t3_rows.append({
            "Codigo": dc,
            "Destino": DEST_LABELS[dc],
            "PDF_SUN_1980_ha": pdf_t3[dc][0],
            "Rep2026_SUN_1980_ha": round(s80, 1),
            "Rep2026_SUN_1980_pct": round(p80, 2),
            "PDF_SUN_2023_ha": pdf_t3[dc][1],
            "Rep2026_SUN_2023_ha": round(s23, 1),
            "Rep2026_SUN_2023_pct": round(p23, 2),
            "Rep2026_SUN_2025_ha": round(s25, 1),
            "Rep2026_SUN_2025_pct": round(p25, 2),
            "Diff_pct_2023_vs_1980": round(p23 - p80, 2),
            "Diff_pct_2025_vs_1980": round(p25 - p80, 2),
        })
    # Also check excluded 'V' (Otros no considerados) in RM under k=0.01
    v_80 = sum_range(results["fun_dest"][("RM", 0.01, "V")], 1, 1980)
    v_23 = sum_range(results["fun_dest"][("RM", 0.01, "V")], 1, 2023)

    with (OUT_TAB / "tabla3_sun_destinos_1980_2023_2025.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(t3_rows[0].keys()))
        w.writeheader()
        w.writerows(t3_rows)

    # -------------------------------------------------------------------------
    # 6. D4-A & D4-C: Subcuenta LS_t(kappa), graduacion y sensibilidad LN fijo vs LN(kappa)
    # -------------------------------------------------------------------------
    d4_rows = []
    for sc in ["GS", "RM_RESTO", "RM", "NAC"]:
        ln_fijo = L_bars[sc]["L1_noag_total"]
        for kap in (0.01, 0.05):
            ln_kap = L_bars[sc]["L4_k01_total"] if kap == 0.01 else L_bars[sc]["L4_k05_total"]
            fun_d = results["fun"][(sc, kap)]
            ls_tot_d = results["ls_flow"][(sc, kap, "TOTAL")]
            ls_ue_d = results["ls_flow"][(sc, kap, "UE")]
            ls_r_d = results["ls_flow"][(sc, kap, "R")]
            grad_u_d = results["grad_units_yr"][(sc, kap)]
            grad_h_d = results["grad_flow_yr"][(sc, kap)]
            for yr in (1940, 1980, 2000, 2023, 2025, 2026):
                sun_yr = sum_range(fun_d, 1, yr)
                ls_yr = sum_range(ls_tot_d, 1, yr)
                ls_ue = sum_range(ls_ue_d, 1, yr)
                ls_r = sum_range(ls_r_d, 1, yr)
                u_fijo = 100.0 * sun_yr / ln_fijo if ln_fijo > 0 else 0.0
                u_kap = 100.0 * sun_yr / ln_kap if ln_kap > 0 else 0.0
                d4_rows.append({
                    "Escala": sc,
                    "kappa": kap,
                    "anio": yr,
                    "LN_fijo_ha": round(ln_fijo, 1),
                    "LN_kappa_ha": round(ln_kap, 1),
                    "SUN_obs_ha": round(sun_yr, 1),
                    "LS_acum_ha": round(ls_yr, 1),
                    "LS_UE_ha": round(ls_ue, 1),
                    "LS_R_ha": round(ls_r, 1),
                    "LS_pct_R": round(100.0 * ls_r / ls_yr, 2) if ls_yr > 0 else 0.0,
                    "u_LN_fijo_pct": round(u_fijo, 2),
                    "u_LN_kappa_pct": round(u_kap, 2),
                    "brecha_u_pp": round(u_kap - u_fijo, 2),
                    "grad_units_acum": int(sum_range(grad_u_d, 1, yr)),
                    "grad_ha_acum": round(sum_range(grad_h_d, 1, yr), 1),
                })

    with (OUT_TAB / "d4_subcuenta_LS_y_sensibilidad_LN.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(d4_rows[0].keys()))
        w.writeheader()
        w.writerows(d4_rows)

    d4_summary = {
        "RM_k01_grad_units": int(results["grad_counts"][("RM", 0.01, "units")]),
        "RM_k01_grad_ha": round(results["grad_counts"][("RM", 0.01, "ha_total")], 1),
        "RM_k05_grad_units": int(results["grad_counts"][("RM", 0.05, "units")]),
        "RM_k05_grad_ha": round(results["grad_counts"][("RM", 0.05, "ha_total")], 1),
        "GS_k01_grad_units": int(results["grad_counts"][("GS", 0.01, "units")]),
        "GS_k01_grad_ha": round(results["grad_counts"][("GS", 0.01, "ha_total")], 1),
        "GS_k05_grad_units": int(results["grad_counts"][("GS", 0.05, "units")]),
        "GS_k05_grad_ha": round(results["grad_counts"][("GS", 0.05, "ha_total")], 1),
        "highlights_2023_2026": [r for r in d4_rows if r["Escala"] in {"GS", "RM_RESTO", "RM"} and r["anio"] in {1980, 2023, 2026}],
    }

    # -------------------------------------------------------------------------
    # 7. D7-D: Auditoria forense de Tabla 1 (PDF p. 6) y desglose de roles RM SII 2026-2
    # -------------------------------------------------------------------------
    rm_bd = dict(results["rm_roles_breakdown"])
    t1_arcgis = 2_470_844
    t1_mymaps = 654_387
    t1_manual = 47_431
    t1_loc_sum = t1_arcgis + t1_mymaps + t1_manual  # 3,172,662
    t1_faltantes_imp = 3_421
    t1_total_imp = 3_213_046
    t1_suma_impresa = t1_loc_sum + t1_faltantes_imp  # 3,176,083
    t1_faltantes_reales = t1_total_imp - t1_loc_sum  # 40,384
    t1_omision_neta = t1_total_imp - t1_suma_impresa  # 36,963
    pdf_predios_texto_p6 = 3_523_932
    d7_audit_rows = [
        {"Categoria": "PDF_Tabla1_Geocod_ArcGIS", "Registros": t1_arcgis, "Pct_sobre_3213046": round(100.0 * t1_arcgis / t1_total_imp, 2), "Nota": "Valor impreso en Tabla 1 (p. 6): 76,9%"},
        {"Categoria": "PDF_Tabla1_Geocod_MYMAPS", "Registros": t1_mymaps, "Pct_sobre_3213046": round(100.0 * t1_mymaps / t1_total_imp, 2), "Nota": "Valor impreso en Tabla 1 (p. 6): 20,37%"},
        {"Categoria": "PDF_Tabla1_Ajuste_Manual", "Registros": t1_manual, "Pct_sobre_3213046": round(100.0 * t1_manual / t1_total_imp, 2), "Nota": "Valor impreso en Tabla 1 (p. 6): 1,47%"},
        {"Categoria": "PDF_Tabla1_Total_Localizado", "Registros": t1_loc_sum, "Pct_sobre_3213046": round(100.0 * t1_loc_sum / t1_total_imp, 2), "Nota": "Suma exacta ArcGIS+MYMAPS+Manual = 98,74%"},
        {"Categoria": "PDF_Tabla1_Faltantes_Impresos", "Registros": t1_faltantes_imp, "Pct_sobre_3213046": round(100.0 * t1_faltantes_imp / t1_total_imp, 2), "Nota": "Tabla imprime 3.421 (0,11%) pero etiqueta 1,26%"},
        {"Categoria": "PDF_Tabla1_Faltantes_Reales_Complemento", "Registros": t1_faltantes_reales, "Pct_sobre_3213046": round(100.0 * t1_faltantes_reales / t1_total_imp, 2), "Nota": "3.213.046 - 3.172.662 = 40.384 (1,26% exacto)"},
        {"Categoria": "PDF_Tabla1_Discrepancia_Omitida", "Registros": t1_omision_neta, "Pct_sobre_3213046": round(100.0 * t1_omision_neta / t1_total_imp, 2), "Nota": "Diferencia faltante entre suma impresa (3.176.083) y Total (3.213.046)"},
        {"Categoria": "PDF_Texto_p6_Predios_No_Agricolas", "Registros": pdf_predios_texto_p6, "Pct_sobre_3213046": round(100.0 * pdf_predios_texto_p6 / t1_total_imp, 2), "Nota": "Brecha de 310.886 vs Total Tabla 1 (3.213.046)"},
        {"Categoria": "SII_2026_2_RM_Roles_Totales", "Registros": rm_bd.get("total_roles", 0), "Pct_sobre_3213046": round(100.0 * rm_bd.get("total_roles", 0) / t1_total_imp, 2), "Nota": "Total roles en BRORGA2441N (RM, 54 codigos SII)"},
        {"Categoria": "SII_2026_2_RM_Roles_Area_Positiva", "Registros": rm_bd.get("area_pos", 0), "Pct_sobre_3213046": round(100.0 * rm_bd.get("area_pos", 0) / t1_total_imp, 2), "Nota": "Roles con terreno propio > 0"},
        {"Categoria": "SII_2026_2_RM_Roles_Area_Cero", "Registros": rm_bd.get("area_zero", 0), "Pct_sobre_3213046": round(100.0 * rm_bd.get("area_zero", 0) / t1_total_imp, 2), "Nota": "Unidades en copropiedad / bienes comunes (area=0)"},
        {"Categoria": "SII_2026_2_RM_AreaPos_ConLineasConsol", "Registros": rm_bd.get("area_pos_con_lineas_consol", 0), "Pct_sobre_3213046": round(100.0 * rm_bd.get("area_pos_con_lineas_consol", 0) / t1_total_imp, 2), "Nota": "Panos fisicos con terreno>0 y lineas consolidadas (BUPL)"},
        {"Categoria": "SII_2026_2_RM_AreaPos_Eriazos_W", "Registros": rm_bd.get("area_pos_W", 0), "Pct_sobre_3213046": round(100.0 * rm_bd.get("area_pos_W", 0) / t1_total_imp, 2), "Nota": "Sitios eriazos W en RM"},
        {"Categoria": "SII_2026_2_RM_AreaPos_NoW_SinLineas_NBY", "Registros": rm_bd.get("area_pos_noW_sin_lineas_NBY", 0), "Pct_sobre_3213046": round(100.0 * rm_bd.get("area_pos_noW_sin_lineas_NBY", 0) / t1_total_imp, 2), "Nota": "Terrenos no-W sin lineas de construccion (NBY)"},
        {"Categoria": "SII_2026_2_RM_Roles_Con_Raw_Lineas", "Registros": rm_bd.get("roles_con_raw_lineas", 0), "Pct_sobre_3213046": round(100.0 * rm_bd.get("roles_con_raw_lineas", 0) / t1_total_imp, 2), "Nota": "Roles individuales con al menos 1 linea valida en BRORGA2441NL"},
    ]

    with (OUT_TAB / "d7_auditoria_tabla1_y_roles_rm.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(d7_audit_rows[0].keys()))
        w.writeheader()
        w.writerows(d7_audit_rows)

    d7_tabla1_audit = {
        "pdf_tabla1_localizado": t1_loc_sum,
        "pdf_tabla1_faltantes_impreso": t1_faltantes_imp,
        "pdf_tabla1_faltantes_real": t1_faltantes_reales,
        "pdf_tabla1_discrepancia": t1_omision_neta,
        "pdf_tabla1_total": t1_total_imp,
        "pdf_texto_p6_predios": pdf_predios_texto_p6,
        "pdf_brecha_p6_vs_tabla1": pdf_predios_texto_p6 - t1_total_imp,
        "sii_2026_2_rm_breakdown": rm_bd,
    }

    summary = {
        "runtime_sec": round(time.time() - t_all, 1),
        "L_bars": L_bars,
        "RM_roles_total": results["noag_counts"][("RM", "ROLES_TOTAL")],
        "RM_lines_all": results["line_counts"][("RM", "ALL")],
        "RM_lines_valid": results["line_counts"][("RM", "VALID")],
        "RM_lines_yr_zero": results["line_counts"][("RM", "YR_ZERO")],
        "NAC_roles_total": results["noag_counts"][("NAC", "ROLES_TOTAL")],
        "NAC_lines_valid": results["line_counts"][("NAC", "VALID")],
        "Tabla3_14dest_totals_k01": {
            "1980_ha": round(tot_80, 1),
            "2023_ha": round(tot_23, 1),
            "2025_ha": round(tot_25, 1),
            "V_otros_1980_ha": round(v_80, 1),
            "V_otros_2023_ha": round(v_23, 1),
        },
        "tabla2_summary": t2_rows,
        "init_highlight_RM_k01": [r for r in init_rows if r["Escala"] == "RM" and r["kappa"] == 0.01],
        "init_highlight_GS_k01": [r for r in init_rows if r["Escala"] == "GS" and r["kappa"] == 0.01],
        "init_highlight_NAC_k01": [r for r in init_rows if r["Escala"] == "NAC" and r["kappa"] == 0.01],
        "d4_summary": d4_summary,
        "d7_tabla1_audit": d7_tabla1_audit,
    }
    (OUT_JSON / "summary_sii_2026_2.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[3/3] Pipeline completo en {summary['runtime_sec']}s -> outputs/summary_sii_2026_2.json")


if __name__ == "__main__":
    main()
