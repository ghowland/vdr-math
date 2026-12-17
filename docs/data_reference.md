# vdr-math Data Reference — Dataset 2026_00

All values stored as exact VDR rationals. No float at any stage.

## Quick Start

```python
from vdr.data import v, u, node, search

# Get a value
c = v("si_speed_of_light")              # VDR(299792458, 1)
alpha = v("coupling_alpha_em")          # VDR(1000000000, 137035999177)

# Get value with uncertainty
val, unc = u("coupling_alpha_inv_rb_recoil")  # (VDR, VDR)
val, unc = u("mass_electron")                 # (VDR, None)

# Get full metadata
n = node("mass_electron")
n.vdr       # VDR(51099895069, 100000000000)
n.source    # "CODATA 2022"
n.unit      # "MeV"
n.level     # 2
n.digits    # 11

# Search by substring
search("pion")     # [mass_pion_charged, mass_pion_neutral]
search("alpha")    # all nodes containing "alpha"

# Filter by topic, tag, or provenance level
from vdr.data import load
ds = load()
ds.topic("qed")         # all QED nodes
ds.tagged("measured")    # all measured values
ds.level(0)              # exact/definition only
ds.level(1)              # theoretical
ds.level(2)              # measured
ds.level(3)              # derived

# Direct module import
from vdr.data.v2026_00.q335 import pi, zeta3
from vdr.data.v2026_00.mass_lepton import electron
from vdr.data.v2026_00.coupling import alpha_em, alpha_s_mz
```

## Command-Line Browser

```bash
python data_search.py                    # show all values
python data_search.py alpha              # filter by text
python data_search.py --module q335      # one module
python data_search.py --level 0          # exact definitions only
python data_search.py --level 2          # measured values only
python data_search.py --tag QED          # filter by tag
```

## Provenance Levels

Every node carries a `level` field that records its epistemic status.

| Level | Meaning | Example |
|-------|---------|---------|
| 0 | Exact by definition or mathematical identity | Speed of light, Q335 pi, just intonation ratios |
| 1 | Theoretical (computed from theory, no measurement input) | Beta function coefficients, Schwinger term, Dynkin indices |
| 2 | Measured (from experiment or observation) | Particle masses, coupling constants, Hubble measurements |
| 3 | Derived (computed from measured inputs) | Alpha from a_e extraction, critical density, Lamb shift theory |

## Node Metadata Fields

| Field | Type | Description |
|-------|------|-------------|
| `vdr` | VDR or None | The value as an exact rational |
| `canonical` | str | Unique lookup name |
| `key` | str | Full key with version suffix |
| `version` | int | Version number (highest wins in registry) |
| `topic` | str | Domain grouping for `ds.topic()` |
| `term` | str | The specific quantity name |
| `level` | int or None | Provenance level (0-3) |
| `source` | str | Citation or origin |
| `unit` | str | Physical unit |
| `digits` | int or None | Significant digits of the value |
| `uncertainty_vdr` | VDR or None | Uncertainty as VDR |
| `tags` | list[str] | Searchable category tags |
| `notes` | str or None | Explanation or context |
| `supersedes` | str or None | Key of the value this replaces |
| `pitfalls` | list or None | Known wrong values to avoid |
| `legacy_refs` | dict or None | Cross-references to other numbering systems |
| `classification` | str or None | For non-numeric nodes (e.g. "chiral") |
| `ref` | str or None | Reference for deferred values |

---

## Module: si.py — SI 2019 Defining Constants

12 nodes. All level 0 (exact by definition).

| Canonical | Value | Unit |
|-----------|-------|------|
| `si_speed_of_light` | 299792458 / 1 | m/s |
| `si_planck_constant` | 132521403 / 2×10⁴¹ | J·s |
| `si_elementary_charge` | 801088317 / 5×10²⁷ | C |
| `si_boltzmann_constant` | 1380649 / 10²⁹ | J/K |
| `si_avogadro_number` | 602214076×10¹⁵ / 1 | mol⁻¹ |
| `si_cesium_hyperfine` | 9192631770 / 1 | Hz |
| `si_luminous_efficacy` | 683 / 1 | lm/W |
| `si_reduced_planck_constant` | exact h/(2π) fraction | J·s |
| `si_hbar_c_mev_fm` | 1973269804 / 10⁷ | MeV·fm |
| `si_seconds_per_day` | 86400 / 1 | s |
| `si_us_per_s` | 1000000 / 1 | dimensionless |
| `si_vacuum_permeability` | 125663706127 / 10¹⁷ | N/A² |

```python
from vdr.data import v
c = v("si_speed_of_light")          # VDR(299792458, 1)
h = v("si_planck_constant")         # exact
hbar = v("si_reduced_planck_constant")  # exact h/(2*pi) as VDR fraction
```

---

## Module: q335.py — Q335 Transcendental Basis

31 nodes. All level 0. Each constant is a rational approximation at 100+ digit precision in the Q335 frame (denominator = 2³³⁵).

