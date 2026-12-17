"""QED g-2 coefficients A1 through A5, analytical decompositions, and hadronic VP."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

# === A1: Schwinger (1-loop, exact) ===

a1_schwinger = _Node(
    vdr=VDR(1, 2),
    key="qed_a1_schwinger_v0", canonical="qed_a1_schwinger",
    version=0, topic="qed", term="a1_schwinger", level=1,
    source="Schwinger 1948. Exact. 1-loop QED coefficient.",
    unit="dimensionless",
    tags=["QED", "g-2", "coefficient", "exact", "1-loop"],
)

# === A2: Petermann (2-loop, analytical) ===

a2_petermann_analytical = _Node(
    vdr=None,
    key="qed_a2_petermann_analytical_v0",
    canonical="qed_a2_petermann_analytical",
    version=0, topic="qed", term="a2_petermann_analytical", level=1,
    source="Petermann 1957, Sommerfield 1957. Exact analytical form.",
    unit="dimensionless",
    classification="197/144 + pi^2/12 + 3*zeta(3)/4 - pi^2*ln(2)/2",
    tags=["QED", "g-2", "coefficient", "exact", "analytical", "2-loop"],
    notes="Evaluates to -0.328478965579... Uses Q335 constants.",
)

a2_rational_term = _Node(
    vdr=VDR(197, 144),
    key="qed_a2_rational_term_v0", canonical="qed_a2_rational_term",
    version=0, topic="qed", term="a2_rational_term", level=1,
    source="Petermann 1957. Rational part of A2.",
    unit="dimensionless",
    tags=["QED", "g-2", "2-loop", "rational"],
)

a2_pi2_coeff = _Node(
    vdr=VDR(1, 12),
    key="qed_a2_pi2_coeff_v0", canonical="qed_a2_pi2_coeff",
    version=0, topic="qed", term="a2_pi2_coeff", level=1,
    source="Petermann 1957. Coefficient of pi^2 in A2.",
    unit="dimensionless",
    tags=["QED", "g-2", "2-loop", "rational"],
)

a2_zeta3_coeff = _Node(
    vdr=VDR(3, 4),
    key="qed_a2_zeta3_coeff_v0", canonical="qed_a2_zeta3_coeff",
    version=0, topic="qed", term="a2_zeta3_coeff", level=1,
    source="Petermann 1957. Coefficient of zeta(3) in A2.",
    unit="dimensionless",
    tags=["QED", "g-2", "2-loop", "rational"],
)

a2_pi2ln2_coeff = _Node(
    vdr=VDR(-1, 2),
    key="qed_a2_pi2ln2_coeff_v0", canonical="qed_a2_pi2ln2_coeff",
    version=0, topic="qed", term="a2_pi2ln2_coeff", level=1,
    source="Petermann 1957. Coefficient of pi^2*ln(2) in A2.",
    unit="dimensionless",
    tags=["QED", "g-2", "2-loop", "rational"],
)

# === A3: Laporta-Remiddi (3-loop, analytical) ===

a3_laporta_remiddi_analytical = _Node(
    vdr=None,
    key="qed_a3_laporta_remiddi_analytical_v0",
    canonical="qed_a3_laporta_remiddi_analytical",
    version=0, topic="qed", term="a3_laporta_remiddi_analytical", level=1,
    source="Laporta & Remiddi 1996. Exact analytical form.",
    unit="dimensionless",
    classification="(83/72)*pi^2*zeta(3) - (215/24)*zeta(5) + (100/3)*(Li4(1/2) + ln(2)^4/24 - pi^2*ln(2)^2/24) - (239/2160)*pi^4 + (139/18)*zeta(3) - (298/9)*pi^2*ln(2) + (17101/810)*pi^2 + 28259/5184",
    tags=["QED", "g-2", "coefficient", "exact", "analytical", "3-loop"],
    notes="Evaluates to +1.181241456587... Denominators have prime factors {2,3,5} only.",
)

a3_pi2z3_coeff = _Node(
    vdr=VDR(83, 72),
    key="qed_a3_pi2z3_coeff_v0", canonical="qed_a3_pi2z3_coeff",
    version=0, topic="qed", term="a3_pi2z3_coeff", level=1,
    source="Laporta & Remiddi 1996. Coefficient of pi^2*zeta(3) in A3.",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

a3_z5_coeff = _Node(
    vdr=VDR(-215, 24),
    key="qed_a3_z5_coeff_v0", canonical="qed_a3_z5_coeff",
    version=0, topic="qed", term="a3_z5_coeff", level=1,
    source="Laporta & Remiddi 1996. Coefficient of zeta(5) in A3.",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

a3_li4_coeff = _Node(
    vdr=VDR(100, 3),
    key="qed_a3_li4_coeff_v0", canonical="qed_a3_li4_coeff",
    version=0, topic="qed", term="a3_li4_coeff", level=1,
    source="Laporta & Remiddi 1996. Coefficient of [Li4(1/2) + ln2^4/24 - pi^2*ln2^2/24].",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

a3_pi4_coeff = _Node(
    vdr=VDR(-239, 2160),
    key="qed_a3_pi4_coeff_v0", canonical="qed_a3_pi4_coeff",
    version=0, topic="qed", term="a3_pi4_coeff", level=1,
    source="Laporta & Remiddi 1996. Coefficient of pi^4 in A3.",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

a3_z3_coeff = _Node(
    vdr=VDR(139, 18),
    key="qed_a3_z3_coeff_v0", canonical="qed_a3_z3_coeff",
    version=0, topic="qed", term="a3_z3_coeff", level=1,
    source="Laporta & Remiddi 1996. Coefficient of zeta(3) in A3.",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

a3_pi2ln2_coeff = _Node(
    vdr=VDR(-298, 9),
    key="qed_a3_pi2ln2_coeff_v0", canonical="qed_a3_pi2ln2_coeff",
    version=0, topic="qed", term="a3_pi2ln2_coeff", level=1,
    source="Laporta & Remiddi 1996. Coefficient of pi^2*ln(2) in A3.",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

a3_pi2_coeff = _Node(
    vdr=VDR(17101, 810),
    key="qed_a3_pi2_coeff_v0", canonical="qed_a3_pi2_coeff",
    version=0, topic="qed", term="a3_pi2_coeff", level=1,
    source="Laporta & Remiddi 1996. Coefficient of pi^2 in A3.",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

a3_rational_term = _Node(
    vdr=VDR(28259, 5184),
    key="qed_a3_rational_term_v0", canonical="qed_a3_rational_term",
    version=0, topic="qed", term="a3_rational_term", level=1,
    source="Laporta & Remiddi 1996. Rational constant in A3.",
    unit="dimensionless",
    tags=["QED", "g-2", "3-loop", "rational"],
)

# === A4: Laporta (4-loop, numerical) ===

a4_laporta = _Node(
    vdr=parse_decimal("-1.912245764926445574152647167440"),
    key="qed_a4_laporta_v0", canonical="qed_a4_laporta",
    version=0, topic="qed", term="a4_laporta", level=1,
    source="Laporta 2017. Numerical, 1100 digits available. 4-loop.",
    unit="dimensionless", digits=30,
    tags=["QED", "g-2", "coefficient", "numerical", "4-loop"],
    notes="Six master integrals not yet analytically decomposed.",
)

# === A5: 5-loop (two competing values) ===

a5_volkov = _Node(
    vdr=parse_decimal("5.891"),
    key="qed_a5_volkov_v0", canonical="qed_a5_volkov",
    version=0, topic="qed", term="a5_volkov", level=1,
    source="Volkov 2024. 5-loop QED coefficient A5.",
    unit="dimensionless", digits=4,
    tags=["QED", "g-2", "coefficient", "numerical", "5-loop"],
    notes="5-sigma tension with AHKN 2018 value of 6.678. Resolution pending.",
)

a5_ahkn = _Node(
    vdr=parse_decimal("6.678"),
    key="qed_a5_ahkn_v0", canonical="qed_a5_ahkn",
    version=0, topic="qed", term="a5_ahkn", level=1,
    source="Aoyama, Hayakawa, Kinoshita, Nio 2018. 5-loop.",
    unit="dimensionless", digits=4,
    tags=["QED", "g-2", "coefficient", "numerical", "5-loop"],
    notes="5-sigma tension with Volkov 2024 value of 5.891. Both stored.",
)

# === Hadronic VP delta ===

hadronic_vp_delta = _Node(
    vdr=VDR(220393, 50000),
    key="qed_hadronic_vp_delta_v0", canonical="qed_hadronic_vp_delta",
    version=0, topic="qed", term="hadronic_vp_delta", level=2,
    source="Davier et al. / lattice QCD. Hadronic VP contribution.",
    unit="dimensionless",
    uncertainty_vdr=parse_decimal("0.010"),
    tags=["hadronic", "VP", "confinement", "measured"],
    notes="The confinement wall (PHYS-6). Limits alpha(M_Z) precision to +/-73 ppm.",
)

ALL = [
    a1_schwinger,
    a2_petermann_analytical, a2_rational_term,
    a2_pi2_coeff, a2_zeta3_coeff, a2_pi2ln2_coeff,
    a3_laporta_remiddi_analytical,
    a3_pi2z3_coeff, a3_z5_coeff, a3_li4_coeff, a3_pi4_coeff,
    a3_z3_coeff, a3_pi2ln2_coeff, a3_pi2_coeff, a3_rational_term,
    a4_laporta, a5_volkov, a5_ahkn, hadronic_vp_delta,
]

