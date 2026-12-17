"""Atomic constants: Rydberg, Bohr radius, hydrogen spectroscopy, Lamb shift."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

rydberg_constant = _Node(vdr=VDR(10973731568157, 1000000), key="atomic_rydberg_constant_v0", canonical="atomic_rydberg_constant", version=0, topic="atomic", term="rydberg_constant", level=2, source="CODATA 2022", unit="m^-1", digits=13, tags=["atomic"], legacy_refs={"data4": "B7", "phys24": "R_inf"})
bohr_radius = _Node(vdr=VDR(33073575659, 625000000000000000000), key="atomic_bohr_radius_v0", canonical="atomic_bohr_radius", version=0, topic="atomic", term="bohr_radius", level=2, source="CODATA 2022", unit="m", digits=12, tags=["atomic"], legacy_refs={"data4": "B8", "phys24": "a_0"})

proton_charge_radius = _Node(vdr=parse_decimal("0.0000000000000008414"), key="spectro_proton_charge_radius_v0", canonical="spectro_proton_charge_radius", version=0, topic="spectro", term="proton_charge_radius", level=2, source="Bezginov et al. 2019. r_p = 0.8414(19) fm.", unit="m", digits=4, uncertainty_vdr=parse_decimal("0.0000000000000000019"), tags=["spectroscopy", "proton", "measured"], notes="Post proton-radius-puzzle consensus value.")

hydrogen_1s2s = _Node(vdr=VDR(2466061413187018, 1), key="spectro_hydrogen_1s2s_v0", canonical="spectro_hydrogen_1s2s", version=0, topic="spectro", term="hydrogen_1s2s", level=2, source="MPQ 2011", unit="Hz", digits=16, tags=["atomic", "clock"], legacy_refs={"data4": "F1", "phys24": "H_1S2S"})
hydrogen_1s2s_theory = _Node(vdr=VDR(2466061413187035, 1), key="spectro_hydrogen_1s2s_theory_v0", canonical="spectro_hydrogen_1s2s_theory", version=0, topic="spectro", term="hydrogen_1s2s_theory", level=3, source="Parthey et al. 2011 theory compilation.", unit="Hz", digits=15, uncertainty_vdr=VDR(10, 1), tags=["spectroscopy", "hydrogen", "QED", "theory"])
hydrogen_1s2s_unc = _Node(vdr=VDR(10, 1), key="spectro_hydrogen_1s2s_measured_unc_v0", canonical="spectro_hydrogen_1s2s_measured_unc", version=0, topic="spectro", term="hydrogen_1s2s_measured_unc", level=2, source="Parthey et al. 2011. MPQ Garching.", unit="Hz", tags=["spectroscopy", "hydrogen", "measured", "uncertainty"])

lamb_shift_1s = _Node(vdr=parse_decimal("8172837.0"), key="spectro_lamb_shift_1s_total_v0", canonical="spectro_lamb_shift_1s_total", version=0, topic="spectro", term="lamb_shift_1s_total", level=3, source="Eides, Grotch, Shelyuto 2001; Pachucki 2001; Jentschura 2003.", unit="kHz", digits=6, uncertainty_vdr=parse_decimal("1.2"), tags=["spectroscopy", "hydrogen", "QED", "Lamb_shift", "computed"], notes="Total 1S Lamb shift. Dominant uncertainty from proton radius.")
lamb_shift_2s = _Node(vdr=parse_decimal("1045328.0"), key="spectro_lamb_shift_2s_total_v0", canonical="spectro_lamb_shift_2s_total", version=0, topic="spectro", term="lamb_shift_2s_total", level=3, source="Same theory compilation.", unit="kHz", digits=6, uncertainty_vdr=parse_decimal("0.2"), tags=["spectroscopy", "hydrogen", "QED", "Lamb_shift", "computed"], notes="Total 2S Lamb shift. Smaller than 1S by ~1/n^3.")

ALL = [
    rydberg_constant, bohr_radius, proton_charge_radius,
    hydrogen_1s2s, hydrogen_1s2s_theory, hydrogen_1s2s_unc,
    lamb_shift_1s, lamb_shift_2s,
]

