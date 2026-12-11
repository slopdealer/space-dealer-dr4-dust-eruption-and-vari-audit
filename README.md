# Gaia DR4 dipper census: a G-band-only artefact from close pairs, 433 orphan sources, and infrared brightening of a T Tauri dipper (AS-023)

Zenodo DOI (latest version): [10.5281/zenodo.24930446](https://doi.org/10.5281/zenodo.24930446)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Published:** 2026-12-07  
**Paper:** https://slopdealer.com/research/papers/as-023/

> **Literature update (9 December 2026).** Prior designations are credited for 3 catalogued objects. See the [notice at the end of this file](#literature-update-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Standard checks notice (9 December 2026).** A note is added for 1 object. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object is now under review because catalogues classify it differently; 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `data/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Key Findings

1. **The Gaia DR4 `vari_summary` G-Only Close-Pair Artifact Trap (`28.4%`):** Across all `10,159` bright (`G <= 15`) FGK stars with `trimmed_range_mag_g_fov >= 0.20` and secular or skewed variability flags in `gaiadr4.vari_summary`, `2,884` (`28.4%`) are `G`-only artifacts (`max(Delta BP/Delta G, Delta RP/Delta G) < 0.35`). Among the `2,472` present in `gaiadr4.gaia_source`, `2,463/2,472` (`99.64%`) carry `ipd_frac_multi_peak > 0`, `RUWE >= 1.4`, `RUWE = NaN` (2-parameter astrometry), or `ipd_gof_harmonic_amplitude >= 0.1` (`OR = 40.85` for `ipd >= 10`, `p < 1e-300`), jumping from `13.4%` at `G = 11.0-12.5` to `34.9%` across the `G = 13.0` window-class transition.
2. **433 Orphan `gaiadr4.vari_summary` Sources Absent from `gaiadr4.gaia_source`:** Exactly `433/10,159` (`4.26%`) bright FGK `source_id` entries present in `gaiadr4.vari_summary` return zero rows in `gaiadr4.gaia_source`, and `412/433` (`95.15%`) are `G`-only close-pair artifacts traced to DR3 `duplicated_source = True` entries purged from DR4 astrometry.
3. **A 3.28x Mid-IR Brightening and Deep ZTF Dips on Known T Tauri Dipper `DR4 1908310667480617344` (`ATO J339.4236+39.5190`, VSX type TTS/ROT+DIP):** An isolated `~10-16 Myr` Lacerta OB1 solar-mass star (`d = 509.8 pc`, `RV = -13.82 km/s`, `M_* = 0.985 M_sun`, `R_* = 1.63 R_sun`, `AllWISE ccf = 0000`, `qph = AAAA`) hosting a cold `119.8 K`, `6.82 AU` outer debris belt (`W4 = 6.073`, `f_IR_outer = 3.61%`) remained photospherically flat for `4.5 yr` (`2014.0-2018.5`, `10` NEOWISE visits, `W1-W2 = -0.021`), then erupted in `2018.9-2022.9` by `+1.289 mag` in `W2` (`3.28x` flux; `+1.340 mag` vs `2018.5`) and `+0.868 mag` in `W1` (`T_dust = 1,283 K`, `f_IR = 10.77%`, `R_eff` expanding `2.1x` from `0.0218` to `0.0460 AU`), representing `3.17x` higher fractional IR luminosity than live control `ASASSN-21qj` (`f_IR = 3.40%`). Across `1,554` clean ZTF DR23 epochs (`2018-2025.8`), optical dimming anti-correlates strongly with `W2` brightening (`Spearman rho = +0.888, p = 1.14e-4`), peaking `2.5 yr` after IR ignition at `Delta g = 2.650 mag` (`2021.38`), recurring `+3.24 yr` later (`2024.62`, `1.65 mag`), and following a processed silicate-grain reddening law (`Delta g / Delta r = 1.202`, `R_g = 5.45`, `rho = 0.765, p = 2.07e-67`). Multi-beta `REBOUND 5.2.3` simulations at `a = 2.18 AU` (`P = 3.24 yr`) shear a debris cloud from `17.8 deg` (`1 yr`) to `138.9 deg` (`3 yr`), but the ZTF dimming is quasi-continuous from late 2020 to 2025 (dips also in 2022 and 2023), so the 3.24 yr recurrence and a third episode near `2027.86` are not established.
4. **High-Latitude Upper Limit, Secondary Dusty Discoveries, and Caught Impostors:** Among `191` clean `ccf = 0000` unsaturated high-`|b| >= 20 deg` mature FGK dippers, `0/191` exhibit an `ASASSN-21qj`-scale eruption (`< 1.57%` at 95% Poisson CL). Additional findings include kinematically mature (`67 km/s`, `z = +225 pc`) hot-disk dipper `DR4 5641622410126712704` (`W1-W4 = +4.94`, `2.27-mag` reddened dips, `0.49-mag` 10-yr NEOWISE modulation) and a measured `2014.9` deep dip in `ASASSN-V J205126.55+104809.1` (`DR4 1751560166654211968`, `2.29-mag` DR4 + `0.35-mag` W1 dip). The mature-dwarf, single-occultation interpretation is under review: AAVSO VSX and ASAS-SN classify the star as a young stellar object variable, Gaia DR3 also gives a young-star class, and SIMBAD lists an emission-line star. Visual sky-cutout and multi-archive vetoes expose three critical impostor traps: a `3.5"` background galaxy hidden inside `ccf = 0000` `W3/W4` on `DR4 1365254521535562880`, WISE bright-star halo drift (`ccf = hh00`) on `DR4 895511818067690624`, and a South Galactic Pole sharp-skew binary caught by the `AS-022` `ap_rvs` EMP trap (`DR4 5005700893619619200`).

## Reproduce Verification (Zero External Dependencies)

```bash
python verify_dr4_dust_eruption_bundle.py
```

## Literature update (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 3 objects with a specific SIMBAD type or at least five references: **3** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `1908310667480617344` | Lacerta OB1 Dust Eruptor | ZTF J223741.67+393108.4 | RS CVn variable | 8 | Under Review (Known Object). Catalogued as a T Tauri star with dips in AAVSO VSX (TTS/ROT+DIP). |
| `1751560166654211968` | ASASSN-V J205126.55+104809.1 | ATO J312.8606+10.8024 | emission-line star | 2 | Status unchanged. |
| `5641622410126712704` | ASASSN-V J085052.79-302319.0 | ATO J132.7199-30.3886 | variable star | 1 | Status unchanged. |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 1 object of this study is affected: for **1** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `1908310667480617344` | Lacerta OB1 Dust Eruptor | Unchanged: Under Review (Known Object) | Catalogued as a T Tauri star with dips in AAVSO VSX, as a young cluster member (Kounkel and Covey 2019) and as a ZTF periodic variable (Chen et al. 2020); the 2018 to 2025 infrared brightening and dips are our measurements. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object is now under review because catalogues classify it differently; 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `data/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `1751560166654211968` | ASASSN-V J205126.55+104809.1 | **Under Review (Known Object)** (was Gold Discovery) | AAVSO VSX and ASAS-SN classify this star as a young stellar object variable, the Gaia DR3 classifier also gives a young-star class, and SIMBAD lists it as an emission-line star. A deep dimming is ordinary in a young star (UX Orionis type), so the reading as a mature dwarf with one dust occultation is in doubt. |
| `5641622410126712704` | ASASSN-V J085052.79-302319.0 | Gold Discovery | ASAS-SN classifies this star as a young stellar object variable (Jayasinghe et al. 2021), so it is not unstudied; the dipper reading agrees with that class. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the WISE and NEOWISE missions, with data from the NASA/IPAC Infrared Science Archive; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the All-Sky Automated Survey for Supernovae. Earlier designations and papers for individual objects are credited in the tables and notes above.