| Canonical | Constant | Digits |
|-----------|----------|--------|
| `geom_pi` | π | 100 |
| `geom_e_euler` | e | 100 |
| `geom_ln2` | ln(2) | 100 |
| `geom_ln3` | ln(3) | 100 |
| `geom_ln5` | ln(5) | 100 |
| `geom_sqrt2` | √2 | 100 |
| `geom_sqrt3` | √3 | 100 |
| `geom_sqrt5` | √5 | 100 |
| `geom_sqrt7` | √7 | 100 |
| `geom_golden_ratio` | φ = (1+√5)/2 | 100 |
| `geom_pi_squared` | π² | 100 |
| `geom_two_pi` | 2π | 100 |
| `geom_r2` | R₂ = π/4 | 100 |
| `geom_r4` | R₄ = π²/32 | 100 |
| `geom_zeta2` | ζ(2) = π²/6 | 100 |
| `geom_zeta3` | ζ(3) (Apéry) | 100 |
| `geom_zeta5` | ζ(5) | 100 |
| `geom_zeta7` | ζ(7) | 100 |
| `geom_zeta9` | ζ(9) | 100 |
| `geom_li4_half` | Li₄(1/2) | 100 |
| `geom_li5_half` | Li₅(1/2) | 100 |
| `geom_li6_half` | Li₆(1/2) | 100 |
| `geom_li7_half` | Li₇(1/2) | 100 |
| `geom_catalan` | Catalan's constant | 100 |
| `geom_e_to_pi` | e^π | 100 |
| `geom_elliptic_k_quarter` | K(k²=1/4) | 100 |
| `geom_elliptic_k_half` | K(k²=1/2) | 100 |
| `geom_elliptic_k_threequarter` | K(k²=3/4) | 100 |
| `geom_elliptic_e_quarter` | E(k²=1/4) | 100 |
| `geom_elliptic_e_half` | E(k²=1/2) | 100 |
| `geom_elliptic_e_threequarter` | E(k²=3/4) | 100 |

All Q335 constants share the same denominator 2³³⁵, so addition between any two is a single integer add with no denominator arithmetic.

```python
from vdr.data.v2026_00.q335 import pi, zeta3, ln2, li4_half
pi_plus_e = pi.vdr + v("geom_e_euler")   # one integer add, D stays 2^335
```

---

## Module: metric.py — Metric Geometry

6 nodes. Level 0. Circumference measurements under different Lp norms.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `metric_l1_circumference_unit_circle` | 8 | ∫(|sin t|+|cos t|)dt over [0,2π] |
| `metric_l2_circumference_unit_circle` | 2π ≈ 6.283... | Standard circumference |
| `metric_beta_l2_over_l1` | π/4 ≈ 0.7854... | L2/L1 conversion factor |
| `metric_l1_quadrant_integral` | 2 | Per-quadrant L1 arc length |
| `metric_lp_circumference_p_inf` | 4√2 ≈ 5.657... | L∞ circumference |
| `metric_beta_p_inf` | π√2/4 ≈ 1.111... | L2/L∞ ratio |

---

## Module: mass_lepton.py — Lepton Masses

6 nodes. Level 2 (measured). All in MeV.

| Canonical | Value (num/den) | Mass |
|-----------|-----------------|------|
| `mass_electron` | 51099895069 / 100000000000 | 0.51100 MeV |
| `mass_muon` | 211316751 / 2000000 | 105.658 MeV |
| `mass_tau` | 88843 / 50 | 1776.86 MeV |
| `mass_proton` | 93827208943 / 100000000 | 938.272 MeV |
| `ratio_proton_electron_mass` | 183615267343 / 100000000 | 1836.15 |
| `mass_muon_rest_lifetime` | 21969811 / 10000000000000 | 2.197×10⁻⁶ s |

---

## Module: mass_quark.py — Quark Masses (MS-bar)

5 nodes. Level 2. PDG 2024. All in MeV.

| Canonical | Value | Mass |
|-----------|-------|------|
| `mass_up_quark` | 54 / 25 | 2.16 MeV (at 2 GeV) |
| `mass_down_quark` | 47 / 10 | 4.7 MeV (at 2 GeV) |
| `mass_strange_quark` | 187 / 2 | 93.5 MeV (at 2 GeV) |
| `mass_charm_quark` | 1273 / 1 | 1273 MeV (at m_c) |
| `mass_bottom_quark` | 4183 / 1 | 4183 MeV (at m_b) |

---

## Module: mass_boson.py — Electroweak Bosons

5 nodes. Level 2. All in MeV.

| Canonical | Value | Mass |
|-----------|-------|------|
| `mass_z_boson` | 455938 / 5 | 91187.6 MeV |
| `mass_z_boson_width` | 12476 / 5 | 2495.2 MeV |
| `mass_w_boson` | 401846 / 5 | 80369.2 MeV |
| `mass_top_quark` | 172570 / 1 | 172570 MeV |
| `mass_higgs_boson` | 125200 / 1 | 125200 MeV |

---

## Module: mass_hadron.py — Hadron Masses

14 nodes. Level 2. PDG 2024. All in MeV.

| Canonical | Mass (MeV) |
|-----------|------------|
| `hadron_mass_lambda` | 1115.683 |
| `hadron_mass_sigma_plus` | 1189.370 |
| `hadron_mass_sigma_zero` | 1192.642 |
| `hadron_mass_sigma_minus` | 1197.449 |
| `hadron_mass_xi_zero` | 1314.860 |
| `hadron_mass_omega_minus` | 1672.450 |
| `hadron_mass_rho` | 775.26 |
| `hadron_mass_kstar` | 891.66 |
| `hadron_mass_phi` | 1019.46 |
| `hadron_mass_eta` | 547.862 |
| `hadron_mass_d_plus` | 1869.66 |
| `hadron_mass_upsilon_1s` | 9460.30 |
| `hadron_mass_upsilon_2s` | 10023.26 |
| `hadron_mass_upsilon_3s` | 10355.20 |

---

## Module: mass_nuclear.py — Nuclear Masses and Binding

12 nodes. Level 2. CODATA 2022 / semi-empirical mass formula.

| Canonical | Value | Unit |
|-----------|-------|------|
| `mass_neutron` | 46978271097 / 50000000 | MeV |
| `mass_neutron_proton_diff` | 129333251 / 100000000 | MeV |
| `mass_pion_charged` | 13957039 / 100000 | MeV |
| `mass_pion_neutral` | 134977 / 1000 | MeV |
| `mass_kaon_charged` | 493677 / 1000 | MeV |
| `mass_deuteron` | 375122589 / 200000 | MeV |
| `mass_helium4` | 18636897059 / 5000000 | MeV |
| `energy_deuteron_binding` | 111228307 / 50000000 | MeV |
| `nuclear_binding_av` | 1556 / 100 | MeV (SEMF volume) |
| `nuclear_binding_as` | 1723 / 100 | MeV (SEMF surface) |
| `nuclear_binding_ac` | 697 / 1000 | MeV (SEMF Coulomb) |
| `nuclear_binding_aa` | 2329 / 100 | MeV (SEMF asymmetry) |

