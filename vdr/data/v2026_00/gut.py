"""GUT-scale couplings, CD mass bounds, proton decay, and confinement boundary."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

# Coupling inversions at M_Z
alpha_1_inv_mz = _Node(vdr=VDR(15802580317094109, 250000000000000), key="coupling_alpha_1_inverse_gut_normalized_mz_v0", canonical="coupling_alpha_1_inverse_gut_normalized_mz", version=0, topic="coupling", term="alpha_1_inverse_gut_normalized_mz", level=2, source="Derived: (3/5)*alpha_inv*cos2_tW", unit="dimensionless", tags=["Level2", "U1", "coupling", "GUT"], legacy_refs={"phys24": "inv_a1"})
alpha_2_inv_mz = _Node(vdr=VDR(1584273186485297, 50000000000000), key="coupling_alpha_2_inverse_mz_v0", canonical="coupling_alpha_2_inverse_mz", version=0, topic="coupling", term="alpha_2_inverse_mz", level=2, source="Derived: sin2_tW * alpha_inv", unit="dimensionless", tags=["Level2", "SU2", "coupling", "GUT"], legacy_refs={"phys24": "inv_a2"}, pitfalls=[{"wrong": "1/a2 = alpha_inv / sin2_tW = 593", "right": "1/a2 = sin2_tW * alpha_inv = 31.7", "session": "PHYS-30"}])
alpha_3_inv_mz = _Node(vdr=VDR(500, 59), key="coupling_alpha_3_inverse_mz_v0", canonical="coupling_alpha_3_inverse_mz", version=0, topic="coupling", term="alpha_3_inverse_mz", level=2, source="Derived: 1/alpha_s", unit="dimensionless", tags=["Level2", "SU3", "coupling", "GUT"], legacy_refs={"phys24": "inv_a3"})

# CD mass bounds
cd_mass_lower = _Node(vdr=VDR(1500000, 1), key="cd_mass_lower_bound_v0", canonical="cd_mass_lower_bound", version=0, topic="cd", term="mass_lower_bound", level=None, source="LHC pair production", unit="MeV", notes="1.5 TeV lower bound", tags=["CD", "staged"], legacy_refs={"data4": "L1", "phys24": "M_VL_lo"})
cd_mass_upper = _Node(vdr=VDR(6000000, 1), key="cd_mass_upper_bound_v0", canonical="cd_mass_upper_bound", version=0, topic="cd", term="mass_upper_bound", level=None, source="CKM perturbativity", unit="MeV", notes="6.0 TeV upper bound", tags=["CD", "staged"], legacy_refs={"data4": "L1", "phys24": "M_VL_hi"})
cd_mass_reference = _Node(vdr=VDR(3000000, 1), key="cd_mass_reference_v0", canonical="cd_mass_reference", version=0, topic="cd", term="mass_reference", level=2, source="Middle of allowed window [1.5, 6] TeV.", unit="MeV", tags=["CD", "mass", "reference"])
cd_mixing_angle = _Node(vdr=VDR(9, 200), key="cd_mixing_angle_estimate_v0", canonical="cd_mixing_angle_estimate", version=0, topic="cd", term="mixing_angle_estimate", level=None, source="CKM first-row deficit", unit="dimensionless", tags=["CD", "staged", "CKM"], legacy_refs={"data4": "L2", "phys24": "theta14_est"})
cd_hypercharge_gut = _Node(vdr=VDR(1, 6), key="cd_hypercharge_v0", canonical="cd_hypercharge", version=0, topic="cd", term="hypercharge", level=1, source="(3,2,1/6) representation", unit="dimensionless", tags=["Level1", "CD", "exact"], legacy_refs={"phys24": "CD_Y"})

# GUT estimates
alpha_gut_estimate = _Node(vdr=parse_decimal("0.0260"), key="gut_alpha_gut_estimate_v0", canonical="gut_alpha_gut_estimate", version=0, topic="gut", term="alpha_gut_estimate", level=3, source="CD one-loop unification.", unit="dimensionless", digits=3, tags=["GUT", "unification", "coupling", "derived"])
proton_matrix_element = _Node(vdr=parse_decimal("0.012"), key="gut_proton_matrix_element_v0", canonical="gut_proton_matrix_element", version=0, topic="gut", term="proton_matrix_element", level=2, source="Aoki et al. (FLAG) 2021. Lattice QCD.", unit="GeV^3", digits=2, uncertainty_vdr=parse_decimal("0.004"), tags=["GUT", "proton_decay", "lattice", "matrix_element", "measured"])

# Proton decay bounds
proton_superk = _Node(vdr=VDR(16000000000000000000000000000000000, 1), key="proton_tau_superk_bound_v0", canonical="proton_tau_superk_bound", version=0, topic="proton", term="tau_superk_bound", level=2, source="Super-Kamiokande 2020. tau(p -> e+pi0) > 1.6e34 yr.", unit="years", digits=2, tags=["proton_decay", "Super-K", "experimental_bound", "measured"])
proton_hyperk = _Node(vdr=VDR(100000000000000000000000000000000000, 1), key="proton_tau_hyperk_sensitivity_v0", canonical="proton_tau_hyperk_sensitivity", version=0, topic="proton", term="tau_hyperk_sensitivity", level=2, source="Hyper-Kamiokande TDR 2018. ~10^35 yr.", unit="years", digits=1, tags=["proton_decay", "Hyper-K", "projected", "sensitivity"])

# Confinement boundary
lattice_factor_proton = _Node(vdr=VDR(47, 10), key="conf_lattice_factor_proton_v0", canonical="conf_lattice_factor_proton", version=0, topic="confinement", term="lattice_factor_proton", level=2, source="BMW collaboration. m_p / Lambda_QCD ~ 4.7.", unit="dimensionless", tags=["lattice", "QCD", "proton", "confinement"])
lattice_factor_proton_unc = _Node(vdr=VDR(5, 10), key="conf_lattice_factor_proton_unc_v0", canonical="conf_lattice_factor_proton_unc", version=0, topic="confinement", term="lattice_factor_proton_unc", level=2, source="BMW collaboration. Uncertainty on C.", unit="dimensionless", tags=["lattice", "QCD", "uncertainty"])
pion_decay_constant = _Node(vdr=VDR(9221, 100), key="conf_pion_decay_constant_v0", canonical="conf_pion_decay_constant", version=0, topic="confinement", term="pion_decay_constant", level=2, source="PDG 2024. f_pi = 92.21 +/- 0.14 MeV.", unit="MeV", tags=["pion", "QCD", "decay_constant", "measured"])
pion_decay_constant_unc = _Node(vdr=VDR(14, 100), key="conf_pion_decay_constant_unc_v0", canonical="conf_pion_decay_constant_unc", version=0, topic="confinement", term="pion_decay_constant_unc", level=2, source="PDG 2024.", unit="MeV", tags=["pion", "QCD", "uncertainty"])
alpha_s_cd_predicted = _Node(vdr=VDR(1184, 10000), key="conf_alpha_s_cd_predicted_v0", canonical="conf_alpha_s_cd_predicted", version=0, topic="confinement", term="alpha_s_cd_predicted", level=3, source="CD one-loop crossing prediction for alpha_s(M_Z).", unit="dimensionless", tags=["alpha_s", "CD", "predicted"])

ALL = [
    alpha_1_inv_mz, alpha_2_inv_mz, alpha_3_inv_mz,
    cd_mass_lower, cd_mass_upper, cd_mass_reference, cd_mixing_angle, cd_hypercharge_gut,
    alpha_gut_estimate, proton_matrix_element,
    proton_superk, proton_hyperk,
    lattice_factor_proton, lattice_factor_proton_unc,
    pion_decay_constant, pion_decay_constant_unc, alpha_s_cd_predicted,
]

