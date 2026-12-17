"""Lepton masses and proton/electron mass ratio."""

from vdr.core import VDR
from vdr.data._node import _Node

electron = _Node(
    vdr=VDR(51099895069, 100000000000),
    key="mass_electron_v0", canonical="mass_electron",
    version=0, topic="mass", term="electron", level=2,
    source="CODATA 2022", unit="MeV", digits=11,
    tags=["lepton", "mass"],
    legacy_refs={"data4": "B2", "phys24": "m_e"},
)

muon = _Node(
    vdr=VDR(211316751, 2000000),
    key="mass_muon_v0", canonical="mass_muon",
    version=0, topic="mass", term="muon", level=2,
    source="CODATA 2022", unit="MeV", digits=10,
    tags=["lepton", "mass"],
    legacy_refs={"data4": "B3", "phys24": "m_mu"},
)

tau = _Node(
    vdr=VDR(88843, 50),
    key="mass_tau_v0", canonical="mass_tau",
    version=0, topic="mass", term="tau", level=2,
    source="CODATA 2022", unit="MeV", digits=6,
    tags=["lepton", "mass", "Koide"],
    legacy_refs={"data4": "B4", "phys24": "m_tau"},
)

proton = _Node(
    vdr=VDR(93827208943, 100000000),
    key="mass_proton_v0", canonical="mass_proton",
    version=0, topic="mass", term="proton", level=2,
    source="CODATA 2022", unit="MeV", digits=11,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "B5", "phys24": "m_p"},
)

proton_electron_ratio = _Node(
    vdr=VDR(183615267343, 100000000),
    key="ratio_proton_electron_mass_v0", canonical="ratio_proton_electron_mass",
    version=0, topic="ratio", term="proton_electron_mass", level=2,
    source="CODATA 2022", unit="dimensionless", digits=13,
    tags=["ratio"],
    legacy_refs={"data4": "B6", "phys24": "mp_me"},
)

muon_rest_lifetime = _Node(
    vdr=VDR(21969811, 10000000000000),
    key="mass_muon_rest_lifetime_v0", canonical="mass_muon_rest_lifetime",
    version=0, topic="mass", term="muon_rest_lifetime", level=2,
    source="PDG", unit="s",
    tags=["lepton", "lifetime"],
)

ALL = [electron, muon, tau, proton, proton_electron_ratio, muon_rest_lifetime]

