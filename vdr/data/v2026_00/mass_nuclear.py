"""Nuclear masses, binding energies, and SEMF coefficients."""

from vdr.core import VDR
from vdr.data._node import _Node

neutron = _Node(
    vdr=VDR(46978271097, 50000000),
    key="mass_neutron_v0", canonical="mass_neutron",
    version=0, topic="mass", term="neutron", level=2,
    source="CODATA 2022", unit="MeV", digits=11,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "E1", "phys24": "m_n"},
)

neutron_proton_diff = _Node(
    vdr=VDR(129333251, 100000000),
    key="mass_neutron_proton_diff_v0", canonical="mass_neutron_proton_diff",
    version=0, topic="mass", term="neutron_proton_diff", level=2,
    source="CODATA 2022", unit="MeV", digits=8,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "E2", "phys24": "mn_mp_diff"},
)

pion_charged = _Node(
    vdr=VDR(13957039, 100000),
    key="mass_pion_charged_v0", canonical="mass_pion_charged",
    version=0, topic="mass", term="pion_charged", level=2,
    source="CODATA 2022", unit="MeV", digits=8,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "E3", "phys24": "m_pi_p"},
)

pion_neutral = _Node(
    vdr=VDR(134977, 1000),
    key="mass_pion_neutral_v0", canonical="mass_pion_neutral",
    version=0, topic="mass", term="pion_neutral", level=2,
    source="CODATA 2022", unit="MeV", digits=7,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "E4", "phys24": "m_pi_0"},
)

kaon_charged = _Node(
    vdr=VDR(493677, 1000),
    key="mass_kaon_charged_v0", canonical="mass_kaon_charged",
    version=0, topic="mass", term="kaon_charged", level=2,
    source="CODATA 2022", unit="MeV", digits=6,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "E5", "phys24": "m_K_p"},
)

deuteron = _Node(
    vdr=VDR(375122589, 200000),
    key="mass_deuteron_v0", canonical="mass_deuteron",
    version=0, topic="mass", term="deuteron", level=2,
    source="CODATA 2022", unit="MeV", digits=12,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "E6", "phys24": "m_D"},
)

helium4 = _Node(
    vdr=VDR(18636897059, 5000000),
    key="mass_helium4_v0", canonical="mass_helium4",
    version=0, topic="mass", term="helium4", level=2,
    source="CODATA 2022", unit="MeV", digits=10,
    tags=["nuclear", "mass"],
    legacy_refs={"data4": "E7", "phys24": "m_He4"},
)

deuteron_binding = _Node(
    vdr=VDR(111228307, 50000000),
    key="energy_deuteron_binding_v0", canonical="energy_deuteron_binding",
    version=0, topic="energy", term="deuteron_binding", level=2,
    source="CODATA 2022", unit="MeV", digits=8,
    tags=["nuclear"],
    legacy_refs={"data4": "E8", "phys24": "E_D"},
)

# Semi-empirical mass formula coefficients
semf_av = _Node(
    vdr=VDR(1556, 100),
    key="nuclear_binding_av_v0", canonical="nuclear_binding_av",
    version=0, topic="nuclear", term="binding_av", level=2,
    source="Semi-empirical mass formula", unit="MeV",
    tags=["Level2", "binding"],
)

semf_as = _Node(
    vdr=VDR(1723, 100),
    key="nuclear_binding_as_v0", canonical="nuclear_binding_as",
    version=0, topic="nuclear", term="binding_as", level=2,
    source="Semi-empirical mass formula", unit="MeV",
    tags=["Level2", "binding"],
)

semf_ac = _Node(
    vdr=VDR(697, 1000),
    key="nuclear_binding_ac_v0", canonical="nuclear_binding_ac",
    version=0, topic="nuclear", term="binding_ac", level=2,
    source="Semi-empirical mass formula", unit="MeV",
    tags=["Level2", "binding"],
)

semf_aa = _Node(
    vdr=VDR(2329, 100),
    key="nuclear_binding_aa_v0", canonical="nuclear_binding_aa",
    version=0, topic="nuclear", term="binding_aa", level=2,
    source="Semi-empirical mass formula", unit="MeV",
    tags=["Level2", "binding"],
)

ALL = [
    neutron, neutron_proton_diff,
    pion_charged, pion_neutral, kaon_charged,
    deuteron, helium4, deuteron_binding,
    semf_av, semf_as, semf_ac, semf_aa,
]