---

## Module: ratios.py — Mass Ratios

10 nodes. Level 2.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `ratio_muon_electron` | 20676828... / 10¹⁷ | m_μ/m_e ≈ 206.768 |
| `ratio_tau_electron` | 347723 / 100 | m_τ/m_e ≈ 3477.23 |
| `ratio_tau_muon` | 16817 / 1000 | m_τ/m_μ ≈ 16.817 |
| `ratio_neutron_proton` | 2503446... / 2500000... | m_n/m_p ≈ 1.00138 |
| `ratio_w_z_mass` | 881361 / 1000000 | M_W/M_Z ≈ 0.8814 |
| `ratio_higgs_z_mass` | 137299 / 100000 | m_H/M_Z ≈ 1.3730 |
| `ratio_top_z_mass` | 189247 / 100000 | m_t/M_Z ≈ 1.8925 |
| `ratio_charm_strange_lattice` | 11783 / 1000 | m_c/m_s (FLAG) |
| `ratio_bottom_charm_lattice` | 2289 / 500 | m_b/m_c (FLAG) |
| `ratio_up_down_lattice` | 97 / 200 | m_u/m_d (FLAG) |

---

## Module: koide.py — Koide Relation Parameters

4 nodes. Level 2.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `koide_charged_leptons_k` | 1333321023 / 2000000000 | K = 0.6667 ≈ 2/3 |
| `koide_charged_leptons_a2` | 624988459 / 312500000 | a² ≈ 2.000 (leptons) |
| `koide_down_quarks_a2` | 2387725461 / 1000000000 | a² ≈ 2.388 (d,s,b) |
| `koide_up_quarks_a2` | 6185522571 / 2000000000 | a² ≈ 3.093 (u,c,t) |

---

## Module: coupling.py — Fundamental Couplings

8 nodes. Level 2.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `coupling_alpha_em_inverse` | 137035999177 / 10⁹ | 1/α = 137.036 |
| `coupling_alpha_em` | 10⁹ / 137035999177 | α |
| `coupling_sin2_theta_w` | 11561 / 50000 | sin²θ_W = 0.23122 |
| `coupling_alpha_s_mz` | 59 / 500 | α_s(M_Z) = 0.1180 |
| `coupling_fermi_constant` | 2915947 / 250000000000 | G_F in GeV⁻² |
| `coupling_electron_anomalous_moment` | 115965218059 / 10¹⁴ | a_e |
| `coupling_muon_anomalous_moment` | 116592059 / 10¹¹ | a_μ |
| `coupling_z_width` | 24952 / 10 | Γ_Z = 2495.2 MeV |

---

## Module: alpha.py — Independent Alpha Measurements

4 nodes. Alpha⁻¹ from independent methods.

| Canonical | Value | Source | Uncertainty |
|-----------|-------|--------|-------------|
| `coupling_alpha_inv_cs_recoil` | 137.035999046 | Parker 2018, Cs | ±0.000000027 |
| `coupling_alpha_inv_rb_recoil` | 137.035999206 | Morel 2020, Rb | ±0.000000011 |
| `qed_alpha_inv_codata_2018` | 137.035999084 | CODATA 2018 | ±0.000000021 |
| `qed_alpha_inv_from_ae_phys9` | 137.035998583 | a_e extraction (4-loop) | — |

```python
val, unc = u("coupling_alpha_inv_rb_recoil")
# val = VDR(137035999206, 1000000000)
# unc = VDR(11, 1000000000000)
```

---

## Module: ckm.py — CKM Matrix and Unitarity

10 nodes. CKM mixing angles, matrix elements, and the first-row unitarity test.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `ckm_sin_theta_12` | 22501 / 100000 | sin θ₁₂ (Cabibbo) |
| `ckm_sin_theta_23` | 2091 / 50000 | sin θ₂₃ |
| `ckm_sin_theta_13` | 737 / 200000 | sin θ₁₃ |
| `ckm_cabibbo_angle_pdg` | 0.22501 ± 0.00068 | PDG 2024 |
| `ckm_vud_measured` | 0.97373 ± 0.00031 | From superallowed β decays |
| `ckm_vus_measured` | 0.2243 ± 0.0005 | From K and τ decays |
| `ckm_vub_measured` | 0.00382 ± 0.00020 | From B decays |
| `ckm_first_row_unitarity_measured` | 0.99848 ± 0.00061 | 2.5σ deficit from 1.0 |
| `ckm_vud_unc` | 0.00031 | |
| `ckm_first_row_unitarity_unc` | 0.00061 | |

---

## Module: qed_coefficients.py — QED g-2 Coefficients

19 nodes. The analytical structure of a_e through 5 loops.

**A₁ (1-loop, exact):**
| `qed_a1_schwinger` | 1/2 | Schwinger 1948 |

**A₂ (2-loop, analytical):**

A₂ = 197/144 + π²/12 + 3ζ(3)/4 − π²ln(2)/2 = −0.328478965579...

| Canonical | Value |
|-----------|-------|
| `qed_a2_rational_term` | 197/144 |
| `qed_a2_pi2_coeff` | 1/12 |
| `qed_a2_zeta3_coeff` | 3/4 |
| `qed_a2_pi2ln2_coeff` | −1/2 |

**A₃ (3-loop, analytical):**

A₃ = (83/72)π²ζ(3) − (215/24)ζ(5) + (100/3)[Li₄(1/2) + ln(2)⁴/24 − π²ln(2)²/24] − (239/2160)π⁴ + (139/18)ζ(3) − (298/9)π²ln(2) + (17101/810)π² + 28259/5184 = +1.181241456587...

