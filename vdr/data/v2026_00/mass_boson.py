"""Electroweak boson masses, top quark, and Z width."""

from vdr.core import VDR
from vdr.data._node import _Node

z_boson = _Node(
    vdr=VDR(455938, 5),
    key="mass_z_boson_v0", canonical="mass_z_boson",
    version=0, topic="mass", term="z_boson", level=2,
    source="LEP/PDG", unit="MeV", digits=6,
    tags=["EW", "PDG"],
    legacy_refs={"data4": "C1", "phys24": "M_Z"},
)

z_boson_width = _Node(
    vdr=VDR(12476, 5),
    key="mass_z_boson_width_v0", canonical="mass_z_boson_width",
    version=0, topic="mass", term="z_boson_width", level=2,
    source="LEP/PDG", unit="MeV", digits=5,
    tags=["EW", "PDG"],
    legacy_refs={"data4": "C2", "phys24": "Gamma_Z"},
)

w_boson = _Node(
    vdr=VDR(401846, 5),
    key="mass_w_boson_v0", canonical="mass_w_boson",
    version=0, topic="mass", term="w_boson", level=2,
    source="LEP/PDG", unit="MeV", digits=6,
    tags=["EW", "PDG"],
    legacy_refs={"data4": "C3", "phys24": "M_W"},
)

top_quark = _Node(
    vdr=VDR(172570, 1),
    key="mass_top_quark_v0", canonical="mass_top_quark",
    version=0, topic="mass", term="top_quark", level=2,
    source="LEP/PDG", unit="MeV", digits=5,
    tags=["quark", "mass"],
    legacy_refs={"data4": "C4", "phys24": "m_t"},
)

higgs_boson = _Node(
    vdr=VDR(125200, 1),
    key="mass_higgs_boson_v0", canonical="mass_higgs_boson",
    version=0, topic="mass", term="higgs_boson", level=2,
    source="LEP/PDG", unit="MeV", digits=5,
    tags=["scalar", "EW"],
    legacy_refs={"data4": "C5", "phys24": "m_H"},
)

ALL = [z_boson, z_boson_width, w_boson, top_quark, higgs_boson]

