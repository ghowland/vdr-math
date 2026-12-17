"""SI 2019 defining constants and derived exact values."""

from vdr.core import VDR
from vdr.data._node import _Node

speed_of_light = _Node(
    vdr=VDR(299792458, 1),
    key="si_speed_of_light_v0",
    canonical="si_speed_of_light",
    version=0, topic="si", term="speed_of_light", level=0,
    source="SI 2019 (exact)", unit="m/s", digits=9,
    tags=["SI", "exact"],
    legacy_refs={"data4": "A1", "phys24": "c"},
)

planck_constant = _Node(
    vdr=VDR(132521403, 200000000000000000000000000000000000000000),
    key="si_planck_constant_v0",
    canonical="si_planck_constant",
    version=0, topic="si", term="planck_constant", level=0,
    source="SI 2019 (exact)", unit="J*s", digits=9,
    tags=["SI", "exact"],
    legacy_refs={"data4": "A2", "phys24": "h_planck"},
)

elementary_charge = _Node(
    vdr=VDR(801088317, 5000000000000000000000000000),
    key="si_elementary_charge_v0",
    canonical="si_elementary_charge",
    version=0, topic="si", term="elementary_charge", level=0,
    source="SI 2019 (exact)", unit="C", digits=10,
    tags=["SI", "exact"],
    legacy_refs={"data4": "A3", "phys24": "e_charge"},
)

boltzmann_constant = _Node(
    vdr=VDR(1380649, 100000000000000000000000000000),
    key="si_boltzmann_constant_v0",
    canonical="si_boltzmann_constant",
    version=0, topic="si", term="boltzmann_constant", level=0,
    source="SI 2019 (exact)", unit="J/K", digits=7,
    tags=["SI", "exact"],
    legacy_refs={"data4": "A4", "phys24": "k_B"},
)

avogadro_number = _Node(
    vdr=VDR(602214076000000000000000, 1),
    key="si_avogadro_number_v0",
    canonical="si_avogadro_number",
    version=0, topic="si", term="avogadro_number", level=0,
    source="SI 2019 (exact)", unit="mol^-1", digits=9,
    tags=["SI", "exact"],
    legacy_refs={"data4": "A5", "phys24": "N_A"},
)

cesium_hyperfine = _Node(
    vdr=VDR(9192631770, 1),
    key="si_cesium_hyperfine_v0",
    canonical="si_cesium_hyperfine",
    version=0, topic="si", term="cesium_hyperfine", level=0,
    source="SI 2019 (exact)", unit="Hz", digits=10,
    tags=["SI", "exact"],
    legacy_refs={"data4": "A6", "phys24": "dv_Cs"},
)

luminous_efficacy = _Node(
    vdr=VDR(683, 1),
    key="si_luminous_efficacy_v0",
    canonical="si_luminous_efficacy",
    version=0, topic="si", term="luminous_efficacy", level=0,
    source="SI 2019 (exact)", unit="lm/W", digits=3,
    tags=["SI", "exact"],
    legacy_refs={"data4": "A7", "phys24": "K_cd"},
)

reduced_planck_constant = _Node(
    vdr=VDR(
        527247784268204869992721596205686781758008880349152705552462841510728621175001852079731631980544,
        4999638483086354222264767418965699703100468284954986684566070455574775650107715562060103110159963178239195258356630802154541015625,
    ),
    key="si_reduced_planck_constant_v0",
    canonical="si_reduced_planck_constant",
    version=0, topic="si", term="reduced_planck_constant", level=0,
    source="h/(2*pi_f)", unit="J*s",
    tags=["SI", "exact"],
    legacy_refs={"phys24": "hbar"},
)

hbar_c_mev_fm = _Node(
    vdr=VDR(1973269804, 10000000),
    key="si_hbar_c_mev_fm_v0",
    canonical="si_hbar_c_mev_fm",
    version=0, topic="si", term="hbar_c_mev_fm", level=0,
    source="CODATA 2018. hbar*c = 197.3269804 MeV*fm.",
    unit="MeV*fm",
    tags=["SI", "conversion", "exact"],
)

seconds_per_day = _Node(
    vdr=VDR(86400, 1),
    key="si_seconds_per_day_v0",
    canonical="si_seconds_per_day",
    version=0, topic="si", term="seconds_per_day", level=0,
    source="SI definition. 24 x 60 x 60 = 86400.",
    unit="s",
    tags=["SI", "time"],
)

us_per_s = _Node(
    vdr=VDR(1000000, 1),
    key="si_us_per_s_v0",
    canonical="si_us_per_s",
    version=0, topic="si", term="us_per_s", level=0,
    source="SI definition. 1 s = 10^6 us.",
    unit="dimensionless",
    tags=["SI", "conversion"],
)

vacuum_permeability = _Node(
    vdr=VDR(125663706127, 100000000000000000),
    key="si_vacuum_permeability_v0",
    canonical="si_vacuum_permeability",
    version=0, topic="si", term="vacuum_permeability", level=2,
    source="CODATA 2022", unit="N/A^2", digits=12,
    tags=["SI", "EM"],
    legacy_refs={"data4": "B13", "phys24": "mu_0"},
)

ALL = [
    speed_of_light, planck_constant, elementary_charge,
    boltzmann_constant, avogadro_number, cesium_hyperfine,
    luminous_efficacy, reduced_planck_constant, hbar_c_mev_fm,
    seconds_per_day, us_per_s, vacuum_permeability,
]
