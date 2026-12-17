"""Mass ratios and lattice QCD quark mass ratios."""

from vdr.core import VDR
from vdr.data._node import _Node

muon_electron = _Node(
    vdr=VDR(20676828270846717969, 100000000000000000),
    key="ratio_muon_electron_v0", canonical="ratio_muon_electron",
    version=0, topic="ratio", term="muon_electron", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=10,
    legacy_refs={"data4": "K1", "phys24": "mmu_me"},
)

tau_electron = _Node(
    vdr=VDR(347723, 100),
    key="ratio_tau_electron_v0", canonical="ratio_tau_electron",
    version=0, topic="ratio", term="tau_electron", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=6,
    legacy_refs={"data4": "K2", "phys24": "mtau_me"},
)

tau_muon = _Node(
    vdr=VDR(16817, 1000),
    key="ratio_tau_muon_v0", canonical="ratio_tau_muon",
    version=0, topic="ratio", term="tau_muon", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=5,
    legacy_refs={"data4": "K3", "phys24": "mtau_mmu"},
)

neutron_proton = _Node(
    vdr=VDR(2503446048658405951, 2500000000000000000),
    key="ratio_neutron_proton_v0", canonical="ratio_neutron_proton",
    version=0, topic="ratio", term="neutron_proton", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=11,
    legacy_refs={"data4": "K4", "phys24": "mn_mp"},
)

w_z_mass = _Node(
    vdr=VDR(881361, 1000000),
    key="ratio_w_z_mass_v0", canonical="ratio_w_z_mass",
    version=0, topic="ratio", term="w_z_mass", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=6,
    legacy_refs={"data4": "K5", "phys24": "MW_MZ"},
)

higgs_z_mass = _Node(
    vdr=VDR(137299, 100000),
    key="ratio_higgs_z_mass_v0", canonical="ratio_higgs_z_mass",
    version=0, topic="ratio", term="higgs_z_mass", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=5,
    legacy_refs={"data4": "K6", "phys24": "mH_MZ"},
)

top_z_mass = _Node(
    vdr=VDR(189247, 100000),
    key="ratio_top_z_mass_v0", canonical="ratio_top_z_mass",
    version=0, topic="ratio", term="top_z_mass", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=5,
    legacy_refs={"data4": "K7", "phys24": "mt_MZ"},
)

charm_strange_lattice = _Node(
    vdr=VDR(11783, 1000),
    key="ratio_charm_strange_lattice_v0", canonical="ratio_charm_strange_lattice",
    version=0, topic="ratio", term="charm_strange_lattice", level=2,
    source="FLAG lattice", unit="dimensionless", digits=5,
    notes="Independent of D3/D4. See DATA-4 Finding 15.",
    tags=["ratio", "FLAG"],
    legacy_refs={"data4": "D9", "phys24": "mc_ms"},
)

bottom_charm_lattice = _Node(
    vdr=VDR(2289, 500),
    key="ratio_bottom_charm_lattice_v0", canonical="ratio_bottom_charm_lattice",
    version=0, topic="ratio", term="bottom_charm_lattice", level=2,
    source="FLAG lattice", unit="dimensionless", digits=4,
    notes="Independent of D4/D5. See DATA-4 Finding 15.",
    tags=["ratio", "FLAG"],
    legacy_refs={"data4": "D10", "phys24": "mb_mc"},
)

up_down_lattice = _Node(
    vdr=VDR(97, 200),
    key="ratio_up_down_lattice_v0", canonical="ratio_up_down_lattice",
    version=0, topic="ratio", term="up_down_lattice", level=2,
    source="FLAG lattice", unit="dimensionless", digits=3,
    notes="Independent of D1/D2. See DATA-4 Finding 15.",
    tags=["ratio", "FLAG"],
    legacy_refs={"data4": "D11", "phys24": "mu_md"},
)

ALL = [
    muon_electron, tau_electron, tau_muon, neutron_proton,
    w_z_mass, higgs_z_mass, top_z_mass,
    charm_strange_lattice, bottom_charm_lattice, up_down_lattice,
]