| Canonical | Value |
|-----------|-------|
| `qed_a3_pi2z3_coeff` | 83/72 |
| `qed_a3_z5_coeff` | −215/24 |
| `qed_a3_li4_coeff` | 100/3 |
| `qed_a3_pi4_coeff` | −239/2160 |
| `qed_a3_z3_coeff` | 139/18 |
| `qed_a3_pi2ln2_coeff` | −298/9 |
| `qed_a3_pi2_coeff` | 17101/810 |
| `qed_a3_rational_term` | 28259/5184 |

All A₃ denominators have prime factors {2, 3, 5} only.

**A₄ (4-loop, numerical):**
| `qed_a4_laporta` | −1.912245764926... (30 digits) | Laporta 2017 |

**A₅ (5-loop, two competing values):**
| `qed_a5_volkov` | 5.891 | Volkov 2024 |
| `qed_a5_ahkn` | 6.678 | Aoyama et al. 2018 |

5-sigma tension between these two values. Both stored. Resolution pending.

**Hadronic VP:**
| `qed_hadronic_vp_delta` | 220393/50000 ± 0.010 | The confinement wall |

---

## Module: qed_laporta.py — Laporta Master Integrals

8 nodes. 4926-digit numerical values. Lazy-parsed to VDR on first access.

| Canonical | Digits | Description |
|-----------|--------|-------------|
| `qed_c81a` | 4926 | 4-loop mass-independent |
| `qed_c81b` | 4926 | 4-loop electron VP |
| `qed_c81c` | 4931 | 4-loop light-by-light |
| `qed_c83a` | 4926 | 5-loop mass-independent |
| `qed_c83b` | 4927 | 5-loop electron VP |
| `qed_c83c` | 4931 | 5-loop light-by-light |
| `qed_c8_total` | 1500 | C₈ = C81a + C81b + C81c |
| `qed_c10_total` | 1500 | C₁₀ = C83a + C83b + C83c |

Source: Laporta (private communication, 2026). Six master integrals from topologies 81 and 83 that have no known closed-form expression in terms of standard transcendental constants.

```python
c8 = v("qed_c8_total")  # first access triggers parse of 1500-digit string
# c8.v has ~1500 digits, c8.d = 10^1500
```

---

## Module: qed_electron.py — Electron g-2 Corrections

8 nodes. All contributions to a_e beyond the mass-independent coefficients.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `qed_ae_electron_measured` | 0.00115965218059 ± 1.3×10⁻¹³ | Harvard 2023, 0.11 ppb |
| `qed_ae_mass_dep_2loop` | 2.721×10⁻¹² | Muon/tau VP at 2-loop |
| `qed_ae_mass_dep_3loop` | 0.111×10⁻¹² | Muon/tau VP at 3-loop |
| `qed_ae_mass_dep_4loop` | 0.030×10⁻¹² | Estimated 4-loop |
| `qed_ae_hadronic_lo` | 1.860×10⁻¹² | Leading-order hadronic VP |
| `qed_ae_hadronic_nlo` | −0.220×10⁻¹² | NLO hadronic VP |
| `qed_ae_hadronic_lbl` | 0.340×10⁻¹² | Hadronic light-by-light |
| `qed_ae_electroweak` | 0.030×10⁻¹² | W/Z loop correction |

---

## Module: qed_muon.py — Muon g-2

9 nodes. All contributions to a_μ.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `qed_amu_measured` | 0.00116592059 ± 2.2×10⁻¹⁰ | Fermilab+BNL combined |
| `qed_amu_measured_unc` | 2.2×10⁻¹⁰ | |
| `qed_amu_qed_published` | 0.00116584718900 | QED through 5-loop |
| `qed_amu_hadronic_lo` | 6.931×10⁻⁸ ± 4.0×10⁻⁹ | Leading HVP |
| `qed_amu_hadronic_lo_unc` | 4.0×10⁻⁹ | |
| `qed_amu_hadronic_nlo` | −9.83×10⁻⁹ | NLO HVP |
| `qed_amu_hadronic_lbl` | 9.2×10⁻⁹ ± 1.8×10⁻⁹ | Light-by-light |
| `qed_amu_hadronic_lbl_unc` | 1.8×10⁻⁹ | |
| `qed_amu_ew` | 1.54×10⁻⁹ | Electroweak correction |

---

## Module: electroweak.py — EW Radiative Corrections and Z Widths

20 nodes. Radiative corrections, form factors, and LEP precision observables.

**Radiative corrections:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `ew_delta_alpha_had` | 0.02766 ± 0.00010 | Hadronic VP running |
| `ew_delta_alpha_lep` | 0.03150 | Leptonic VP running |
| `ew_alpha_mz_measured` | 127.952 ± 0.009 | α⁻¹(M_Z) |
| `ew_sin2_eff_measured` | 0.23153 ± 0.00016 | sin²θ_eff from LEP/SLD |
| `ew_kappa_z` | 1.0353 (v1, corrected) | Form factor κ_Z |
| `ew_delta_rho` | 0.00940 | One-loop ρ parameter |
| `ew_delta_vb` | −0.00652 | Vertex+box corrections |
| `ew_delta_qcd_z` | 0.0400 | QCD correction to Z hadronic |
| `ew_fsr_lepton` | 0.00173 | Final-state QED radiation |
| `ew_delta_r_remainder` | −0.00097 | Non-universal remainder |
| `ew_delta_r_total` | 0.03692 | Complete two-loop Δr |
| `ew_mw_pdg_2024` | 80369.2 ± 13.3 MeV | World average M_W |

Note: `ew_kappa_z` exists at version 0 (1.0370) and version 1 (1.0353). The registry serves v1 by default. The pitfall is recorded in the node metadata.

**Z partial widths (LEP EWWG 2005):**

