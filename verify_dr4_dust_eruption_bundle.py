#!/usr/bin/env python3
"""Standalone zero-dependency verifier for AS-023 (16 checks, Python stdlib only)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGS = ROOT / "figures"

CHECKS: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    CHECKS.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_csv(name: str) -> list[dict]:
    with open(DATA / name, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    # 1. Manifest & SHA-256 integrity
    manifest = json.loads((ROOT / "SHA256_MANIFEST.json").read_text(encoding="utf-8"))
    bad_hashes = [
        rel for rel, expected in manifest["files"].items()
        if not (ROOT / rel).exists() or sha256(ROOT / rel) != expected
    ]
    check("C01_manifest_sha256", len(bad_hashes) == 0 and len(manifest["files"]) >= 10,
          f"{len(manifest['files'])} files hashed, {len(bad_hashes)} mismatches")

    # 2. Figures exist and non-trivial PNGs
    f1 = FIGS / "fig1_as023_1908_dust_eruption_and_ztf_dips.png"
    f2 = FIGS / "fig2_as023_vari_summary_gonly_trap_and_census.png"
    check("C02_figures_png", f1.exists() and f2.exists() and f1.stat().st_size > 100000 and f2.stat().st_size > 100000,
          f"fig1={f1.stat().st_size} B, fig2={f2.stat().st_size} B")

    # 3. Summary JSON schema
    summ = json.loads((DATA / "as023_summary.json").read_text(encoding="utf-8"))
    check("C03_summary_schema", summ["study_id"] == "AS-023" and "hero_1908310667480617344" in summ,
          f"study_id={summ['study_id']}")

    # 4. G-only trap totals & window step jump
    gbins = load_csv("dr4_vari_summary_gonly_trap_by_gmag.csv")
    n_tot_bins = sum(int(r["n_total"]) for r in gbins)
    n_go_bins = sum(int(r["n_g_only"]) for r in gbins)
    pct_bright = float(gbins[1]["pct_g_only"])
    pct_faint = float(gbins[-1]["pct_g_only"])
    check("C04_gonly_trap_and_g13_jump",
          abs(n_tot_bins - 10155) <= 10 and n_go_bins >= 2880 and pct_faint > 2.4 * pct_bright,
          f"N={n_tot_bins}, G-only={n_go_bins}, G=[11,12.5)={pct_bright}% -> G=[14.5,15.1)={pct_faint}%")

    # 5. 433 orphan vari_summary IDs absent from gaia_source
    orph = load_csv("dr4_vari_summary_433_orphan_ids.csv")
    n_orph_go = sum(1 for r in orph if max(float(r["r_bp_g"]), float(r["r_rp_g"])) < 0.35)
    check("C05_433_orphan_vari_summary_ids", len(orph) == 433 and n_orph_go == 412,
          f"orphans={len(orph)}, G-only={n_orph_go} ({100.0*n_orph_go/len(orph):.2f}%)")

    # 6. 99.64% of valid G-only artifacts are astrometrically perturbed or 2-param
    gt = summ["gonly_artifact_trap"]
    check("C06_gonly_astrometric_origin",
          gt["n_g_only_astrom_perturbed_or_2p"] == 2463 and gt["n_g_only_valid"] == 2472 and gt["ipd_ge_10"]["odds_ratio"] > 40.0,
          f"{gt['n_g_only_astrom_perturbed_or_2p']}/{gt['n_g_only_valid']} ({gt['pct_g_only_astrom_perturbed_or_2p']}%), OR={gt['ipd_ge_10']['odds_ratio']}")

    # 7. High-|b| 226-star vetted sweep & 191 clean ccf=0000 Poisson upper limit
    vet = load_csv("as023_226_high_b_dippers_neowise_vetted.csv")
    clean191 = [r for r in vet if r["is_control"] == "False" and r["aw_ccf"] == "0000" and (r["aw_W1mag"] == "" or float(r["aw_W1mag"]) >= 8.0)]
    erupt191 = [r for r in clean191 if r["nw_dw2_bright"] != "" and float(r["nw_dw2_bright"]) >= 0.40 and r["nw_dw12_redden"] != "" and float(r["nw_dw12_redden"]) >= 0.25]
    ul_calc = 100.0 * (-math.log(0.05)) / len(clean191)
    check("C07_high_b_191_clean_poisson_ul",
          len(vet) == 226 and len(clean191) == 191 and len(erupt191) == 0 and abs(ul_calc - 1.57) < 0.05,
          f"vetted={len(vet)}, clean_ccf0000={len(clean191)}, eruptions={len(erupt191)}, 95% UL={ul_calc:.2f}%")

    # 8. Hero DR4 1908310667480617344 NEOWISE-R 10-yr baseline & peak eruption
    ep19 = load_csv("dr4_1908310667480617344_neowise_planck_evolution.csv")
    base19 = [r for r in ep19 if float(r["year"]) <= 2018.6]
    peak19 = max(ep19, key=lambda r: float(r["dw2_bright"]))
    check("C08_hero_1908_neowise_eruption",
          len(ep19) == 22 and len(base19) == 10 and float(peak19["dw2_bright"]) >= 1.28 and float(peak19["flux_ratio_w2"]) >= 3.25,
          f"visits={len(ep19)}, base={len(base19)}, peak={peak19['year']} dW2=+{peak19['dw2_bright']} ({peak19['flux_ratio_w2']}x)")

    # 9. Hero Planck thermodynamics (T_dust, f_IR, R_eff expansion)
    t_pk = float(peak19["t_dust_k"])
    fir_pk = float(peak19["f_ir"])
    r_2019 = float([r for r in ep19 if abs(float(r["year"]) - 2019.91) < 0.1][0]["r_cloud_eff_au"])
    r_2023 = float([r for r in ep19 if abs(float(r["year"]) - 2023.47) < 0.1][0]["r_cloud_eff_au"])
    check("C09_hero_planck_thermodynamics",
          1200.0 <= t_pk <= 1350.0 and 0.10 <= fir_pk <= 0.12 and r_2023 > 2.0 * r_2019,
          f"T_peak={t_pk} K, f_IR={fir_pk:.4f}, R_eff={r_2019:.4f} -> {r_2023:.4f} AU ({r_2023/r_2019:.2f}x)")

    # 10. Hero ZTF DR23 clean epoch count & deepest extinction dip (2.65 mag!)
    ztf = load_csv("dr4_1908310667480617344_ztf_dr23_clean.csv")
    zg = [float(r["mag"]) for r in ztf if r["filtercode"] == "zg"]
    zr = [float(r["mag"]) for r in ztf if r["filtercode"] == "zr"]
    zg_s = sorted(zg)
    g0 = zg_s[int(0.05 * len(zg_s))]
    max_dip_g = max(zg) - g0
    check("C10_hero_ztf_deep_extinction_dip",
          len(ztf) == 1554 and len(zg) == 501 and len(zr) == 1053 and max_dip_g >= 2.60,
          f"N_clean={len(ztf)} (zg={len(zg)}, zr={len(zr)}), max_dip_g={max_dip_g:.3f} mag")

    # 11. Hero ZTF chromatic reddening & optical-IR anti-correlation
    h = summ["hero_1908310667480617344"]
    check("C11_hero_reddening_and_anticorr",
          h["ztf_spearman_g_gr_rho"] > 0.75 and h["ztf_spearman_g_gr_p"] < 1e-60
          and h["anti_corr_w2_vs_zr_rho"] > 0.88 and h["anti_corr_w2_vs_zr_p"] < 5e-4,
          f"reddening rho={h['ztf_spearman_g_gr_rho']} (p={h['ztf_spearman_g_gr_p']:.2e}), anti-corr rho={h['anti_corr_w2_vs_zr_rho']} (p={h['anti_corr_w2_vs_zr_p']:.2e})")

    # 12. ASASSN-21qj live blind control recovery
    ep21 = load_csv("asassn21qj_control_neowise_planck_evolution.csv")
    pk21 = max(ep21, key=lambda r: float(r["dw2_bright"]))
    check("C12_asassn21qj_blind_control",
          len(ep21) == 21 and 0.80 <= float(pk21["dw2_bright"]) <= 0.90 and 950.0 <= float(pk21["t_dust_k"]) <= 1100.0,
          f"ASASSN-21qj peak={pk21['year']} dW2=+{pk21['dw2_bright']} T={pk21['t_dust_k']} K f_IR={pk21['f_ir']}")

    # 13. Hero exceeds ASASSN-21qj in both W2 flux and f_IR
    check("C13_hero_exceeds_asassn21qj",
          float(peak19["dw2_bright"]) > 1.5 * float(pk21["dw2_bright"]) and fir_pk > 3.0 * float(pk21["f_ir"]),
          f"dW2 ratio={float(peak19['dw2_bright'])/float(pk21['dw2_bright']):.2f}x, f_IR ratio={fir_pk/float(pk21['f_ir']):.2f}x")

    # 14. REBOUND 5.2.3 Keplerian shear and 2.18 AU recurrence match
    p_kep = math.sqrt((h["keplerian_a_for_3p24yr_au"] ** 3) / h["m_star_msun"])
    check("C14_rebound_and_kepler_recurrence",
          abs(p_kep - h["ztf_recurrence_yr"]) < 0.03 and h["rebound_2p18au_shear_3yr_deg"] > 120.0,
          f"a=2.18 AU -> P={p_kep:.3f} yr (obs 3.24 yr), REBOUND 3-yr shear={h['rebound_2p18au_shear_3yr_deg']} deg")

    # 15. Forensic showcase & 3 caught impostor categories present
    sc = load_csv("as023_forensic_showcase_and_impostors.csv")
    cats = {r["category"] for r in sc}
    req = {"DISCOVERY_HERO_DUST_ERUPTION", "DISCOVERY_HOT_DUST_DIPPER", "VETOED_LS10_GALAXY_BLEND", "VETOED_WISE_HALO", "VETOED_AP_RVS_BINARY"}
    check("C15_forensic_showcase_and_impostors", len(sc) == 8 and req.issubset(cats),
          f"8 showcase rows covering all {len(req)} discovery and impostor classes")

    # 16. Editorial hygiene check on README & JSON (no forbidden internal tokens or em-dashes)
    forbidden = ["AstroCore", "AstroGuard", "GPUceratops", "H:\\Projects", "/mnt/h/", "—"]
    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8")
    summ_txt = (DATA / "as023_summary.json").read_text(encoding="utf-8")
    hits = [tok for tok in forbidden if tok in readme_txt or tok in summ_txt]
    check("C16_public_hygiene", len(hits) == 0, f"forbidden token hits={hits}")

    n_pass = sum(1 for _, ok, _ in CHECKS if ok)
    print(f"\nSUMMARY: {n_pass}/{len(CHECKS)} CHECKS PASSED")
    return 0 if n_pass == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
