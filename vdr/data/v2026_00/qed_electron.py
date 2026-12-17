"""Electron g-2: measured value and all correction contributions."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

ae_electron_measured = _Node(
    vdr=parse_decimal("0.00115965218059"),
    key="qed_ae_electron_measured_v0", canonical="qed_ae_electron_measured",
    version=0, topic="qed", term="ae_electron_measured", level=2,
    source="Fan et al. 2023 (Harvard). PRL 130, 071801",
    unit="dimensionless", digits=15,
    uncertainty_vdr=parse_decimal("0.00000000000013"),
    tags=["QED", "g-2", "electron", "measured", "CODATA"],
    notes="a_e = (g-2)/2 for the electron. 0.11 ppb precision.",
)

ae_mass_dep_2loop = _Node(
    vdr=parse_decimal("0.000000000002721"),
    key="qed_ae_mass_dep_2loop_v0", canonical="qed_ae_mass_dep_2loop",
    version=0, topic="qed", term="ae_mass_dep_2loop", level=2,
    source="Kinoshita et al. Muon and tau VP insertions at 2-loop.",
    unit="dimensionless", digits=4,
    uncertainty_vdr=parse_decimal("0.000000000000001"),
    tags=["QED", "g-2", "mass_dependent", "muon", "tau", "measured"],
)

ae_mass_dep_3loop = _Node(
    vdr=parse_decimal("0.000000000000111"),
    key="qed_ae_mass_dep_3loop_v0", canonical="qed_ae_mass_dep_3loop",
    version=0, topic="qed", term="ae_mass_dep_3loop", level=2,
    source="Laporta, Passera. Muon/tau VP at 3-loop.",
    unit="dimensionless", digits=3,
    uncertainty_vdr=parse_decimal("0.000000000000001"),
    tags=["QED", "g-2", "mass_dependent", "3-loop", "measured"],
)

ae_mass_dep_4loop = _Node(
    vdr=parse_decimal("0.000000000000030"),
    key="qed_ae_mass_dep_4loop_v0", canonical="qed_ae_mass_dep_4loop",
    version=0, topic="qed", term="ae_mass_dep_4loop", level=2,
    source="Kinoshita, Nio. Estimated 4-loop mass-dependent.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.000000000000010"),
    tags=["QED", "g-2", "mass_dependent", "4-loop", "estimated"],
)

ae_hadronic_lo = _Node(
    vdr=parse_decimal("0.000000000001860"),
    key="qed_ae_hadronic_lo_v0", canonical="qed_ae_hadronic_lo",
    version=0, topic="qed", term="ae_hadronic_lo", level=2,
    source="Davier et al. / lattice QCD. Leading-order hadronic VP.",
    unit="dimensionless", digits=3,
    uncertainty_vdr=parse_decimal("0.000000000000010"),
    tags=["QED", "g-2", "hadronic", "VP", "leading_order", "measured"],
)

ae_hadronic_nlo = _Node(
    vdr=parse_decimal("-0.000000000000220"),
    key="qed_ae_hadronic_nlo_v0", canonical="qed_ae_hadronic_nlo",
    version=0, topic="qed", term="ae_hadronic_nlo", level=2,
    source="Kurz, Liu, Marquard, Steinhauser 2014. NLO hadronic VP.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.000000000000010"),
    tags=["QED", "g-2", "hadronic", "NLO", "measured"],
)

ae_hadronic_lbl = _Node(
    vdr=parse_decimal("0.000000000000340"),
    key="qed_ae_hadronic_lbl_v0", canonical="qed_ae_hadronic_lbl",
    version=0, topic="qed", term="ae_hadronic_lbl", level=2,
    source="Aoyama et al. Muon g-2 White Paper 2020. Hadronic LBL.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.000000000000020"),
    tags=["QED", "g-2", "hadronic", "light_by_light", "measured"],
)

ae_electroweak = _Node(
    vdr=parse_decimal("0.000000000000030"),
    key="qed_ae_electroweak_v0", canonical="qed_ae_electroweak",
    version=0, topic="qed", term="ae_electroweak", level=2,
    source="Czarnecki, Marciano, Vainshtein. EW W/Z loop correction.",
    unit="dimensionless", digits=2,
    uncertainty_vdr=parse_decimal("0.000000000000001"),
    tags=["QED", "g-2", "electroweak", "correction", "computed"],
)

ALL = [
    ae_electron_measured,
    ae_mass_dep_2loop, ae_mass_dep_3loop, ae_mass_dep_4loop,
    ae_hadronic_lo, ae_hadronic_nlo, ae_hadronic_lbl,
    ae_electroweak,
]