| Canonical | Value (MeV) | Uncertainty |
|-----------|-------------|-------------|
| `ew_gamma_z_ee_measured` | 83.91 | ±0.12 |
| `ew_gamma_z_mumu_measured` | 83.99 | ±0.18 |
| `ew_gamma_z_tautau_measured` | 84.08 | ±0.22 |
| `ew_gamma_z_had_measured` | 1744.4 | ±2.0 |
| `ew_gamma_z_inv_measured` | 499.0 | ±1.5 |
| `ew_r_l_measured` | 20.767 | ±0.025 |
| `ew_sigma_had_measured` | 41.541 nb | ±0.037 |

---

## Module: group_theory.py — SU(N) Group Constants

11 nodes. Level 1.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `group_c2_adj_su3` | 3 | C₂(adj SU(3)) = N |
| `group_c2_adj_su2` | 2 | C₂(adj SU(2)) = N |
| `group_c2_fund_su3` | 4/3 | C₂(fund SU(3)) = (N²−1)/(2N) |
| `group_c2_fund_su2` | 3/4 | C₂(fund SU(2)) |
| `group_s2_fundamental` | 1/2 | S₂(fund) for any SU(N) |
| `group_k1_gut_normalization` | 3/5 | SU(5) U(1) normalization |
| `group_k1_gut_inverse` | 5/3 | 1/k₁ |
| `group_gauge_coeff_yang_mills` | −11/3 | One-loop gauge self-coupling |
| `group_sm_generation_count` | 3 | Number of SM generations |
| `group_per_gen_db` | 4/3 | Per-generation beta shift |
| `group_casimir_gap` | 2 | C₂(SU3)/C₂(SU2) |

---

## Module: representations.py — SM Fermion Representations

40 nodes. Level 1. The complete SM matter content with quantum numbers and Dynkin indices.

**Per field: SU(3) dim, SU(2) dim, hypercharge Y, type, Δb₁, Δb₂, Δb₃.**

| Field | (SU3, SU2, Y) | Type | Δb₁ | Δb₂ | Δb₃ |
|-------|---------------|------|-----|-----|-----|
| Q_L | (3, 2, 1/6) | chiral | 1/15 | 1 | 2/3 |
| u_R | (3, 1, 2/3) | chiral | 8/15 | 0 | 1/3 |
| d_R | (3, 1, −1/3) | chiral | 2/15 | 0 | 1/3 |
| L_L | (1, 2, −1/2) | chiral | 1/5 | 1/3 | 0 |
| e_R | (1, 1, −1) | chiral | 2/5 | 0 | 0 |
| Higgs | (1, 2, 1/2) | scalar | 1/10 | 1/6 | 0 |

**Generation democracy:** Δb₁ = Δb₂ = Δb₃ = 4/3 per generation (sum of Q_L + u_R + d_R + L_L + e_R for each gauge group).

---

## Module: beta_sm.py — SM Beta Function Coefficients

16 nodes. Level 1. One-loop totals, Higgs pieces, gap ratio, two-loop b_ij matrix.

**One-loop totals:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `beta_sm_u1_total` | 41/10 | b₁(SM) |
| `beta_sm_su2_total` | −19/6 | b₂(SM) |
| `beta_sm_su3_total` | −7 | b₃(SM) |
| `gap_sm_ratio` | 218/115 | (b₁−b₂)/(b₂−b₃) |

**Two-loop b_ij matrix (Machacek-Vaughn):**

|  | U(1) | SU(2) | SU(3) |
|--|------|-------|-------|
| U(1) | 199/50 | 27/10 | 44/5 |
| SU(2) | 9/10 | 35/6 | 12 |
| SU(3) | 11/10 | 9/2 | −26 |

---

## Module: beta_cd.py — Cabibbo Doublet Beta Shifts

22 nodes. Level 1. The CD representation spec, one-loop shifts, modified totals, and two-loop Δb_ij matrix.

**CD representation:** (3, 2, 1/6) vector-like.

**One-loop shifts:**
| `beta_cabibbo_doublet_u1_shift` | 1/15 |
| `beta_cabibbo_doublet_su2_shift` | 1 |
| `beta_cabibbo_doublet_su3_shift` | 1/3 (VL, not 2/3 chiral) |

**Modified totals (SM + CD):**
| `beta_modified_u1_total` | 25/6 |
| `beta_modified_su2_total` | −13/6 |
| `beta_modified_su3_total` | −20/3 |
| `gap_cabibbo_doublet_ratio` | **38/27** |

**Two-loop CD Δb_ij matrix (corrected su2_su2 = 15/4):**

|  | U(1) | SU(2) | SU(3) |
|--|------|-------|-------|
| U(1) | 7/15 | 1/15 | 16/135 |
| SU(2) | 1/30 | 15/4 | 8/3 |
| SU(3) | 1/45 | 1 | 40/9 |

**Confinement boundary:**
| `conf_b3_formula_gluon` | −11 | Yang-Mills gluon contribution |
| `conf_b3_per_flavor` | 2/3 | Per Weyl fermion in fund of SU(3) |

---

## Module: gap_ratios.py — Gauge Coupling Unification Ratios

8 nodes. The gap ratio test for unification.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `gap_pure_gauge_ratio` | 2 | C₂(SU2)/(C₂(SU3)−C₂(SU2)) |
| `gap_sm_numerator` | 109/15 | b₁(SM) − b₂(SM) |
| `gap_sm_denominator` | 23/6 | b₂(SM) − b₃(SM) |
| `gap_sm_cabibbo_doublet_ratio` | 38/27 | (b₁_mod−b₂_mod)/(b₂_mod−b₃_mod) |
| `gap_mssm_ratio` | 7/5 | MSSM gap ratio |
| `gap_measured_ratio` | 464991648695389816 / 342360590013162615 | From α_EM, sin²θ_W, α_s |
| `cosmo_dm_to_baryon_ratio_prefactor` | 22/13 | (22/13)π formula |
| `cosmo_omega_dm_r2_prefactor` | 44/169 | (44/169)R₂ formula |

