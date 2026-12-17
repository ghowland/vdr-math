"""Named structural integers from beta function algebra."""

from vdr.core import VDR
from vdr.data._node import _Node

yang_mills_eleven = _Node(
    vdr=VDR(11, 1),
    key="integer_yang_mills_eleven_v0", canonical="integer_yang_mills_eleven",
    version=0, topic="integer", term="yang_mills_eleven", level=1,
    source="Table 16 / phys24_lib.py", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_yang_mills_eleven_v0"},
)

b2_modified_numerator_abs = _Node(
    vdr=VDR(13, 1),
    key="integer_b2_modified_numerator_abs_v0",
    canonical="integer_b2_modified_numerator_abs",
    version=0, topic="integer", term="b2_modified_numerator_abs", level=1,
    source="Table 16 / |numerator of b2_mod = -13/6|", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_b2_modified_numerator_abs_v0"},
)

b2_sm_numerator_abs = _Node(
    vdr=VDR(19, 1),
    key="integer_b2_sm_numerator_abs_v0",
    canonical="integer_b2_sm_numerator_abs",
    version=0, topic="integer", term="b2_sm_numerator_abs", level=1,
    source="Table 16 / |numerator of b2_SM = -19/6|", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_b2_sm_numerator_abs_v0"},
)

b3_modified_times_three_abs = _Node(
    vdr=VDR(20, 1),
    key="integer_b3_modified_times_three_abs_v0",
    canonical="integer_b3_modified_times_three_abs",
    version=0, topic="integer", term="b3_modified_times_three_abs", level=1,
    source="Table 16 / |3 * b3_mod| = |3 * -20/3|", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_b3_modified_times_three_abs_v0"},
)

two_times_yang_mills = _Node(
    vdr=VDR(22, 1),
    key="integer_two_times_yang_mills_v0",
    canonical="integer_two_times_yang_mills",
    version=0, topic="integer", term="two_times_yang_mills", level=1,
    source="Table 16 / 2 * 11", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_two_times_yang_mills_v0"},
)

cabibbo_doublet_gap_numerator = _Node(
    vdr=VDR(38, 1),
    key="integer_cabibbo_doublet_gap_numerator_v0",
    canonical="integer_cabibbo_doublet_gap_numerator",
    version=0, topic="integer", term="cabibbo_doublet_gap_numerator", level=1,
    source="Table 16 / numerator of 38/27", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_cabibbo_doublet_gap_numerator_v0"},
)

cabibbo_doublet_gap_denominator = _Node(
    vdr=VDR(27, 1),
    key="integer_cabibbo_doublet_gap_denominator_v0",
    canonical="integer_cabibbo_doublet_gap_denominator",
    version=0, topic="integer", term="cabibbo_doublet_gap_denominator", level=1,
    source="Table 16 / denominator of 38/27", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_cabibbo_doublet_gap_denominator_v0"},
)

four_times_yang_mills = _Node(
    vdr=VDR(44, 1),
    key="integer_four_times_yang_mills_v0",
    canonical="integer_four_times_yang_mills",
    version=0, topic="integer", term="four_times_yang_mills", level=1,
    source="Table 16 / 4 * 11", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_four_times_yang_mills_v0"},
)

sm_gap_denominator = _Node(
    vdr=VDR(115, 1),
    key="integer_sm_gap_denominator_v0",
    canonical="integer_sm_gap_denominator",
    version=0, topic="integer", term="sm_gap_denominator", level=1,
    source="Table 16 / denominator of 218/115", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_sm_gap_denominator_v0"},
)

b2_modified_numerator_square = _Node(
    vdr=VDR(169, 1),
    key="integer_b2_modified_numerator_square_v0",
    canonical="integer_b2_modified_numerator_square",
    version=0, topic="integer", term="b2_modified_numerator_square", level=1,
    source="Table 16 / 13^2", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_b2_modified_numerator_square_v0"},
)

sm_gap_numerator = _Node(
    vdr=VDR(218, 1),
    key="integer_sm_gap_numerator_v0",
    canonical="integer_sm_gap_numerator",
    version=0, topic="integer", term="sm_gap_numerator", level=1,
    source="Table 16 / numerator of 218/115", unit="dimensionless",
    tags=["Level1", "exact"],
    legacy_refs={"data5": "integer_sm_gap_numerator_v0"},
)

ALL = [
    yang_mills_eleven, b2_modified_numerator_abs, b2_sm_numerator_abs,
    b3_modified_times_three_abs, two_times_yang_mills,
    cabibbo_doublet_gap_numerator, cabibbo_doublet_gap_denominator,
    four_times_yang_mills, sm_gap_denominator,
    b2_modified_numerator_square, sm_gap_numerator,
]

