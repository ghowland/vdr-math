"""Quark masses (MS-bar) from PDG 2024."""

from vdr.core import VDR
from vdr.data._node import _Node

up = _Node(
    vdr=VDR(54, 25),
    key="mass_up_quark_v0", canonical="mass_up_quark",
    version=0, topic="mass", term="up_quark", level=2,
    source="PDG 2024", unit="MeV", digits=3,
    notes="MS-bar at 2 GeV",
    tags=["quark", "mass"],
    legacy_refs={"data4": "D1", "phys24": "m_u"},
)

down = _Node(
    vdr=VDR(47, 10),
    key="mass_down_quark_v0", canonical="mass_down_quark",
    version=0, topic="mass", term="down_quark", level=2,
    source="PDG 2024", unit="MeV", digits=3,
    notes="MS-bar at 2 GeV",
    tags=["quark", "mass"],
    legacy_refs={"data4": "D2", "phys24": "m_d"},
)

strange = _Node(
    vdr=VDR(187, 2),
    key="mass_strange_quark_v0", canonical="mass_strange_quark",
    version=0, topic="mass", term="strange_quark", level=2,
    source="PDG 2024", unit="MeV", digits=3,
    notes="MS-bar at 2 GeV",
    tags=["quark", "mass"],
    legacy_refs={"data4": "D3", "phys24": "m_s"},
)

charm = _Node(
    vdr=VDR(1273, 1),
    key="mass_charm_quark_v0", canonical="mass_charm_quark",
    version=0, topic="mass", term="charm_quark", level=2,
    source="PDG 2024", unit="MeV", digits=4,
    notes="MS-bar at m_c",
    tags=["quark", "mass"],
    legacy_refs={"data4": "D4", "phys24": "m_c"},
)

bottom = _Node(
    vdr=VDR(4183, 1),
    key="mass_bottom_quark_v0", canonical="mass_bottom_quark",
    version=0, topic="mass", term="bottom_quark", level=2,
    source="PDG 2024", unit="MeV", digits=4,
    notes="MS-bar at m_b",
    tags=["quark", "mass"],
    legacy_refs={"data4": "D5", "phys24": "m_b"},
)

ALL = [up, down, strange, charm, bottom]

