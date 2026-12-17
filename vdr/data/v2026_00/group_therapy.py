"""SU(N) group theory constants: Casimirs, Dynkin indices, normalizations."""

from vdr.core import VDR
from vdr.data._node import _Node

c2_adj_su3 = _Node(
    vdr=VDR(3, 1),
    key="group_c2_adj_su3_v0", canonical="group_c2_adj_su3",
    version=0, topic="group", term="c2_adj_su3", level=1,
    source="C2(adj SU(3)) = N for SU(N)", unit="dimensionless",
)

c2_adj_su2 = _Node(
    vdr=VDR(2, 1),
    key="group_c2_adj_su2_v0", canonical="group_c2_adj_su2",
    version=0, topic="group", term="c2_adj_su2", level=1,
    source="C2(adj SU(2)) = N for SU(N)", unit="dimensionless",
)

c2_fund_su3 = _Node(
    vdr=VDR(4, 3),
    key="group_c2_fund_su3_v0", canonical="group_c2_fund_su3",
    version=0, topic="group", term="c2_fund_su3", level=1,
    source="C2(fund SU(3)) = (N^2-1)/(2N)", unit="dimensionless",
)

c2_fund_su2 = _Node(
    vdr=VDR(3, 4),
    key="group_c2_fund_su2_v0", canonical="group_c2_fund_su2",
    version=0, topic="group", term="c2_fund_su2", level=1,
    source="C2(fund SU(2)) = (N^2-1)/(2N)", unit="dimensionless",
)

s2_fundamental = _Node(
    vdr=VDR(1, 2),
    key="group_s2_fundamental_v0", canonical="group_s2_fundamental",
    version=0, topic="group", term="s2_fundamental", level=1,
    source="S2(fund) = 1/2 for any SU(N)", unit="dimensionless",
)

k1_gut_normalization = _Node(
    vdr=VDR(3, 5),
    key="group_k1_gut_normalization_v0", canonical="group_k1_gut_normalization",
    version=0, topic="group", term="k1_gut_normalization", level=1,
    source="SU(5) U(1) normalization", unit="dimensionless",
)

k1_gut_inverse = _Node(
    vdr=VDR(5, 3),
    key="group_k1_gut_inverse_v0", canonical="group_k1_gut_inverse",
    version=0, topic="group", term="k1_gut_inverse", level=1,
    source="1/k1 = 5/3 from SU(5) embedding", unit="dimensionless",
    tags=["Level1", "group_theory"],
)

gauge_coeff_yang_mills = _Node(
    vdr=VDR(-11, 3),
    key="group_gauge_coeff_yang_mills_v0", canonical="group_gauge_coeff_yang_mills",
    version=0, topic="group", term="gauge_coeff_yang_mills", level=1,
    source="One-loop gauge self-coupling -(11/3)*C2(adj)", unit="dimensionless",
)

sm_generation_count = _Node(
    vdr=VDR(3, 1),
    key="group_sm_generation_count_v0", canonical="group_sm_generation_count",
    version=0, topic="group", term="sm_generation_count", level=1,
    source="Number of SM generations", unit="dimensionless",
)

per_gen_db = _Node(
    vdr=VDR(4, 3),
    key="group_per_gen_db_v0", canonical="group_per_gen_db",
    version=0, topic="group", term="per_gen_db", level=1,
    source="Per-generation beta shift (same for all three groups)",
    unit="dimensionless",
    notes="Generation democracy: db1=db2=db3=4/3 per gen",
)

casimir_gap = _Node(
    vdr=VDR(2, 1),
    key="group_casimir_gap_v0", canonical="group_casimir_gap",
    version=0, topic="group", term="casimir_gap", level=1,
    source="C2(adj SU(3))/C2(adj SU(2))", unit="dimensionless",
    legacy_refs={"phys24": "casimir_gap"},
)

ALL = [
    c2_adj_su3, c2_adj_su2, c2_fund_su3, c2_fund_su2,
    s2_fundamental, k1_gut_normalization, k1_gut_inverse,
    gauge_coeff_yang_mills, sm_generation_count, per_gen_db, casimir_gap,
]

