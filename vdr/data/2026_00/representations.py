"""SM fermion representations: quantum numbers, Dynkin indices, Higgs, generation democracy."""

from vdr.core import VDR
from vdr.data._node import _Node

# === Q_L: left-handed quark doublet (3, 2, 1/6) chiral ===

q_l_su3_dim = _Node(vdr=VDR(3, 1), key="rep_q_l_su3_dim_v0", canonical="rep_q_l_su3_dim", version=0, topic="rep", term="q_l_su3_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark", "SU3"])
q_l_su2_dim = _Node(vdr=VDR(2, 1), key="rep_q_l_su2_dim_v0", canonical="rep_q_l_su2_dim", version=0, topic="rep", term="q_l_su2_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark", "SU2"])
q_l_hypercharge = _Node(vdr=VDR(1, 6), key="rep_q_l_hypercharge_v0", canonical="rep_q_l_hypercharge", version=0, topic="rep", term="q_l_hypercharge", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark"])
q_l_type = _Node(key="rep_q_l_type_v0", canonical="rep_q_l_type", version=0, topic="rep", term="q_l_type", level=1, source="SM representation", unit="classification", classification="chiral", tags=["SM", "quark"])
q_l_db1 = _Node(vdr=VDR(1, 15), key="rep_q_l_db1_v0", canonical="rep_q_l_db1", version=0, topic="rep", term="q_l_db1", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])
q_l_db2 = _Node(vdr=VDR(1, 1), key="rep_q_l_db2_v0", canonical="rep_q_l_db2", version=0, topic="rep", term="q_l_db2", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])
q_l_db3 = _Node(vdr=VDR(2, 3), key="rep_q_l_db3_v0", canonical="rep_q_l_db3", version=0, topic="rep", term="q_l_db3", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])

# === u_R: right-handed up singlet (3, 1, 2/3) chiral ===

u_r_su3_dim = _Node(vdr=VDR(3, 1), key="rep_u_r_su3_dim_v0", canonical="rep_u_r_su3_dim", version=0, topic="rep", term="u_r_su3_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark", "SU3"])
u_r_su2_dim = _Node(vdr=VDR(1, 1), key="rep_u_r_su2_dim_v0", canonical="rep_u_r_su2_dim", version=0, topic="rep", term="u_r_su2_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark"])
u_r_hypercharge = _Node(vdr=VDR(2, 3), key="rep_u_r_hypercharge_v0", canonical="rep_u_r_hypercharge", version=0, topic="rep", term="u_r_hypercharge", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark"])
u_r_type = _Node(key="rep_u_r_type_v0", canonical="rep_u_r_type", version=0, topic="rep", term="u_r_type", level=1, source="SM representation", unit="classification", classification="chiral", tags=["SM", "quark"])
u_r_db1 = _Node(vdr=VDR(8, 15), key="rep_u_r_db1_v0", canonical="rep_u_r_db1", version=0, topic="rep", term="u_r_db1", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])
u_r_db2 = _Node(vdr=VDR(0, 1), key="rep_u_r_db2_v0", canonical="rep_u_r_db2", version=0, topic="rep", term="u_r_db2", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])
u_r_db3 = _Node(vdr=VDR(1, 3), key="rep_u_r_db3_v0", canonical="rep_u_r_db3", version=0, topic="rep", term="u_r_db3", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])

# === d_R: right-handed down singlet (3, 1, -1/3) chiral ===

