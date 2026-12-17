"""Mathematical reference constants: polylogarithms, PSLQ config."""

from vdr.data._node import _Node
from vdr.data._parse import parse_decimal
from vdr.core import VDR

li4_half_ref = _Node(vdr=parse_decimal("0.51747906167389938633"), key="math_li4_half_ref_v0", canonical="math_li4_half_ref", version=0, topic="geom", term="li4_half_ref", level=0, source="Li_4(1/2) = polylogarithm of order 4 at 1/2.", unit="dimensionless", digits=20, tags=["geom", "polylog", "li4", "transcendental"])
li5_half_ref = _Node(vdr=parse_decimal("0.50840057924226870746"), key="math_li5_half_ref_v0", canonical="math_li5_half_ref", version=0, topic="geom", term="li5_half_ref", level=0, source="Li_5(1/2). a5 in standard notation.", unit="dimensionless", digits=20, tags=["geom", "polylog", "li5", "transcendental"])
li6_half_ref = _Node(vdr=parse_decimal("0.50409539780398855069"), key="math_li6_half_ref_v0", canonical="math_li6_half_ref", version=0, topic="geom", term="li6_half_ref", level=0, source="Li_6(1/2).", unit="dimensionless", digits=20, tags=["geom", "polylog", "li6", "transcendental"])
li7_half_ref = _Node(vdr=parse_decimal("0.50201456332470849850"), key="math_li7_half_ref_v0", canonical="math_li7_half_ref", version=0, topic="geom", term="li7_half_ref", level=0, source="Li_7(1/2).", unit="dimensionless", digits=20, tags=["geom", "polylog", "li7", "transcendental"])
sqrt2_ref = _Node(vdr=parse_decimal("1.4142135623730950488"), key="math_sqrt2_ref_v0", canonical="math_sqrt2_ref", version=0, topic="geom", term="sqrt2_ref", level=0, source="sqrt(2) to 20 digits.", unit="dimensionless", digits=20, tags=["geom", "sqrt2", "irrational"])

pslq_working_digits = _Node(vdr=VDR(1000, 1), key="pslq_working_digits_v0", canonical="pslq_working_digits", version=0, topic="pslq", term="working_digits", level=0, source="Configuration. Working precision for PSLQ scans.", unit="dimensionless", tags=["pslq", "config"])
pslq_max_coefficient = _Node(vdr=VDR(100000, 1), key="pslq_max_coefficient_v0", canonical="pslq_max_coefficient", version=0, topic="pslq", term="max_coefficient", level=0, source="Configuration. Maximum integer coefficient for PSLQ searches.", unit="dimensionless", tags=["pslq", "config"])

ALL = [li4_half_ref, li5_half_ref, li6_half_ref, li7_half_ref, sqrt2_ref, pslq_working_digits, pslq_max_coefficient]

