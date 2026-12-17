"""SM one-loop beta function coefficients and two-loop bij matrix."""

from vdr.core import VDR
from vdr.data._node import _Node

# One-loop totals
b1_sm = _Node(vdr=VDR(41, 10), key="beta_sm_u1_total_v0", canonical="beta_sm_u1_total", version=0, topic="beta", term="sm_u1_total", level=1, source="SM one-loop", unit="dimensionless", tags=["Level1", "U1", "SM"], legacy_refs={"data4": "N1", "phys24": "b1_SM"})
b2_sm = _Node(vdr=VDR(-19, 6), key="beta_sm_su2_total_v0", canonical="beta_sm_su2_total", version=0, topic="beta", term="sm_su2_total", level=1, source="SM one-loop", unit="dimensionless", tags=["Level1", "SU2", "SM"], legacy_refs={"data4": "N2", "phys24": "b2_SM"})
b3_sm = _Node(vdr=VDR(-7, 1), key="beta_sm_su3_total_v0", canonical="beta_sm_su3_total", version=0, topic="beta", term="sm_su3_total", level=1, source="SM one-loop", unit="dimensionless", tags=["Level1", "SU3", "SM"], legacy_refs={"data4": "N3", "phys24": "b3_SM"})

# Higgs pieces (also in representations.py as rep_higgs_db*, kept here for beta context)
b1_higgs = _Node(vdr=VDR(1, 10), key="beta_sm_u1_higgs_v0", canonical="beta_sm_u1_higgs", version=0, topic="beta", term="sm_u1_higgs", level=1, source="Table 1 / phys24_lib.py", unit="dimensionless", tags=["Level1", "U1", "SM", "Higgs"])
b2_higgs = _Node(vdr=VDR(1, 6), key="beta_sm_su2_higgs_v0", canonical="beta_sm_su2_higgs", version=0, topic="beta", term="sm_su2_higgs", level=1, source="Table 1 / phys24_lib.py", unit="dimensionless", tags=["Level1", "SU2", "SM", "Higgs"])
b3_higgs = _Node(vdr=VDR(0, 1), key="beta_sm_su3_higgs_v0", canonical="beta_sm_su3_higgs", version=0, topic="beta", term="sm_su3_higgs", level=1, source="Table 1 / phys24_lib.py", unit="dimensionless", tags=["Level1", "SU3", "SM", "Higgs"])

# SM gap ratio
gap_sm = _Node(vdr=VDR(218, 115), key="gap_sm_ratio_v0", canonical="gap_sm_ratio", version=0, topic="gap", term="sm_ratio", level=1, source="(b1_SM-b2_SM)/(b2_SM-b3_SM)", unit="dimensionless", tags=["Level1", "GUT", "exact", "ratio"], legacy_refs={"data4": "N10", "phys24": "gap_SM"})

# Two-loop bij matrix (Machacek-Vaughn)
bij_u1_u1 = _Node(vdr=VDR(199, 50), key="beta_two_loop_sm_bij_u1_u1_v0", canonical="beta_two_loop_sm_bij_u1_u1", version=0, topic="beta", term="two_loop_sm_bij_u1_u1", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_u1_su2 = _Node(vdr=VDR(27, 10), key="beta_two_loop_sm_bij_u1_su2_v0", canonical="beta_two_loop_sm_bij_u1_su2", version=0, topic="beta", term="two_loop_sm_bij_u1_su2", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_u1_su3 = _Node(vdr=VDR(44, 5), key="beta_two_loop_sm_bij_u1_su3_v0", canonical="beta_two_loop_sm_bij_u1_su3", version=0, topic="beta", term="two_loop_sm_bij_u1_su3", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_su2_u1 = _Node(vdr=VDR(9, 10), key="beta_two_loop_sm_bij_su2_u1_v0", canonical="beta_two_loop_sm_bij_su2_u1", version=0, topic="beta", term="two_loop_sm_bij_su2_u1", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_su2_su2 = _Node(vdr=VDR(35, 6), key="beta_two_loop_sm_bij_su2_su2_v0", canonical="beta_two_loop_sm_bij_su2_su2", version=0, topic="beta", term="two_loop_sm_bij_su2_su2", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_su2_su3 = _Node(vdr=VDR(12, 1), key="beta_two_loop_sm_bij_su2_su3_v0", canonical="beta_two_loop_sm_bij_su2_su3", version=0, topic="beta", term="two_loop_sm_bij_su2_su3", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_su3_u1 = _Node(vdr=VDR(11, 10), key="beta_two_loop_sm_bij_su3_u1_v0", canonical="beta_two_loop_sm_bij_su3_u1", version=0, topic="beta", term="two_loop_sm_bij_su3_u1", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_su3_su2 = _Node(vdr=VDR(9, 2), key="beta_two_loop_sm_bij_su3_su2_v0", canonical="beta_two_loop_sm_bij_su3_su2", version=0, topic="beta", term="two_loop_sm_bij_su3_su2", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])
bij_su3_su3 = _Node(vdr=VDR(-26, 1), key="beta_two_loop_sm_bij_su3_su3_v0", canonical="beta_two_loop_sm_bij_su3_su3", version=0, topic="beta", term="two_loop_sm_bij_su3_su3", level=1, source="Machacek-Vaughn", unit="dimensionless", tags=["Level1", "two-loop", "SM"])

ALL = [
    b1_sm, b2_sm, b3_sm, b1_higgs, b2_higgs, b3_higgs, gap_sm,
    bij_u1_u1, bij_u1_su2, bij_u1_su3,
    bij_su2_u1, bij_su2_su2, bij_su2_su3,
    bij_su3_u1, bij_su3_su2, bij_su3_su3,
]

