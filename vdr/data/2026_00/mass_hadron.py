"""Hadron masses from PDG 2024."""

from vdr.core import VDR
from vdr.data._node import _Node

lambda_baryon = _Node(
    vdr=VDR(1115683, 1000),
    key="hadron_mass_lambda_v0", canonical="hadron_mass_lambda",
    version=0, topic="hadron", term="mass_lambda", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

sigma_plus = _Node(
    vdr=VDR(1189370, 1000),
    key="hadron_mass_sigma_plus_v0", canonical="hadron_mass_sigma_plus",
    version=0, topic="hadron", term="mass_sigma_plus", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

sigma_zero = _Node(
    vdr=VDR(1192642, 1000),
    key="hadron_mass_sigma_zero_v0", canonical="hadron_mass_sigma_zero",
    version=0, topic="hadron", term="mass_sigma_zero", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

sigma_minus = _Node(
    vdr=VDR(1197449, 1000),
    key="hadron_mass_sigma_minus_v0", canonical="hadron_mass_sigma_minus",
    version=0, topic="hadron", term="mass_sigma_minus", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

xi_zero = _Node(
    vdr=VDR(1314860, 1000),
    key="hadron_mass_xi_zero_v0", canonical="hadron_mass_xi_zero",
    version=0, topic="hadron", term="mass_xi_zero", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

omega_minus = _Node(
    vdr=VDR(1672450, 1000),
    key="hadron_mass_omega_minus_v0", canonical="hadron_mass_omega_minus",
    version=0, topic="hadron", term="mass_omega_minus", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

rho = _Node(
    vdr=VDR(77526, 100),
    key="hadron_mass_rho_v0", canonical="hadron_mass_rho",
    version=0, topic="hadron", term="mass_rho", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

kstar = _Node(
    vdr=VDR(89166, 100),
    key="hadron_mass_kstar_v0", canonical="hadron_mass_kstar",
    version=0, topic="hadron", term="mass_kstar", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

phi = _Node(
    vdr=VDR(101946, 100),
    key="hadron_mass_phi_v0", canonical="hadron_mass_phi",
    version=0, topic="hadron", term="mass_phi", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

eta = _Node(
    vdr=VDR(547862, 1000),
    key="hadron_mass_eta_v0", canonical="hadron_mass_eta",
    version=0, topic="hadron", term="mass_eta", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

d_plus = _Node(
    vdr=VDR(186966, 100),
    key="hadron_mass_d_plus_v0", canonical="hadron_mass_d_plus",
    version=0, topic="hadron", term="mass_d_plus", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

upsilon_1s = _Node(
    vdr=VDR(946030, 100),
    key="hadron_mass_upsilon_1s_v0", canonical="hadron_mass_upsilon_1s",
    version=0, topic="hadron", term="mass_upsilon_1s", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

upsilon_2s = _Node(
    vdr=VDR(1002326, 100),
    key="hadron_mass_upsilon_2s_v0", canonical="hadron_mass_upsilon_2s",
    version=0, topic="hadron", term="mass_upsilon_2s", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

upsilon_3s = _Node(
    vdr=VDR(1035520, 100),
    key="hadron_mass_upsilon_3s_v0", canonical="hadron_mass_upsilon_3s",
    version=0, topic="hadron", term="mass_upsilon_3s", level=2,
    source="PDG 2024", unit="MeV", tags=["Level2", "mass"],
)

ALL = [
    lambda_baryon, sigma_plus, sigma_zero, sigma_minus,
    xi_zero, omega_minus, rho, kstar, phi, eta, d_plus,
    upsilon_1s, upsilon_2s, upsilon_3s,
]

