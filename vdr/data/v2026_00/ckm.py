"""CKM matrix elements, mixing angles, and unitarity."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

sin_theta_12 = _Node(
    vdr=VDR(22501, 100000),
    key="ckm_sin_theta_12_v0", canonical="ckm_sin_theta_12",
    version=0, topic="ckm", term="sin_theta_12", level=2,
    source="PDG 2024", unit="dimensionless", digits=5,
    tags=["CKM"],
    legacy_refs={"data4": "D6", "phys24": "sin_t12"},
)

sin_theta_23 = _Node(
    vdr=VDR(2091, 50000),
    key="ckm_sin_theta_23_v0", canonical="ckm_sin_theta_23",
    version=0, topic="ckm", term="sin_theta_23", level=2,
    source="PDG 2024", unit="dimensionless", digits=4,
    tags=["CKM"],
    legacy_refs={"data4": "D7", "phys24": "sin_t23"},
)

sin_theta_13 = _Node(
    vdr=VDR(737, 200000),
    key="ckm_sin_theta_13_v0", canonical="ckm_sin_theta_13",
    version=0, topic="ckm", term="sin_theta_13", level=2,
    source="PDG 2024", unit="dimensionless", digits=4,
    tags=["CKM"],
    legacy_refs={"data4": "D8", "phys24": "sin_t13"},
)

cabibbo_angle_pdg = _Node(
    vdr=parse_decimal("0.22501"),
    key="ckm_cabibbo_angle_pdg_v0", canonical="ckm_cabibbo_angle_pdg",
    version=0, topic="ckm", term="cabibbo_angle_pdg", level=2,
    source="PDG 2024", unit="dimensionless", digits=5,
    uncertainty_vdr=parse_decimal("0.00068"),
    tags=["CKM", "Cabibbo", "angle", "measured"],
)

vud_measured = _Node(
    vdr=parse_decimal("0.97373"),
    key="ckm_vud_measured_v0", canonical="ckm_vud_measured",
    version=0, topic="ckm", term="vud_measured", level=2,
    source="Hardy, Towner 2020. PDG 2024.", unit="dimensionless", digits=5,
    uncertainty_vdr=parse_decimal("0.00031"),
    tags=["CKM", "V_ud", "beta_decay", "measured"],
)

vus_measured = _Node(
    vdr=parse_decimal("0.2243"),
    key="ckm_vus_measured_v0", canonical="ckm_vus_measured",
    version=0, topic="ckm", term="vus_measured", level=2,
    source="PDG 2024", unit="dimensionless", digits=4,
    uncertainty_vdr=parse_decimal("0.0005"),
    tags=["CKM", "V_us", "kaon", "measured"],
)

vub_measured = _Node(
    vdr=parse_decimal("0.00382"),
    key="ckm_vub_measured_v0", canonical="ckm_vub_measured",
    version=0, topic="ckm", term="vub_measured", level=2,
    source="PDG 2024", unit="dimensionless", digits=3,
    uncertainty_vdr=parse_decimal("0.00020"),
    tags=["CKM", "V_ub", "B_physics", "measured"],
)

first_row_unitarity_measured = _Node(
    vdr=parse_decimal("0.99848"),
    key="ckm_first_row_unitarity_measured_v0",
    canonical="ckm_first_row_unitarity_measured",
    version=0, topic="ckm", term="first_row_unitarity_measured", level=2,
    source="PDG 2024. |V_ud|^2 + |V_us|^2 + |V_ub|^2.",
    unit="dimensionless", digits=5,
    uncertainty_vdr=parse_decimal("0.00061"),
    tags=["CKM", "unitarity", "deficit", "measured"],
    notes="The Cabibbo angle anomaly: 2.5 sigma deficit from unitarity.",
)

vud_unc = _Node(
    vdr=parse_decimal("0.00031"),
    key="ckm_vud_unc_v0", canonical="ckm_vud_unc",
    version=0, topic="ckm", term="vud_unc", level=2,
    source="PDG 2024", unit="dimensionless",
    tags=["CKM", "V_ud", "uncertainty"],
)

first_row_unitarity_unc = _Node(
    vdr=parse_decimal("0.00061"),
    key="ckm_first_row_unitarity_unc_v0",
    canonical="ckm_first_row_unitarity_unc",
    version=0, topic="ckm", term="first_row_unitarity_unc", level=2,
    source="PDG 2024", unit="dimensionless",
    tags=["CKM", "unitarity", "uncertainty"],
)

ALL = [
    sin_theta_12, sin_theta_23, sin_theta_13,
    cabibbo_angle_pdg, vud_measured, vus_measured, vub_measured,
    first_row_unitarity_measured, vud_unc, first_row_unitarity_unc,
]