d_r_su3_dim = _Node(vdr=VDR(3, 1), key="rep_d_r_su3_dim_v0", canonical="rep_d_r_su3_dim", version=0, topic="rep", term="d_r_su3_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark"])
d_r_su2_dim = _Node(vdr=VDR(1, 1), key="rep_d_r_su2_dim_v0", canonical="rep_d_r_su2_dim", version=0, topic="rep", term="d_r_su2_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark"])
d_r_hypercharge = _Node(vdr=VDR(-1, 3), key="rep_d_r_hypercharge_v0", canonical="rep_d_r_hypercharge", version=0, topic="rep", term="d_r_hypercharge", level=1, source="SM representation", unit="dimensionless", tags=["SM", "quark"])
d_r_type = _Node(key="rep_d_r_type_v0", canonical="rep_d_r_type", version=0, topic="rep", term="d_r_type", level=1, source="SM representation", unit="classification", classification="chiral", tags=["SM", "quark"])
d_r_db1 = _Node(vdr=VDR(2, 15), key="rep_d_r_db1_v0", canonical="rep_d_r_db1", version=0, topic="rep", term="d_r_db1", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])
d_r_db2 = _Node(vdr=VDR(0, 1), key="rep_d_r_db2_v0", canonical="rep_d_r_db2", version=0, topic="rep", term="d_r_db2", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])
d_r_db3 = _Node(vdr=VDR(1, 3), key="rep_d_r_db3_v0", canonical="rep_d_r_db3", version=0, topic="rep", term="d_r_db3", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "quark"])

# === L_L: left-handed lepton doublet (1, 2, -1/2) chiral ===

l_l_su3_dim = _Node(vdr=VDR(1, 1), key="rep_l_l_su3_dim_v0", canonical="rep_l_l_su3_dim", version=0, topic="rep", term="l_l_su3_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "lepton", "SU2"])
l_l_su2_dim = _Node(vdr=VDR(2, 1), key="rep_l_l_su2_dim_v0", canonical="rep_l_l_su2_dim", version=0, topic="rep", term="l_l_su2_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "lepton", "SU2"])
l_l_hypercharge = _Node(vdr=VDR(-1, 2), key="rep_l_l_hypercharge_v0", canonical="rep_l_l_hypercharge", version=0, topic="rep", term="l_l_hypercharge", level=1, source="SM representation", unit="dimensionless", tags=["SM", "lepton"])
l_l_type = _Node(key="rep_l_l_type_v0", canonical="rep_l_l_type", version=0, topic="rep", term="l_l_type", level=1, source="SM representation", unit="classification", classification="chiral", tags=["SM", "lepton"])
l_l_db1 = _Node(vdr=VDR(1, 5), key="rep_l_l_db1_v0", canonical="rep_l_l_db1", version=0, topic="rep", term="l_l_db1", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "lepton"])
l_l_db2 = _Node(vdr=VDR(1, 3), key="rep_l_l_db2_v0", canonical="rep_l_l_db2", version=0, topic="rep", term="l_l_db2", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "lepton"])
l_l_db3 = _Node(vdr=VDR(0, 1), key="rep_l_l_db3_v0", canonical="rep_l_l_db3", version=0, topic="rep", term="l_l_db3", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "lepton"])

# === e_R: right-handed electron singlet (1, 1, -1) chiral ===

e_r_su3_dim = _Node(vdr=VDR(1, 1), key="rep_e_r_su3_dim_v0", canonical="rep_e_r_su3_dim", version=0, topic="rep", term="e_r_su3_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "lepton"])
e_r_su2_dim = _Node(vdr=VDR(1, 1), key="rep_e_r_su2_dim_v0", canonical="rep_e_r_su2_dim", version=0, topic="rep", term="e_r_su2_dim", level=1, source="SM representation", unit="dimensionless", tags=["SM", "lepton"])
e_r_hypercharge = _Node(vdr=VDR(-1, 1), key="rep_e_r_hypercharge_v0", canonical="rep_e_r_hypercharge", version=0, topic="rep", term="e_r_hypercharge", level=1, source="SM representation", unit="dimensionless", tags=["SM", "lepton"])
e_r_type = _Node(key="rep_e_r_type_v0", canonical="rep_e_r_type", version=0, topic="rep", term="e_r_type", level=1, source="SM representation", unit="classification", classification="chiral", tags=["SM", "lepton"])
e_r_db1 = _Node(vdr=VDR(2, 5), key="rep_e_r_db1_v0", canonical="rep_e_r_db1", version=0, topic="rep", term="e_r_db1", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "lepton"])
e_r_db2 = _Node(vdr=VDR(0, 1), key="rep_e_r_db2_v0", canonical="rep_e_r_db2", version=0, topic="rep", term="e_r_db2", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "lepton"])
e_r_db3 = _Node(vdr=VDR(0, 1), key="rep_e_r_db3_v0", canonical="rep_e_r_db3", version=0, topic="rep", term="e_r_db3", level=1, source="Dynkin formula", unit="dimensionless", tags=["SM", "lepton"])

