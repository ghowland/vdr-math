"""Cabibbo Doublet: representation spec, one-loop shifts, modified totals, two-loop dbij."""

from vdr.core import VDR
from vdr.data._node import _Node

# CD representation: (3, 2, 1/6) vector-like
cd_su3_dim = _Node(vdr=VDR(3, 1), key="rep_cd_su3_dim_v0", canonical="rep_cd_su3_dim", version=0, topic="rep", term="cd_su3_dim", level=1, source="SM representation", unit="dimensionless", tags=["CD", "BSM", "SU3"])
cd_su2_dim = _Node(vdr=VDR(2, 1), key="rep_cd_su2_dim_v0", canonical="rep_cd_su2_dim", version=0, topic="rep", term="cd_su2_dim", level=1, source="SM representation", unit="dimensionless", tags=["CD", "BSM", "SU2"])
cd_hypercharge = _Node(vdr=VDR(1, 6), key="rep_cd_hypercharge_v0", canonical="rep_cd_hypercharge", version=0, topic="rep", term="cd_hypercharge", level=1, source="SM representation", unit="dimensionless", tags=["CD", "BSM"])
cd_type = _Node(key="rep_cd_type_v0", canonical="rep_cd_type", version=0, topic="rep", term="cd_type", level=1, source="SM representation", unit="classification", classification="vector-like", tags=["CD", "BSM"])

# One-loop shifts
db1_cd = _Node(vdr=VDR(1, 15), key="beta_cabibbo_doublet_u1_shift_v0", canonical="beta_cabibbo_doublet_u1_shift", version=0, topic="beta", term="cabibbo_doublet_u1_shift", level=1, source="VL Dynkin formula", unit="dimensionless", tags=["Level1", "U1", "CD"], legacy_refs={"data4": "N4", "phys24": "db1_VL"})
db2_cd = _Node(vdr=VDR(1, 1), key="beta_cabibbo_doublet_su2_shift_v0", canonical="beta_cabibbo_doublet_su2_shift", version=0, topic="beta", term="cabibbo_doublet_su2_shift", level=1, source="VL Dynkin formula", unit="dimensionless", tags=["Level1", "SU2", "CD"], legacy_refs={"data4": "N5", "phys24": "db2_VL"})
db3_cd = _Node(vdr=VDR(1, 3), key="beta_cabibbo_doublet_su3_shift_v0", canonical="beta_cabibbo_doublet_su3_shift", version=0, topic="beta", term="cabibbo_doublet_su3_shift", level=1, source="VL Dynkin formula", unit="dimensionless", notes="1/3 for VL, not 2/3 for chiral", tags=["Level1", "SU3", "CD"], legacy_refs={"data4": "N6", "phys24": "db3_VL"})

# Modified totals (SM + CD)
b1_mod = _Node(vdr=VDR(25, 6), key="beta_modified_u1_total_v0", canonical="beta_modified_u1_total", version=0, topic="beta", term="modified_u1_total", level=1, source="SM + CD", unit="dimensionless", tags=["Level1", "U1", "modified", "CD"], legacy_refs={"phys24": "b1_mod"})
b2_mod = _Node(vdr=VDR(-13, 6), key="beta_modified_su2_total_v0", canonical="beta_modified_su2_total", version=0, topic="beta", term="modified_su2_total", level=1, source="SM + CD", unit="dimensionless", tags=["Level1", "SU2", "modified", "CD"], legacy_refs={"phys24": "b2_mod"}, pitfalls=[{"wrong": "b2_mod = -19/6 + 1 = -13/6 WRONG sign check", "right": "b2_mod = -19/6 + 1 = -13/6 CORRECT", "session": "verified"}])
b3_mod = _Node(vdr=VDR(-20, 3), key="beta_modified_su3_total_v0", canonical="beta_modified_su3_total", version=0, topic="beta", term="modified_su3_total", level=1, source="SM + CD", unit="dimensionless", tags=["Level1", "SU3", "modified", "CD"], legacy_refs={"phys24": "b3_mod"})

