"""Electroweak radiative corrections, Z partial widths, and precision observables."""

from vdr.data._node import _Node
from vdr.data._parse import parse_decimal
from vdr.core import VDR

# Radiative corrections

delta_alpha_had = _Node(
    vdr=parse_decimal("0.02766"),
    key="ew_delta_alpha_had_v0", canonical="ew_delta_alpha_had",
    version=0, topic="ew", term="delta_alpha_had", level=2,
    source="Davier et al. 2019. Hadronic VP contribution to running of alpha.",
    unit="dimensionless", digits=4,
    uncertainty_vdr=parse_decimal("0.00010"),
    tags=["electroweak", "hadronic", "VP", "measured"],
)

delta_alpha_lep = _Node(
    vdr=parse_decimal("0.03150"),
    key="ew_delta_alpha_lep_v0", canonical="ew_delta_alpha_lep",
    version=0, topic="ew", term="delta_alpha_lep", level=1,
    source="Leptonic VP contribution. Computed from QED at 3-loop.",
    unit="dimensionless", digits=4,
    tags=["electroweak", "leptonic", "VP", "computed"],
)

alpha_mz_measured = _Node(
    vdr=parse_decimal("127.952"),
    key="ew_alpha_mz_measured_v0", canonical="ew_alpha_mz_measured",
    version=0, topic="ew", term="alpha_mz_measured", level=2,
    source="PDG 2024. alpha^-1(M_Z) from LEP + hadronic VP.",
    unit="dimensionless", digits=6,
    uncertainty_vdr=parse_decimal("0.009"),
    tags=["electroweak", "alpha", "running", "measured"],
)

sin2_eff_measured = _Node(
    vdr=parse_decimal("0.23153"),
    key="ew_sin2_eff_measured_v0", canonical="ew_sin2_eff_measured",
    version=0, topic="ew", term="sin2_eff_measured", level=2,
    source="LEP/SLD combined. sin2_theta_eff^lept from A_FB, A_LR.",
    unit="dimensionless", digits=5,
    uncertainty_vdr=parse_decimal("0.00016"),
    tags=["electroweak", "sin2_eff", "LEP", "measured"],
)

kappa_z_v0 = _Node(
    vdr=parse_decimal("1.0370"),
    key="ew_kappa_z_v0", canonical="ew_kappa_z",
    version=0, topic="ew", term="kappa_z", level=1,
    source="EW radiative correction factor. sin2_eff = kappa_Z * sin2_tW.",
    unit="dimensionless", digits=4,
    tags=["electroweak", "radiative", "correction"],
)

kappa_z_v1 = _Node(
    vdr=parse_decimal("1.0353"),
    key="ew_kappa_z_v1", canonical="ew_kappa_z",
    version=1, topic="ew", term="kappa_z", level=1,
    source="Awramik, Czakon, Freitas, Weiglein 2004. PRD 69, 053006.",
    unit="dimensionless", digits=4,
    tags=["electroweak", "radiative", "correction"],
    supersedes="ew_kappa_z_v0",
    notes="Corrected from v0=1.0370. At m_t=172.57, m_H=125.2: kappa_Z=1.0353.",
    pitfalls=[{"wrong": "1.0370", "right": "1.0353", "session": "PHYS-36/EW-bridge"}],
)

delta_rho = _Node(
    vdr=parse_decimal("0.00940"),
    key="ew_delta_rho_v0", canonical="ew_delta_rho",
    version=0, topic="ew", term="delta_rho", level=3,
    source="One-loop rho parameter. Delta_rho = 3*G_F*m_t^2/(8*pi^2*sqrt(2)).",
    unit="dimensionless", digits=3,
    tags=["electroweak", "rho", "top_quark", "radiative"],
    notes="Dominant EW correction from top quark loops. ~0.94% for m_t=172.57 GeV.",
)

delta_vb = _Node(
    vdr=parse_decimal("-0.00652"),
    key="ew_delta_vb_v0", canonical="ew_delta_vb",
    version=0, topic="ew", term="delta_vb", level=1,
    source="Non-universal vertex+box corrections. Degrassi et al. 2014.",
    unit="dimensionless", digits=3,
    tags=["electroweak", "vertex", "box", "correction"],
    notes="Gamma = Gamma_0 * rho * (1 + delta_vb). Negative — reduces width.",
)

delta_qcd_z = _Node(
    vdr=parse_decimal("0.0400"),
    key="ew_delta_qcd_z_v0", canonical="ew_delta_qcd_z",
    version=0, topic="ew", term="delta_qcd_z", level=1,
    source="Mixed QCD-EW corrections to Z hadronic width.",
    unit="dimensionless", digits=3,
    tags=["electroweak", "QCD", "correction"],
    notes="Includes alpha_s/pi + 1.41*(alpha_s/pi)^2 - 12.8*(alpha_s/pi)^3.",
)

fsr_lepton = _Node(
    vdr=parse_decimal("0.00173"),
    key="ew_fsr_lepton_v0", canonical="ew_fsr_lepton",
    version=0, topic="ew", term="fsr_lepton", level=1,
    source="Final-state QED radiation correction. 3*alpha/(4*pi).",
    unit="dimensionless", digits=3,
    tags=["electroweak", "QED", "FSR", "correction"],
)