---

## Module: gut.py — GUT Couplings, CD Bounds, Proton Decay

17 nodes. Coupling inversions, mass bounds, confinement boundary.

**Coupling inversions at M_Z (GUT normalized):**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `coupling_alpha_1_inverse_gut_normalized_mz` | 15802580317094109 / 250000000000000 | α₁⁻¹(M_Z) |
| `coupling_alpha_2_inverse_mz` | 1584273186485297 / 50000000000000 | α₂⁻¹(M_Z) ≈ 31.7 |
| `coupling_alpha_3_inverse_mz` | 500 / 59 | α₃⁻¹(M_Z) ≈ 8.47 |

Pitfall: α₂⁻¹ = sin²θ_W × α⁻¹ ≈ 31.7, NOT α⁻¹/sin²θ_W ≈ 593.

**CD mass bounds:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `cd_mass_lower_bound` | 1500000 MeV | 1.5 TeV, LHC pair production |
| `cd_mass_upper_bound` | 6000000 MeV | 6.0 TeV, CKM perturbativity |
| `cd_mass_reference` | 3000000 MeV | 3.0 TeV reference point |

**Proton decay:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `proton_tau_superk_bound` | 1.6×10³⁴ years | Super-K bound on p → e⁺π⁰ |
| `proton_tau_hyperk_sensitivity` | 10³⁵ years | Hyper-K projected sensitivity |

**Confinement boundary:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `conf_lattice_factor_proton` | 47/10 ± 5/10 | m_p/Λ_QCD from lattice |
| `conf_pion_decay_constant` | 9221/100 ± 14/100 MeV | f_π |
| `conf_alpha_s_cd_predicted` | 1184/10000 | CD crossing prediction |

---

## Module: cd_mixing.py — Cabibbo Doublet Mixing Angles

3 nodes. Level 2. BSM mixing angles extracted from CKM deficit and LEP anomalies.

| Canonical | Value | Uncertainty | Source |
|-----------|-------|-------------|--------|
| `cd_sin_theta14` | 0.045 | ±0.010 | Belfatto & Berezhiani 2020 |
| `cd_sin_theta24` | 0.010 | ±0.005 | Kaon physics constraints |
| `cd_sin_theta34` | 0.030 | ±0.015 | A_FB(b) anomaly at LEP |

---

## Module: whatif.py — Unification Candidates

15 nodes. Level 1. Five vector-like fermion representations tested for gauge coupling unification. Each with Δb₁, Δb₂, Δb₃.

| Candidate | (SU3, SU2, Y) | Δb₁ | Δb₂ | Δb₃ | Result |
|-----------|---------------|-----|-----|-----|--------|
| **Cabibbo Doublet** | **(3, 2, 1/6)** | **1/15** | **1** | **1/3** | **Winner: gap = 38/27** |
| Lepton doublet | (1, 2, −1/2) | 1/5 | 1/3 | 0 | Rejected |
| Singlet electron | (1, 1, −1) | 2/5 | 0 | 0 | Rejected |
| d-singlet | (3, 1, −1/3) | 2/15 | 0 | 1/6 | Rejected |
| u-singlet | (3, 1, 2/3) | 8/15 | 0 | 1/6 | Rejected |

```python
from vdr.data.v2026_00.whatif import whatif_cd_su3, whatif_cd_su2, whatif_cd_y
# (3, 2, 1/6) — same quantum numbers as SM Q_L, but vector-like
```

---

## Module: cosmology.py — Cosmological Parameters

20 nodes. Hubble measurements, density fractions, dark energy, baryon-photon ratio.

**Hubble constant:**

| Canonical | Value (km/s/Mpc) | Method |
|-----------|------------------|--------|
| `cosmo_h0_shoes` | 73.04 ± 1.04 | SH0ES Cepheids (local) |
| `cosmo_h0_h0licow` | 73.3 | Lensing time delays |
| `cosmo_h0_cchp` | 69.8 | TRGB calibration |
| `cosmo_h0_des_bao_bbn` | 67.4 | DES BAO+BBN |
| `cosmo_h0_planck` | 67.4 ± 0.5 | CMB (Lambda-CDM) |
| `cosmo_h0_cumulative_ratio` | 337/365 | Planck/SH0ES ratio |

**Density parameters (Planck 2018):**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `cosmo_omega_b_planck` | 0.0490 ± 0.0003 | Baryon density |
| `cosmo_omega_m_planck` | 0.3111 ± 0.0056 | Total matter |
| `cosmo_omega_dm_planck` | 0.2607 ± 0.0053 | Dark matter |
| `cosmo_omega_de_planck` | 0.6889 ± 0.0056 | Dark energy |
| `cosmo_dm_to_baryon_planck` | 5.3204 | Ω_DM/Ω_b |
| `cosmo_lambda_log10_planck` | −121.54 | log₁₀(Λ/M_Pl⁴) |

**Vacuum energy:**

| Canonical | Value | Unit |
|-----------|-------|------|
| `cosmo_rho_lambda_measured` | 5.88×10⁻³⁰ | g/cm³ |
| `cosmo_rho_lambda_gev4` | 2.85×10⁻⁴⁷ | GeV⁴ |
| `cosmo_rho_crit` | 8.53×10⁻³⁰ | g/cm³ |

---

## Module: bbn.py — Big Bang Nucleosynthesis

18 nodes. CMB temperature, primordial abundances, N_eff, fitting coefficients.

**CMB and neutrinos:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `cosmo_t_cmb` | 2.7255 ± 0.0006 K | COBE/FIRAS |
| `cosmo_n_gamma_cmb` | 410.7 cm⁻³ | Photon number density |
| `cosmo_neff_standard` | 3.044 | SM prediction |
| `cosmo_neff_planck` | 2.99 ± 0.17 | Planck measurement |