# CD gap ratio
gap_cd = _Node(vdr=VDR(38, 27), key="gap_cabibbo_doublet_ratio_v0", canonical="gap_cabibbo_doublet_ratio", version=0, topic="gap", term="cabibbo_doublet_ratio", level=1, source="(b1_mod-b2_mod)/(b2_mod-b3_mod)", unit="dimensionless", tags=["Level1", "GUT", "exact", "ratio", "CD"], legacy_refs={"data4": "N11", "phys24": "gap_VL"})

# Two-loop CD dbij matrix (corrected su2_su2 = 15/4)
dbij_u1_u1 = _Node(vdr=VDR(7, 15), key="beta_two_loop_cabibbo_doublet_dbij_u1_u1_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_u1_u1", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_u1_u1", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])
dbij_u1_su2 = _Node(vdr=VDR(1, 15), key="beta_two_loop_cabibbo_doublet_dbij_u1_su2_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_u1_su2", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_u1_su2", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])
dbij_u1_su3 = _Node(vdr=VDR(16, 135), key="beta_two_loop_cabibbo_doublet_dbij_u1_su3_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_u1_su3", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_u1_su3", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])
dbij_su2_u1 = _Node(vdr=VDR(1, 30), key="beta_two_loop_cabibbo_doublet_dbij_su2_u1_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_su2_u1", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_su2_u1", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])
dbij_su2_su2 = _Node(vdr=VDR(15, 4), key="beta_two_loop_cabibbo_doublet_dbij_su2_su2_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_su2_su2", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_su2_su2", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", notes="su2_su2 = 15/4 is corrected value, not 39/4.", tags=["Level1", "two-loop", "CD"])
dbij_su2_su3 = _Node(vdr=VDR(8, 3), key="beta_two_loop_cabibbo_doublet_dbij_su2_su3_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_su2_su3", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_su2_su3", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])
dbij_su3_u1 = _Node(vdr=VDR(1, 45), key="beta_two_loop_cabibbo_doublet_dbij_su3_u1_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_su3_u1", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_su3_u1", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])
dbij_su3_su2 = _Node(vdr=VDR(1, 1), key="beta_two_loop_cabibbo_doublet_dbij_su3_su2_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_su3_su2", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_su3_su2", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])
dbij_su3_su3 = _Node(vdr=VDR(40, 9), key="beta_two_loop_cabibbo_doublet_dbij_su3_su3_v0", canonical="beta_two_loop_cabibbo_doublet_dbij_su3_su3", version=0, topic="beta", term="two_loop_cabibbo_doublet_dbij_su3_su3", level=1, source="Table 7 / phys24_lib.py", unit="dimensionless", tags=["Level1", "two-loop", "CD"])

# Confinement boundary values
b3_formula_gluon = _Node(vdr=VDR(-11, 1), key="conf_b3_formula_gluon_v0", canonical="conf_b3_formula_gluon", version=0, topic="confinement", term="b3_formula_gluon", level=1, source="Yang-Mills gluon self-interaction. -11/3 * C2(adj) = -11/3 * 3 = -11.", unit="dimensionless", tags=["beta", "SU3", "gluon", "structural"])
b3_per_flavor = _Node(vdr=VDR(2, 3), key="conf_b3_per_flavor_v0", canonical="conf_b3_per_flavor", version=0, topic="confinement", term="b3_per_flavor", level=1, source="One Weyl fermion in fundamental of SU(3) contributes 2/3.", unit="dimensionless", tags=["beta", "SU3", "fermion", "structural"])

ALL = [
    cd_su3_dim, cd_su2_dim, cd_hypercharge, cd_type,
    db1_cd, db2_cd, db3_cd,
    b1_mod, b2_mod, b3_mod, gap_cd,
    dbij_u1_u1, dbij_u1_su2, dbij_u1_su3,
    dbij_su2_u1, dbij_su2_su2, dbij_su2_su3,
    dbij_su3_u1, dbij_su3_su2, dbij_su3_su3,
    b3_formula_gluon, b3_per_flavor,
]

