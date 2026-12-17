"""L1/L2/Linf metric circumferences and beta conversion factor."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

l1_circumference_unit_circle = _Node(
    vdr=VDR(8, 1),
    key="metric_l1_circumference_unit_circle_v0",
    canonical="metric_l1_circumference_unit_circle",
    version=0, topic="metric", term="l1_circumference_unit_circle", level=0,
    source="Theorem. Integral of (|sin t| + |cos t|) from 0 to 2*pi = 8.",
    unit="dimensionless",
    tags=["metric", "L1", "circumference", "theorem"],
)

l2_circumference_unit_circle = _Node(
    vdr=parse_decimal("6.283185307179586"),
    key="metric_l2_circumference_unit_circle_v0",
    canonical="metric_l2_circumference_unit_circle",
    version=0, topic="metric", term="l2_circumference_unit_circle", level=0,
    source="2*pi. L2 circumference of the unit circle.",
    unit="dimensionless", digits=16,
    tags=["metric", "L2", "circumference", "definition"],
)

beta_l2_over_l1 = _Node(
    vdr=parse_decimal("0.7853981633974483"),
    key="metric_beta_l2_over_l1_v0",
    canonical="metric_beta_l2_over_l1",
    version=0, topic="metric", term="beta_l2_over_l1", level=0,
    source="pi/4. Ratio of L2 to L1 circumference.",
    unit="dimensionless", digits=16,
    tags=["metric", "beta", "L1", "L2", "conversion"],
    notes="beta = pi/4 = 2*pi/8.",
)

l1_quadrant_integral = _Node(
    vdr=VDR(2, 1),
    key="metric_l1_quadrant_integral_v0",
    canonical="metric_l1_quadrant_integral",
    version=0, topic="metric", term="l1_quadrant_integral", level=0,
    source="Integral of (sin t + cos t) from 0 to pi/2 = 2.",
    unit="dimensionless",
    tags=["metric", "L1", "quadrant", "theorem"],
)

lp_circumference_p_inf = _Node(
    vdr=parse_decimal("5.656854249492381"),
    key="metric_lp_circumference_p_inf_v0",
    canonical="metric_lp_circumference_p_inf",
    version=0, topic="metric", term="lp_circumference_p_inf", level=0,
    source="4*sqrt(2). L_infinity circumference of the unit circle.",
    unit="dimensionless", digits=16,
    tags=["metric", "Linf", "circumference", "theorem"],
)

beta_p_inf = _Node(
    vdr=parse_decimal("1.1107207345395915"),
    key="metric_beta_p_inf_v0",
    canonical="metric_beta_p_inf",
    version=0, topic="metric", term="beta_p_inf", level=0,
    source="pi*sqrt(2)/4. beta(infinity) = L2/L_inf circumference ratio.",
    unit="dimensionless", digits=16,
    tags=["metric", "beta", "Linf", "theorem"],
)

ALL = [
    l1_circumference_unit_circle, l2_circumference_unit_circle,
    beta_l2_over_l1, l1_quadrant_integral,
    lp_circumference_p_inf, beta_p_inf,
]

