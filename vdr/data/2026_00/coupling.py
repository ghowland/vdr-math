"""Fundamental coupling constants and anomalous magnetic moments."""

from vdr.core import VDR
from vdr.data._node import _Node

alpha_em_inverse = _Node(
    vdr=VDR(137035999177, 1000000000),
    key="coupling_alpha_em_inverse_v0", canonical="coupling_alpha_em_inverse",
    version=0, topic="coupling", term="alpha_em_inverse", level=2,
    source="CODATA 2022", unit="dimensionless", digits=12,
    tags=["EM", "coupling"],
    legacy_refs={"data4": "B1", "phys24": "alpha_inv"},
)

alpha_em = _Node(
    vdr=VDR(1000000000, 137035999177),
    key="coupling_alpha_em_v0", canonical="coupling_alpha_em",
    version=0, topic="coupling", term="alpha_em", level=2,
    source="Derived: 1/alpha_inv", unit="dimensionless",
    tags=["Level2", "EM", "coupling"],
    legacy_refs={"phys24": "alpha_em"},
)

sin2_theta_w = _Node(
    vdr=VDR(11561, 50000),
    key="coupling_sin2_theta_w_v0", canonical="coupling_sin2_theta_w",
    version=0, topic="coupling", term="sin2_theta_w", level=2,
    source="LEP-SLD", unit="dimensionless", digits=5,
    tags=["weak", "coupling", "EW"],
    legacy_refs={"data4": "B11", "phys24": "sin2_tW"},
)

alpha_s_mz = _Node(
    vdr=VDR(59, 500),
    key="coupling_alpha_s_mz_v0", canonical="coupling_alpha_s_mz",
    version=0, topic="coupling", term="alpha_s_mz", level=2,
    source="PDG", unit="dimensionless", digits=4,
    tags=["strong", "coupling", "QCD"],
    legacy_refs={"data4": "B12", "phys24": "alpha_s"},
)

fermi_constant = _Node(
    vdr=VDR(2915947, 250000000000),
    key="coupling_fermi_constant_v0", canonical="coupling_fermi_constant",
    version=0, topic="coupling", term="fermi_constant", level=2,
    source="LEP/PDG", unit="GeV^-2", digits=8,
    tags=["EW"],
    legacy_refs={"data4": "C6", "phys24": "G_F"},
)

electron_anomalous_moment = _Node(
    vdr=VDR(115965218059, 100000000000000),
    key="coupling_electron_anomalous_moment_v0",
    canonical="coupling_electron_anomalous_moment",
    version=0, topic="coupling", term="electron_anomalous_moment", level=2,
    source="CODATA 2022", unit="dimensionless", digits=12,
    tags=["EM"],
    legacy_refs={"data4": "B9", "phys24": "a_e"},
)

muon_anomalous_moment = _Node(
    vdr=VDR(116592059, 100000000000),
    key="coupling_muon_anomalous_moment_v0",
    canonical="coupling_muon_anomalous_moment",
    version=0, topic="coupling", term="muon_anomalous_moment", level=2,
    source="CODATA 2022", unit="dimensionless", digits=9,
    tags=["EM"],
    legacy_refs={"data4": "B10", "phys24": "a_mu"},
)

z_width = _Node(
    vdr=VDR(24952, 10),
    key="coupling_z_width_v0", canonical="coupling_z_width",
    version=0, topic="coupling", term="z_width", level=2,
    source="LEP EWWG. Z total width.", unit="MeV",
    tags=["electroweak", "LEP", "measured"],
)

ALL = [
    alpha_em_inverse, alpha_em, sin2_theta_w, alpha_s_mz,
    fermi_constant, electron_anomalous_moment, muon_anomalous_moment,
    z_width,
]

