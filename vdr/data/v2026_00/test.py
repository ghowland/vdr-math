"""Test configuration: clock experiments, MICROSCOPE, binding fractions."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

clock_altitude_difference = _Node(vdr=VDR(1000, 1), key="test_clock_altitude_difference_v0", canonical="test_clock_altitude_difference", version=0, topic="test", term="clock_altitude_difference", level=2, source="Reference altitude difference. Sea level to mountaintop.", unit="m", tags=["test", "clock", "altitude"])
clock_sensitivity_target = _Node(vdr=parse_decimal("0.000000000000000001"), key="test_clock_sensitivity_target_v0", canonical="test_clock_sensitivity_target", version=0, topic="test", term="clock_sensitivity_target", level=2, source="Projected Sr-87 vs Th-229 clock comparison. PTB/JILA 2028-2032.", unit="dimensionless", digits=1, tags=["test", "clock", "sensitivity", "projected"])
microscope_eta_bound = _Node(vdr=parse_decimal("0.0000000000000015"), key="test_microscope_eta_bound_v0", canonical="test_microscope_eta_bound", version=0, topic="test", term="microscope_eta_bound", level=2, source="Touboul et al. 2022. eta(Ti,Pt) < 1.5e-15.", unit="dimensionless", digits=2, tags=["test", "WEP", "MICROSCOPE", "measured"])
ti_binding_fraction = _Node(vdr=VDR(94, 10000), key="test_ti_nuclear_binding_fraction_v0", canonical="test_ti_nuclear_binding_fraction", version=0, topic="test", term="ti_nuclear_binding_fraction", level=2, source="Titanium: ~8.8 MeV/nucleon x 48 / 44650 MeV ~ 0.0094.", unit="dimensionless", tags=["test", "WEP", "composition"])
pt_binding_fraction = _Node(vdr=VDR(85, 10000), key="test_pt_nuclear_binding_fraction_v0", canonical="test_pt_nuclear_binding_fraction", version=0, topic="test", term="pt_nuclear_binding_fraction", level=2, source="Platinum: ~7.9 MeV/nucleon x 195 / 181950 MeV ~ 0.0085.", unit="dimensionless", tags=["test", "WEP", "composition"])
phys42_count = _Node(vdr=VDR(18, 1), key="test_phys42_count_v0", canonical="test_phys42_count", version=0, topic="test", term="phys42_count", level=1, source="PHYS-42: 18 comparisons in GR reading depth experiment.", unit="dimensionless", tags=["test", "structural"])

ALL = [clock_altitude_difference, clock_sensitivity_target, microscope_eta_bound, ti_binding_fraction, pt_binding_fraction, phys42_count]