**Primordial abundances:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `cosmo_yp_measured` | 0.2449 ± 0.0040 | ⁴He mass fraction |
| `cosmo_dh_measured` | 2.527×10⁻⁵ ± 0.030×10⁻⁵ | D/H ratio |
| `cosmo_li7_measured` | 1.6×10⁻¹⁰ ± 0.3×10⁻¹⁰ | Li-7/H (lithium problem) |
| `cosmo_he3_measured` | 1.1×10⁻⁵ ± 0.2×10⁻⁵ | He-3/H |

**BBN fitting coefficients (Pitrou et al. 2018):**

f(η₁₀) = a + b×(η₁₀ − 6) around η₁₀ = 6

| Species | a | b |
|---------|---|---|
| Y_p | 0.2485 | 0.0016 |
| D/H (×10⁵) | 2.57 | −0.44 |
| Li-7/H (×10¹⁰) | 4.68 | 0.67 |
| He-3/H (×10⁵) | 1.04 | −0.14 |

---

## Module: gr.py — General Relativity Tests

28 nodes. Gravitational constants, classical GR tests, time dilation, gravitational waves.

**Gravitational parameters:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `gr_newton_g` | 6.67430×10⁻¹¹ ± 1.5×10⁻¹⁵ | G (22 ppm) |
| `gr_gm_earth` | 3.986004418×10¹⁴ | GM⊕ (0.002 ppb) |
| `gr_gm_sun` | 1.32712440018×10²⁰ | GM☉ |

**Classical tests:**

| Test | Canonical(s) | Result |
|------|-------------|--------|
| Pound-Rebka | `gr_pound_rebka_measured_shift` | 2.57×10⁻¹⁵ ± 0.26×10⁻¹⁵ |
| GPS clock | `gr_gps_net_shift_measured` | +38.64 μs/day |
| Gravity Probe A | `gr_gravity_probe_a_measured` | 4.36×10⁻¹⁰ ± 0.03×10⁻¹⁰ |
| Shapiro (Cassini) | `gr_shapiro_cassini_gamma` | 1.000021 ± 0.000023 |
| Solar redshift | `gr_solar_redshift_measured` | 636.3 m/s |
| Mercury perihelion | `gr_mercury_perihelion_measured` | 42.9799 arcsec/century |

**Time dilation:**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `gr_muon_lorentz_gamma` | 29.3 | g-2 ring γ factor |
| `gr_muon_lifetime_rest` | 2.1969811×10⁻⁶ s | Rest frame |
| `gr_muon_lifetime_dilated_measured` | 64.4×10⁻⁶ s | Lab frame |

**Gravitational waves (Hulse-Taylor):**

| Canonical | Value | Description |
|-----------|-------|-------------|
| `gr_hulse_taylor_pdot_measured` | −2.4025×10⁻¹² s/s | Measured |
| `gr_hulse_taylor_pdot_gr` | −2.4026×10⁻¹² s/s | GR prediction |

Ratio: 0.9996 ± 0.0009.

**Planck scales:**

| Canonical | Value |
|-----------|-------|
| `gr_planck_time` | 5.391247×10⁻⁴⁴ s |
| `gr_planck_length` | 1.616255×10⁻³⁵ m |

---

## Module: astro.py — Astrophysical Constants

11 nodes. Solar system masses, distances, GPS orbital parameters.

| Canonical | Value | Unit |
|-----------|-------|------|
| `astro_gravitational_constant` | 6.674×10⁻¹¹ | m³/(kg·s²) |
| `astro_mass_sun` | 1.989×10³⁰ | kg |
| `astro_mass_earth` | 5.972×10²⁴ | kg |
| `astro_mass_moon` | 7.342×10²² | kg |
| `astro_radius_earth` | 6371000 | m |
| `astro_radius_sun` | 695700000 | m |
| `astro_au` | 149600000000 | m |
| `astro_parsec` | 3.086×10¹⁶ | m |
| `astro_gps_orbit_radius` | 26556000 | m |
| `astro_gps_satellite_velocity` | 3874 | m/s |
| `astro_muon_rest_lifetime` | 2.1969811×10⁻⁶ | s |

---

## Module: atomic.py — Atomic Constants and Spectroscopy

8 nodes. Rydberg, Bohr radius, hydrogen spectroscopy, Lamb shift.

| Canonical | Value | Unit |
|-----------|-------|------|
| `atomic_rydberg_constant` | 10973731568157 / 10⁶ | m⁻¹ |
| `atomic_bohr_radius` | 33073575659 / 625×10¹⁸ | m |
| `spectro_proton_charge_radius` | 0.8414 ± 0.0019 fm | m |
| `spectro_hydrogen_1s2s` | 2466061413187018 | Hz |
| `spectro_hydrogen_1s2s_theory` | 2466061413187035 ± 10 | Hz |
| `spectro_hydrogen_1s2s_measured_unc` | 10 | Hz |
| `spectro_lamb_shift_1s_total` | 8172837.0 ± 1.2 | kHz |
| `spectro_lamb_shift_2s_total` | 1045328.0 ± 0.2 | kHz |

---

## Module: observational.py — Dwarf Spheroidal Galaxy Catalog

~48 nodes. Level 2. Walker+2009 / McConnachie 2012.

11 galaxies, each with mass_visible (M☉), velocity_dispersion (km/s), half_light_radius (pc), mass_dynamical (M☉), and core_radius (pc) where available.

