"""Independent alpha measurements from atom recoil and CODATA."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

alpha_inv_cs_recoil = _Node(
    vdr=parse_decimal("137.035999046"),
    key="coupling_alpha_inv_cs_recoil_v0",
    canonical="coupling_alpha_inv_cs_recoil",
    version=0, topic="coupling", term="alpha_inv_cs_recoil", level=2,
    source="Parker et al. 2018. Science 360, 191. Cs recoil.",
    unit="dimensionless", digits=12,
    uncertainty_vdr=parse_decimal("0.000000027"),
    tags=["alpha", "Cs", "recoil", "measured"],
    notes="alpha^-1 from Cs atom recoil. 0.20 ppb.",
)

alpha_inv_rb_recoil = _Node(
    vdr=parse_decimal("137.035999206"),
    key="coupling_alpha_inv_rb_recoil_v0",
    canonical="coupling_alpha_inv_rb_recoil",
    version=0, topic="coupling", term="alpha_inv_rb_recoil", level=2,
    source="Morel et al. 2020. Nature 588, 61. Rb recoil.",
    unit="dimensionless", digits=12,
    uncertainty_vdr=parse_decimal("0.000000011"),
    tags=["alpha", "Rb", "recoil", "measured"],
    notes="alpha^-1 from Rb atom recoil. 0.081 ppb. Currently most precise independent alpha.",
)

alpha_inv_codata_2018 = _Node(
    vdr=parse_decimal("137.035999084"),
    key="qed_alpha_inv_codata_2018_v0",
    canonical="qed_alpha_inv_codata_2018",
    version=0, topic="qed", term="alpha_inv_codata_2018", level=2,
    source="CODATA 2018 recommended value",
    unit="dimensionless", digits=12,
    uncertainty_vdr=parse_decimal("0.000000021"),
    tags=["alpha", "CODATA", "recommended"],
    notes="CODATA 2018 least-squares adjustment. 0.15 ppb.",
)

alpha_inv_from_ae = _Node(
    vdr=parse_decimal("137.035998583"),
    key="qed_alpha_inv_from_ae_phys9_v0",
    canonical="qed_alpha_inv_from_ae_phys9",
    version=0, topic="qed", term="alpha_inv_from_ae_phys9", level=3,
    source="PHYS-9 extraction. a_e + A1-A4 via Newton inversion.",
    unit="dimensionless", digits=12,
    tags=["alpha", "derived", "QED", "PHYS-9"],
    notes="4-loop truncation. 4.3 ppb from CODATA. Residual accounted by known missing contributions.",
)

ALL = [alpha_inv_cs_recoil, alpha_inv_rb_recoil, alpha_inv_codata_2018, alpha_inv_from_ae]