# === Higgs doublet (1, 2, 1/2) scalar ===

higgs_db1 = _Node(vdr=VDR(1, 10), key="rep_higgs_db1_v0", canonical="rep_higgs_db1", version=0, topic="rep", term="higgs_db1", level=1, source="Scalar Higgs beta shift", unit="dimensionless", notes="Higgs is scalar, not fermion.", tags=["SM", "scalar", "EW"])
higgs_db2 = _Node(vdr=VDR(1, 6), key="rep_higgs_db2_v0", canonical="rep_higgs_db2", version=0, topic="rep", term="higgs_db2", level=1, source="Scalar Higgs beta shift", unit="dimensionless", tags=["SM", "scalar", "EW"])
higgs_db3 = _Node(vdr=VDR(0, 1), key="rep_higgs_db3_v0", canonical="rep_higgs_db3", version=0, topic="rep", term="higgs_db3", level=1, source="Scalar Higgs beta shift", unit="dimensionless", tags=["SM", "scalar", "EW"])

# === Generation democracy sums (db1=db2=db3=4/3 per generation) ===

gen_democracy_db1_sum = _Node(vdr=VDR(4, 3), key="rep_sm_generation_democracy_db1_sum_v0", canonical="rep_sm_generation_democracy_db1_sum", version=0, topic="rep", term="sm_generation_democracy_db1_sum", level=1, source="Table 8 note: sum of db1 per generation", unit="dimensionless", notes="Q_L + u_R + d_R + L_L + e_R db1 sum per generation", tags=["SM", "generation_democracy"])
gen_democracy_db2_sum = _Node(vdr=VDR(4, 3), key="rep_sm_generation_democracy_db2_sum_v0", canonical="rep_sm_generation_democracy_db2_sum", version=0, topic="rep", term="sm_generation_democracy_db2_sum", level=1, source="Table 8 note: sum of db2 per generation", unit="dimensionless", tags=["SM", "generation_democracy"])
gen_democracy_db3_sum = _Node(vdr=VDR(4, 3), key="rep_sm_generation_democracy_db3_sum_v0", canonical="rep_sm_generation_democracy_db3_sum", version=0, topic="rep", term="sm_generation_democracy_db3_sum", level=1, source="Table 8 note: sum of db3 per generation", unit="dimensionless", tags=["SM", "generation_democracy"])

ALL = [
    q_l_su3_dim, q_l_su2_dim, q_l_hypercharge, q_l_type, q_l_db1, q_l_db2, q_l_db3,
    u_r_su3_dim, u_r_su2_dim, u_r_hypercharge, u_r_type, u_r_db1, u_r_db2, u_r_db3,
    d_r_su3_dim, d_r_su2_dim, d_r_hypercharge, d_r_type, d_r_db1, d_r_db2, d_r_db3,
    l_l_su3_dim, l_l_su2_dim, l_l_hypercharge, l_l_type, l_l_db1, l_l_db2, l_l_db3,
    e_r_su3_dim, e_r_su2_dim, e_r_hypercharge, e_r_type, e_r_db1, e_r_db2, e_r_db3,
    higgs_db1, higgs_db2, higgs_db3,
    gen_democracy_db1_sum, gen_democracy_db2_sum, gen_democracy_db3_sum,
]