| Galaxy | M_vis (M☉) | σ (km/s) | r_h (pc) | M_dyn (M☉) | r_c (pc) |
|--------|-----------|---------|---------|-----------|---------|
| Fornax | 2×10⁷ | 11.7 | 710 | 1.6×10⁸ | 400 |
| Sculptor | 2.3×10⁶ | 9.2 | 283 | 7×10⁷ | 200 |
| Draco | 2.9×10⁵ | 9.1 | 221 | 5.4×10⁷ | 150 |
| Ursa Minor | 2.9×10⁵ | 9.5 | 181 | 4.8×10⁷ | 150 |
| Carina | 3.8×10⁵ | 6.6 | 250 | 3.2×10⁷ | 200 |
| Sextans | 4.4×10⁵ | 7.9 | 695 | 1.3×10⁸ | 400 |
| Leo I | 5.5×10⁶ | 9.2 | 251 | 6.3×10⁷ | 200 |
| Leo II | 7.4×10⁵ | 6.6 | 176 | 2.3×10⁷ | 150 |
| Segue 1 | 340 | 3.9 | 29 | 1.3×10⁶ | — |
| Reticulum II | 2600 | 3.3 | 32 | 10⁶ | — |
| Tucana II | 3000 | 8.6 | 165 | 3.6×10⁷ | — |

Access pattern: `obs_fornax_mass_visible`, `obs_fornax_velocity_dispersion`, etc.

---

## Module: engineering.py — Engineering Constants

~55 nodes. Wire gauges, optics, audio, semiconductor, RF, geodesy.

**AWG wire diameters (m):**
4/0, 0, 4, 8, 10, 12, 14, 18, 22, 24, 30, 36.
Access: `eng_awg_4_0_diameter`, `eng_awg_12_diameter`, etc.

**Optical disc specs:**
CD (780 nm, NA 0.45), DVD (650 nm, NA 0.6), Blu-ray (405 nm, NA 0.85).
Each with wavelength, NA, track pitch, diameter.

**Fiber optics (SMF-28):**
MFD at 1310/1550 nm, NA, cutoff wavelength, loss at 1550 nm.

**Speaker effective diameters:**
1", 5", 6", 8", 10", 12".

**Audio sample rates:**
44100 (CD), 48000 (studio), 96000 (high-res), 192000 (ultra).

**Just intonation intervals (exact fractions):**

| Interval | Ratio |
|----------|-------|
| Octave | 2/1 |
| Perfect fifth | 3/2 |
| Perfect fourth | 4/3 |
| Major third | 5/4 |
| Minor third | 6/5 |
| Major sixth | 5/3 |
| Minor seventh | 9/5 |

**Semiconductor:**
300mm wafer, EUV (13.5 nm), ArF (193 nm), silicon lattice (5.431×10⁻¹⁰ m).

**RF frequencies:**
GPS L1 (1575.42 MHz), L2 (1227.6 MHz), base (10.23 MHz).
5G subcarrier spacings: 15, 30, 60, 120 kHz.

**Geodesy (WGS84):**
Semi-major axis (6378137 m), inverse flattening (298.257223563).

**Other:**
Copper resistivity, vacuum permittivity, speed of sound (343 m/s), Stefan-Boltzmann constant, Euler-Mascheroni constant.

**Deferred:**
Bessel J₀ first zero (2.40483...), Bessel J₁ first zero (3.83171...).

---

## Module: integer_pool.py — Named Structural Integers

11 nodes. Level 1. Integers that appear in beta function algebra.

| Canonical | Value | Origin |
|-----------|-------|--------|
| `integer_yang_mills_eleven` | 11 | −(11/3)C₂(adj) |
| `integer_b2_modified_numerator_abs` | 13 | |b₂_mod| numerator |
| `integer_b2_sm_numerator_abs` | 19 | |b₂_SM| numerator |
| `integer_b3_modified_times_three_abs` | 20 | |3×b₃_mod| |
| `integer_two_times_yang_mills` | 22 | 2×11 |
| `integer_cabibbo_doublet_gap_numerator` | 38 | numerator of 38/27 |
| `integer_cabibbo_doublet_gap_denominator` | 27 | denominator of 38/27 |
| `integer_four_times_yang_mills` | 44 | 4×11 |
| `integer_sm_gap_denominator` | 115 | denominator of 218/115 |
| `integer_b2_modified_numerator_square` | 169 | 13² |
| `integer_sm_gap_numerator` | 218 | numerator of 218/115 |

---

## Module: math_constants.py — Reference Digits and PSLQ Config

7 nodes. 20-digit reference values for polylogarithms and PSLQ configuration.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `math_li4_half_ref` | 0.51747906167389938633 | Li₄(1/2) 20 digits |
| `math_li5_half_ref` | 0.50840057924226870746 | Li₅(1/2) 20 digits |
| `math_li6_half_ref` | 0.50409539780398855069 | Li₆(1/2) 20 digits |
| `math_li7_half_ref` | 0.50201456332470849850 | Li₇(1/2) 20 digits |
| `math_sqrt2_ref` | 1.4142135623730950488 | √2 20 digits |
| `pslq_working_digits` | 1000 | PSLQ working precision |
| `pslq_max_coefficient` | 100000 | PSLQ max integer coeff |

---

## Module: test.py — Experimental Test Configuration

6 nodes. Clock comparison targets, equivalence principle bounds.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `test_clock_altitude_difference` | 1000 m | Reference altitude Δh |
| `test_clock_sensitivity_target` | 10⁻¹⁸ | Projected Sr/Th clock sensitivity |
| `test_microscope_eta_bound` | 1.5×10⁻¹⁵ | MICROSCOPE WEP bound η(Ti,Pt) |
| `test_ti_nuclear_binding_fraction` | 94/10000 | Titanium binding/mass |
| `test_pt_nuclear_binding_fraction` | 85/10000 | Platinum binding/mass |
| `test_phys42_count` | 18 | Clock comparisons in PHYS-42 |

---

## Module: config.py — Numerical Configuration

2 nodes. Integration parameters.

| Canonical | Value | Description |
|-----------|-------|-------------|
| `config_euler_step_count` | 10000 | Euler integration steps |
| `config_euler_dps` | 100 | mpmath decimal places |

---

## Version History

**2026_00** — Initial dataset. ~630 nodes across 37 modules. Sources: CODATA 2022, PDG 2024, Planck 2018, LEP EWWG 2005, FLAG lattice, Laporta 2017/2026.
