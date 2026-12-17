"""Dwarf spheroidal galaxy catalog: Fornax, Sculptor, Draco, UrsaMinor, Carina, Sextans, LeoI, LeoII, Segue1, ReticulumII, TucanaII."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

def _dsg(name, term_prefix, mass_vis, sigma, r_half, mass_dyn, r_core=None):
    """Generate nodes for one dwarf spheroidal galaxy."""
    nodes = []
    tag = ["dwarf", name.lower()]
    n = name.lower()
    nodes.append(_Node(vdr=parse_decimal(str(mass_vis)), key=f"obs_{n}_mass_visible_v0", canonical=f"obs_{n}_mass_visible", version=0, topic="obs", term=f"{n}_mass_visible", level=2, source="Walker+2009 / McConnachie 2012", unit="M_sun", tags=["dwarf", "mass"]))
    nodes.append(_Node(vdr=parse_decimal(str(sigma)), key=f"obs_{n}_velocity_dispersion_v0", canonical=f"obs_{n}_velocity_dispersion", version=0, topic="obs", term=f"{n}_velocity_dispersion", level=2, source="Walker+2009 / McConnachie 2012", unit="km/s", tags=["dwarf", "kinematics"]))
    nodes.append(_Node(vdr=parse_decimal(str(r_half)), key=f"obs_{n}_half_light_radius_v0", canonical=f"obs_{n}_half_light_radius", version=0, topic="obs", term=f"{n}_half_light_radius", level=2, source="Walker+2009 / McConnachie 2012", unit="pc", tags=["dwarf", "structure"]))
    nodes.append(_Node(vdr=parse_decimal(str(mass_dyn)), key=f"obs_{n}_mass_dynamical_v0", canonical=f"obs_{n}_mass_dynamical", version=0, topic="obs", term=f"{n}_mass_dynamical", level=2, source="Walker+2009 / McConnachie 2012", unit="M_sun", tags=["dwarf", "mass"]))
    if r_core is not None:
        nodes.append(_Node(vdr=parse_decimal(str(r_core)), key=f"obs_{n}_core_radius_v0", canonical=f"obs_{n}_core_radius", version=0, topic="obs", term=f"{n}_core_radius", level=2, source="Walker+2009 / McConnachie 2012", unit="pc", tags=["dwarf", "structure"]))
    return nodes

_fornax = _dsg("fornax", "fornax", 20000000, 11.7, 710, 160000000, 400)
_sculptor = _dsg("sculptor", "sculptor", 2300000, 9.2, 283, 70000000, 200)
_draco = _dsg("draco", "draco", 290000, 9.1, 221, 54000000, 150)
_ursaminor = _dsg("ursaminor", "ursaminor", 290000, 9.5, 181, 48000000, 150)
_carina = _dsg("carina", "carina", 380000, 6.6, 250, 32000000, 200)
_sextans = _dsg("sextans", "sextans", 440000, 7.9, 695, 130000000, 400)
_leoi = _dsg("leoi", "leoi", 5500000, 9.2, 251, 63000000, 200)
_leoii = _dsg("leoii", "leoii", 740000, 6.6, 176, 23000000, 150)
_segue1 = _dsg("segue1", "segue1", 340, 3.9, 29, 1300000)
_reticulumii = _dsg("reticulumii", "reticulumii", 2600, 3.3, 32, 1000000)
_tucanaii = _dsg("tucanaii", "tucanaii", 3000, 8.6, 165, 36000000)

ALL = _fornax + _sculptor + _draco + _ursaminor + _carina + _sextans + _leoi + _leoii + _segue1 + _reticulumii + _tucanaii

