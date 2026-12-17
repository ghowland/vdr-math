"""Koide relation parameters for charged leptons and quarks."""

from vdr.core import VDR
from vdr.data._node import _Node

charged_leptons_k = _Node(
    vdr=VDR(1333321023, 2000000000),
    key="koide_charged_leptons_k_v0", canonical="koide_charged_leptons_k",
    version=0, topic="koide", term="charged_leptons_k", level=2,
    source="DATA-4 derived", unit="dimensionless", digits=10,
    tags=["Koide", "ratio"],
    legacy_refs={"data4": "K8", "phys24": "K_koide"},
)

charged_leptons_a2 = _Node(
    vdr=VDR(624988459, 312500000),
    key="koide_charged_leptons_a2_v0", canonical="koide_charged_leptons_a2",
    version=0, topic="koide", term="charged_leptons_a2", level=2,
    source="Koide from m_e, m_mu, m_tau", unit="dimensionless", digits=6,
    notes="Measurement, NOT hypothesis. a^2=2 is Level 1 hypothesis.",
    tags=["Koide"],
    legacy_refs={"phys24": "a2_lep"},
)

down_quarks_a2 = _Node(
    vdr=VDR(2387725461, 1000000000),
    key="koide_down_quarks_a2_v0", canonical="koide_down_quarks_a2",
    version=0, topic="koide", term="down_quarks_a2", level=2,
    source="Koide from m_d, m_s, m_b", unit="dimensionless", digits=3,
    tags=["Koide", "quark"],
    legacy_refs={"phys24": "a2_down"},
)

up_quarks_a2 = _Node(
    vdr=VDR(6185522571, 2000000000),
    key="koide_up_quarks_a2_v0", canonical="koide_up_quarks_a2",
    version=0, topic="koide", term="up_quarks_a2", level=2,
    source="Koide from m_u, m_c, m_t", unit="dimensionless", digits=3,
    tags=["Koide", "quark"],
    legacy_refs={"phys24": "a2_up"},
)

ALL = [charged_leptons_k, charged_leptons_a2, down_quarks_a2, up_quarks_a2]

