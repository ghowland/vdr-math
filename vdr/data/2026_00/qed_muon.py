"""Muon g-2: measured value and all correction contributions."""

from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

amu_measured = _Node(
    vdr=parse_decimal("0.00116592059"),
    key="qed_amu_measured_v0", canonical="qed_amu_measured",
    version=0, topic="qed", term="amu_measured", level=2,
    source="Fermilab 2023 + BNL combined.",
    unit="dimensionless", digits=9,
    uncertainty_vdr=parse_decimal("0.00000000022"),
    tags=["QED", "g-2", "muon", "measured", "Fermilab"],
    notes="World average muon g-2. 0.19 ppm precision.",
)

amu_measured_unc = _Node(
    vdr=parse_decimal("0.00000000022"),
    key="qed_amu_measured_unc_v0", canonical="qed_amu_measured_unc",
    version=0, topic="qed", term="amu_measured_unc", level=2,
    source="Fermilab 2023 + BNL combined. 22 x 10^-11.",
    unit="dimensionless", digits=2,
    tags=["QED", "g-2", "muon", "uncertainty", "Fermilab"],
)

amu_qed_published = _Node(
    vdr=parse_decimal("0.00116584718900"),
    key="qed_amu_qed_published_v0", canonical="qed_amu_qed_published",
    version=0, topic="qed", term="amu_qed_published", level=1,
    source="Aoyama et al. 2020 White Paper. QED through 5-loop.",
    unit="dimensionless", digits=12,
    tags=["QED", "g-2", "muon", "theoretical"],
)

amu_hadronic_lo = _Node(
    vdr=parse_decimal("0.00000006931"),
    key="qed_amu_hadronic_lo_v0", canonical="qed_amu_hadronic_lo",
    version=0, topic="qed", term="amu_hadronic_lo", level=2,
    source="Muon g-2 WP 2020 / lattice QCD. Leading-order HVP.",
    unit="dimensionless", digits=4,
    uncertainty_vdr=parse_decimal("0.00000000040"),
    tags=["QED", "g-2", "muon", "hadronic", "VP", "measured"],
    notes="CMD-3 tension. Lattice converging toward ~7100.",
)

amu_hadronic_lo_unc = _Node(
    vdr=parse_decimal("0.00000000040"),
    key="qed_amu_hadronic_lo_unc_v0", canonical="qed_amu_hadronic_lo_unc",
    version=0, topic="qed", term="amu_hadronic_lo_unc", level=2,
    source="WP 2020. 40 x 10^-11.",
    unit="dimensionless", digits=2,
    tags=["QED", "g-2", "muon", "hadronic", "uncertainty"],
)

amu_hadronic_nlo = _Node(
    vdr=parse_decimal("-0.00000000983"),
    key="qed_amu_hadronic_nlo_v0", canonical="qed_amu_hadronic_nlo",
    version=0, topic="qed", term="amu_hadronic_nlo", level=2,
    source="Kurz et al. / Laporta NLO HVP. -98.3(9) x 10^-11.",
    unit="dimensionless", digits=3,
    uncertainty_vdr=parse_decimal("0.00000000009"),
    tags=["QED", "g-2", "muon", "hadronic", "NLO"],
)

amu_hadronic_lbl = _Node(
    vdr=parse_decimal("0.00000000920"),
    key="qed_amu_hadronic_lbl_v0", canonical="qed_amu_hadronic_lbl",
    version=0, topic="qed", term="amu_hadronic_lbl", level=2,
    source="WP 2020. Hadronic light-by-light. 92(18) x 10^-11.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.00000000180"),
    tags=["QED", "g-2", "muon", "hadronic", "light_by_light"],
)

amu_hadronic_lbl_unc = _Node(
    vdr=parse_decimal("0.00000000018"),
    key="qed_amu_hadronic_lbl_unc_v0", canonical="qed_amu_hadronic_lbl_unc",
    version=0, topic="qed", term="amu_hadronic_lbl_unc", level=2,
    source="WP 2020. 18 x 10^-11.",
    unit="dimensionless", digits=2,
    tags=["QED", "g-2", "muon", "hadronic", "light_by_light", "uncertainty"],
)

amu_ew = _Node(
    vdr=parse_decimal("0.00000000154"),
    key="qed_amu_ew_v0", canonical="qed_amu_ew",
    version=0, topic="qed", term="amu_ew", level=1,
    source="Czarnecki, Gnendiger, Marciano 2020. 153.6(1.0) x 10^-11.",
    unit="dimensionless", digits=3,
    tags=["QED", "g-2", "muon", "electroweak", "computed"],
)

ALL = [
    amu_measured, amu_measured_unc, amu_qed_published,
    amu_hadronic_lo, amu_hadronic_lo_unc,
    amu_hadronic_nlo, amu_hadronic_lbl, amu_hadronic_lbl_unc,
    amu_ew,
]

