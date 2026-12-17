"""Cabibbo Doublet mixing angles from CKM deficit and LEP anomalies."""

from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

sin_theta14 = _Node(
    vdr=parse_decimal("0.045"),
    key="cd_sin_theta14_v0", canonical="cd_sin_theta14",
    version=0, topic="cd", term="sin_theta14", level=2,
    source="Belfatto & Berezhiani 2020. PLB 807, 135564.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.010"),
    tags=["CD", "CKM", "mixing", "theta14", "BSM"],
    notes="From |V_ud|^2 + |V_us|^2 + |V_ub|^2 = 1 - sin^2(theta_14).",
)

sin_theta24 = _Node(
    vdr=parse_decimal("0.010"),
    key="cd_sin_theta24_v0", canonical="cd_sin_theta24",
    version=0, topic="cd", term="sin_theta24", level=2,
    source="Estimated from kaon physics constraints. sin(theta_24) < 0.02.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.005"),
    tags=["CD", "CKM", "mixing", "theta24", "BSM", "estimated"],
)

sin_theta34 = _Node(
    vdr=parse_decimal("0.030"),
    key="cd_sin_theta34_v0", canonical="cd_sin_theta34",
    version=0, topic="cd", term="sin_theta34", level=2,
    source="Estimated from A_FB(b) anomaly at LEP. Berezhiani et al.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.015"),
    tags=["CD", "CKM", "mixing", "theta34", "BSM", "estimated"],
)

ALL = [sin_theta14, sin_theta24, sin_theta34]

