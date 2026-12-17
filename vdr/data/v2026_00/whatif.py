"""What-if VL candidates tested for gauge coupling unification.

Five vector-like fermion representations were tested. Each stores
its SU(3) x SU(2) x U(1) quantum numbers and one-loop beta shifts.
The Cabibbo Doublet (3, 2, 1/6) is the winning candidate.
"""

from vdr.core import VDR
from vdr.data._node import _Node

# === Winner: Cabibbo Doublet (3, 2, 1/6) ===

whatif_cd_su3 = _Node(vdr=VDR(3, 1), key="rep_whatif_su3_dim_v0", canonical="rep_whatif_su3_dim", version=0, topic="rep", term="whatif_su3_dim", level=1, source="whatif_scan", unit="dimensionless", tags=["CD", "whatif"])
whatif_cd_su2 = _Node(vdr=VDR(2, 1), key="rep_whatif_su2_dim_v0", canonical="rep_whatif_su2_dim", version=0, topic="rep", term="whatif_su2_dim", level=1, source="whatif_scan", unit="dimensionless", tags=["CD", "whatif"])
whatif_cd_y = _Node(vdr=VDR(1, 6), key="rep_whatif_y_v0", canonical="rep_whatif_y", version=0, topic="rep", term="whatif_y", level=1, source="whatif_scan", unit="dimensionless", tags=["CD", "whatif"])

# === Candidate 7: VL lepton doublet (1, 2, -1/2) ===

whatif_lepton_doublet_db1 = _Node(vdr=VDR(1, 5), key="rep_whatif_vl_lepton_doublet_db1_v0", canonical="rep_whatif_vl_lepton_doublet_db1", version=0, topic="rep", term="whatif_vl_lepton_doublet_db1", level=1, source="candidate 7: VL (1,2,-1/2). db1=(2/5)*1*2*(1/4)=1/5", unit="dimensionless", tags=["whatif", "lepton_doublet"])
whatif_lepton_doublet_db2 = _Node(vdr=VDR(1, 3), key="rep_whatif_vl_lepton_doublet_db2_v0", canonical="rep_whatif_vl_lepton_doublet_db2", version=0, topic="rep", term="whatif_vl_lepton_doublet_db2", level=1, source="candidate 7: VL (1,2,-1/2). db2=(2/3)*1*(1/2)=1/3", unit="dimensionless", tags=["whatif", "lepton_doublet"])
whatif_lepton_doublet_db3 = _Node(vdr=VDR(0, 1), key="rep_whatif_vl_lepton_doublet_db3_v0", canonical="rep_whatif_vl_lepton_doublet_db3", version=0, topic="rep", term="whatif_vl_lepton_doublet_db3", level=1, source="candidate 7: VL (1,2,-1/2). db3=0 (SU(3) singlet)", unit="dimensionless", tags=["whatif", "lepton_doublet"])

# === Candidate 12: VL singlet electron (1, 1, -1) ===

whatif_singlet_e_db1 = _Node(vdr=VDR(2, 5), key="rep_whatif_vl_singlet_e_db1_v0", canonical="rep_whatif_vl_singlet_e_db1", version=0, topic="rep", term="whatif_vl_singlet_e_db1", level=1, source="candidate 12: VL (1,1,-1). db1=(2/5)*1*1*1=2/5", unit="dimensionless", tags=["whatif", "singlet_e"])
whatif_singlet_e_db2 = _Node(vdr=VDR(0, 1), key="rep_whatif_vl_singlet_e_db2_v0", canonical="rep_whatif_vl_singlet_e_db2", version=0, topic="rep", term="whatif_vl_singlet_e_db2", level=1, source="candidate 12: VL (1,1,-1). db2=0", unit="dimensionless", tags=["whatif", "singlet_e"])
whatif_singlet_e_db3 = _Node(vdr=VDR(0, 1), key="rep_whatif_vl_singlet_e_db3_v0", canonical="rep_whatif_vl_singlet_e_db3", version=0, topic="rep", term="whatif_vl_singlet_e_db3", level=1, source="candidate 12: VL (1,1,-1). db3=0", unit="dimensionless", tags=["whatif", "singlet_e"])

# === Candidate 13: VL d-singlet (3, 1, -1/3) ===

whatif_d_singlet_db1 = _Node(vdr=VDR(2, 15), key="rep_whatif_vl_d_singlet_db1_v0", canonical="rep_whatif_vl_d_singlet_db1", version=0, topic="rep", term="whatif_vl_d_singlet_db1", level=1, source="candidate 13: VL (3,1,-1/3). db1=(2/5)*3*1*(1/9)=2/15", unit="dimensionless", tags=["whatif", "d_singlet"])
whatif_d_singlet_db2 = _Node(vdr=VDR(0, 1), key="rep_whatif_vl_d_singlet_db2_v0", canonical="rep_whatif_vl_d_singlet_db2", version=0, topic="rep", term="whatif_vl_d_singlet_db2", level=1, source="candidate 13: VL (3,1,-1/3). db2=0", unit="dimensionless", tags=["whatif", "d_singlet"])
whatif_d_singlet_db3 = _Node(vdr=VDR(1, 6), key="rep_whatif_vl_d_singlet_db3_v0", canonical="rep_whatif_vl_d_singlet_db3", version=0, topic="rep", term="whatif_vl_d_singlet_db3", level=1, source="candidate 13: VL (3,1,-1/3). db3=(1/3)*1*(1/2)=1/6", unit="dimensionless", tags=["whatif", "d_singlet"])

# === Candidate 15: VL u-singlet (3, 1, 2/3) ===

whatif_u_singlet_db1 = _Node(vdr=VDR(8, 15), key="rep_whatif_vl_u_singlet_db1_v0", canonical="rep_whatif_vl_u_singlet_db1", version=0, topic="rep", term="whatif_vl_u_singlet_db1", level=1, source="candidate 15: VL (3,1,2/3). db1=(2/5)*3*1*(4/9)=8/15", unit="dimensionless", tags=["whatif", "u_singlet"])
whatif_u_singlet_db2 = _Node(vdr=VDR(0, 1), key="rep_whatif_vl_u_singlet_db2_v0", canonical="rep_whatif_vl_u_singlet_db2", version=0, topic="rep", term="whatif_vl_u_singlet_db2", level=1, source="candidate 15: VL (3,1,2/3). db2=0", unit="dimensionless", tags=["whatif", "u_singlet"])
whatif_u_singlet_db3 = _Node(vdr=VDR(1, 6), key="rep_whatif_vl_u_singlet_db3_v0", canonical="rep_whatif_vl_u_singlet_db3", version=0, topic="rep", term="whatif_vl_u_singlet_db3", level=1, source="candidate 15: VL (3,1,2/3). db3=(1/3)*1*(1/2)=1/6", unit="dimensionless", tags=["whatif", "u_singlet"])

ALL = [
    whatif_cd_su3, whatif_cd_su2, whatif_cd_y,
    whatif_lepton_doublet_db1, whatif_lepton_doublet_db2, whatif_lepton_doublet_db3,
    whatif_singlet_e_db1, whatif_singlet_e_db2, whatif_singlet_e_db3,
    whatif_d_singlet_db1, whatif_d_singlet_db2, whatif_d_singlet_db3,
    whatif_u_singlet_db1, whatif_u_singlet_db2, whatif_u_singlet_db3,
]