delta_r_remainder = _Node(
    vdr=parse_decimal("-0.00097"),
    key="ew_delta_r_remainder_v0", canonical="ew_delta_r_remainder",
    version=0, topic="ew", term="delta_r_remainder", level=1,
    source="Awramik, Czakon, Freitas, Weiglein 2004. PRD 69, 053006.",
    unit="dimensionless", digits=2,
    tags=["electroweak", "radiative", "correction", "remainder"],
)

delta_r_total = _Node(
    vdr=parse_decimal("0.03692"),
    key="ew_delta_r_total_v0", canonical="ew_delta_r_total",
    version=0, topic="ew", term="delta_r_total", level=1,
    source="Stal, Weiglein, Zeune 2015. Sum of all Dr contributions.",
    unit="dimensionless", digits=4,
    tags=["electroweak", "radiative", "Delta_r", "published", "two-loop"],
    notes="Published total Dr including complete two-loop EW + QCD.",
)

mw_pdg_2024 = _Node(
    vdr=parse_decimal("80369.2"),
    key="ew_mw_pdg_2024_v0", canonical="ew_mw_pdg_2024",
    version=0, topic="ew", term="mw_pdg_2024", level=2,
    source="PDG 2024 world average. M_W = 80369.2 +/- 13.3 MeV.",
    unit="MeV", digits=6,
    uncertainty_vdr=parse_decimal("13.3"),
    tags=["electroweak", "W_boson", "mass", "measured"],
    notes="World average excluding CDF-II outlier.",
)

# Z partial widths

gamma_z_ee_measured = _Node(
    vdr=parse_decimal("83.91"),
    key="ew_gamma_z_ee_measured_v0", canonical="ew_gamma_z_ee_measured",
    version=0, topic="ew", term="gamma_z_ee_measured", level=2,
    source="LEP EWWG 2005. Phys.Rept. 427, 257.",
    unit="MeV", digits=4,
    uncertainty_vdr=parse_decimal("0.12"),
    tags=["electroweak", "LEP", "Z_width", "partial", "measured"],
)

gamma_z_mumu_measured = _Node(
    vdr=parse_decimal("83.99"),
    key="ew_gamma_z_mumu_measured_v0", canonical="ew_gamma_z_mumu_measured",
    version=0, topic="ew", term="gamma_z_mumu_measured", level=2,
    source="LEP EWWG 2005.",
    unit="MeV", digits=4,
    uncertainty_vdr=parse_decimal("0.18"),
    tags=["electroweak", "LEP", "Z_width", "partial", "measured"],
)

gamma_z_tautau_measured = _Node(
    vdr=parse_decimal("84.08"),
    key="ew_gamma_z_tautau_measured_v0", canonical="ew_gamma_z_tautau_measured",
    version=0, topic="ew", term="gamma_z_tautau_measured", level=2,
    source="LEP EWWG 2005.",
    unit="MeV", digits=4,
    uncertainty_vdr=parse_decimal("0.22"),
    tags=["electroweak", "LEP", "Z_width", "partial", "measured"],
)

gamma_z_had_measured = _Node(
    vdr=parse_decimal("1744.4"),
    key="ew_gamma_z_had_measured_v0", canonical="ew_gamma_z_had_measured",
    version=0, topic="ew", term="gamma_z_had_measured", level=2,
    source="LEP EWWG 2005.",
    unit="MeV", digits=5,
    uncertainty_vdr=parse_decimal("2.0"),
    tags=["electroweak", "LEP", "Z_width", "hadronic", "measured"],
)

gamma_z_inv_measured = _Node(
    vdr=parse_decimal("499.0"),
    key="ew_gamma_z_inv_measured_v0", canonical="ew_gamma_z_inv_measured",
    version=0, topic="ew", term="gamma_z_inv_measured", level=2,
    source="LEP EWWG 2005. Z invisible width (3 neutrino species).",
    unit="MeV", digits=4,
    uncertainty_vdr=parse_decimal("1.5"),
    tags=["electroweak", "LEP", "Z_width", "invisible", "neutrino", "measured"],
)

r_l_measured = _Node(
    vdr=parse_decimal("20.767"),
    key="ew_r_l_measured_v0", canonical="ew_r_l_measured",
    version=0, topic="ew", term="r_l_measured", level=2,
    source="LEP EWWG 2005. R_l = Gamma_had/Gamma_lep.",
    unit="dimensionless", digits=5,
    uncertainty_vdr=parse_decimal("0.025"),
    tags=["electroweak", "LEP", "ratio", "measured"],
)

sigma_had_measured = _Node(
    vdr=parse_decimal("41.541"),
    key="ew_sigma_had_measured_v0", canonical="ew_sigma_had_measured",
    version=0, topic="ew", term="sigma_had_measured", level=2,
    source="LEP EWWG 2005. Hadronic peak cross section.",
    unit="nb", digits=5,
    uncertainty_vdr=parse_decimal("0.037"),
    tags=["electroweak", "LEP", "cross_section", "measured"],
)

ALL = [
    delta_alpha_had, delta_alpha_lep, alpha_mz_measured, sin2_eff_measured,
    kappa_z_v0, kappa_z_v1, delta_rho, delta_vb, delta_qcd_z, fsr_lepton,
    delta_r_remainder, delta_r_total, mw_pdg_2024,
    gamma_z_ee_measured, gamma_z_mumu_measured, gamma_z_tautau_measured,
    gamma_z_had_measured, gamma_z_inv_measured,
    r_l_measured, sigma_had_measured,
]

