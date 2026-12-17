"""Engineering constants: wire, optics, audio, semiconductor, RF, geodesy, thermodynamics."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

# Thermodynamic / EM
copper_resistivity = _Node(vdr=parse_decimal("0.000000017241"), key="eng_copper_resistivity_v0", canonical="eng_copper_resistivity", version=0, topic="eng", term="copper_resistivity", level=2, source="Handbook value at 20C", unit="ohm*m", tags=["engineering"])
vacuum_permittivity = _Node(vdr=parse_decimal("0.0000000000088541878128"), key="eng_vacuum_permittivity_v0", canonical="eng_vacuum_permittivity", version=0, topic="eng", term="vacuum_permittivity", level=2, source="CODATA 2022", unit="F/m", tags=["engineering", "EM"])
speed_of_sound_air = _Node(vdr=VDR(343, 1), key="eng_speed_of_sound_air_v0", canonical="eng_speed_of_sound_air", version=0, topic="eng", term="speed_of_sound_air", level=2, source="Standard conditions 20C", unit="m/s", tags=["engineering", "acoustics"])
stefan_boltzmann = _Node(vdr=parse_decimal("0.00000005670374419"), key="eng_stefan_boltzmann_v0", canonical="eng_stefan_boltzmann", version=0, topic="eng", term="stefan_boltzmann", level=2, source="CODATA 2022", unit="W/(m^2*K^4)", tags=["engineering", "thermal"])
euler_mascheroni = _Node(vdr=parse_decimal("0.5772156649015329"), key="math_euler_mascheroni_v0", canonical="math_euler_mascheroni", version=0, topic="math", term="euler_mascheroni", level=0, source="mpmath", unit="dimensionless")

# Bessel zeros (deferred)
bessel_j0_first = _Node(key="math_bessel_j0_first_zero_v0", canonical="math_bessel_j0_first_zero", version=0, topic="math", term="bessel_j0_first_zero", level=0, source="DATA-1/MATH-3", unit="dimensionless", value_type="deferred", ref="mpmath j01 = 2.40482555769577")
bessel_j1_first = _Node(key="math_bessel_j1_first_zero_v0", canonical="math_bessel_j1_first_zero", version=0, topic="math", term="bessel_j1_first_zero", level=0, source="DATA-1/MATH-3", unit="dimensionless", value_type="deferred", ref="mpmath j11 = 3.83170597020751")

# AWG wire diameters (m)
_awg = [("4_0", "0.011684"), ("0", "0.008251"), ("4", "0.005189"), ("8", "0.003264"),
        ("10", "0.002588"), ("12", "0.002053"), ("14", "0.001628"), ("18", "0.001024"),
        ("22", "0.000644"), ("24", "0.000511"), ("30", "0.000255"), ("36", "0.000127")]
_awg_nodes = []
for gauge, diam in _awg:
    _awg_nodes.append(_Node(vdr=parse_decimal(diam), key=f"eng_awg_{gauge}_diameter_v0", canonical=f"eng_awg_{gauge}_diameter", version=0, topic="eng", term=f"awg_{gauge}_diameter", level=2, source="DATA-1 Section 12", unit="m", tags=["engineering", "wire"]))

# Optical disc specs
_disc_specs = [
    ("cd", "0.00000078", "0.45", "0.0000016", "0.12"),
    ("dvd", "0.00000065", "0.6", "0.00000074", "0.12"),
    ("blu_ray", "0.000000405", "0.85", "0.00000032", "0.12"),
]
_disc_nodes = []
for name, wl, na, pitch, diam in _disc_specs:
    _disc_nodes.append(_Node(vdr=parse_decimal(wl), key=f"obs_disc_{name}_wavelength_v0", canonical=f"obs_disc_{name}_wavelength", version=0, topic="obs", term=f"disc_{name}_wavelength", level=2, source="DATA-1 Section 9", unit="m", tags=["engineering", "optics"]))
    _disc_nodes.append(_Node(vdr=parse_decimal(na), key=f"obs_disc_{name}_na_v0", canonical=f"obs_disc_{name}_na", version=0, topic="obs", term=f"disc_{name}_na", level=2, source="DATA-1 Section 9", unit="dimensionless", tags=["engineering", "optics"]))
    _disc_nodes.append(_Node(vdr=parse_decimal(pitch), key=f"obs_disc_{name}_track_pitch_v0", canonical=f"obs_disc_{name}_track_pitch", version=0, topic="obs", term=f"disc_{name}_track_pitch", level=2, source="DATA-1 Section 9", unit="m", tags=["engineering", "optics"]))
    _disc_nodes.append(_Node(vdr=parse_decimal(diam), key=f"obs_disc_{name}_diameter_v0", canonical=f"obs_disc_{name}_diameter", version=0, topic="obs", term=f"disc_{name}_diameter", level=2, source="DATA-1 Section 9", unit="m", tags=["engineering", "optics"]))

# Fiber optics (SMF-28)
smf28_mfd_1310 = _Node(vdr=parse_decimal("0.0000092"), key="obs_fiber_smf_28_mfd_1310_v0", canonical="obs_fiber_smf_28_mfd_1310", version=0, topic="obs", term="fiber_smf_28_mfd_1310", level=2, source="DATA-1 Section 16", unit="m", tags=["engineering", "fiber"])
smf28_mfd_1550 = _Node(vdr=parse_decimal("0.0000104"), key="obs_fiber_smf_28_mfd_1550_v0", canonical="obs_fiber_smf_28_mfd_1550", version=0, topic="obs", term="fiber_smf_28_mfd_1550", level=2, source="DATA-1 Section 16", unit="m", tags=["engineering", "fiber"])
smf28_na = _Node(vdr=parse_decimal("0.14"), key="obs_fiber_smf_28_na_v0", canonical="obs_fiber_smf_28_na", version=0, topic="obs", term="fiber_smf_28_na", level=2, source="DATA-1 Section 16", unit="dimensionless", tags=["engineering", "fiber"])
smf28_cutoff = _Node(vdr=parse_decimal("0.00000126"), key="obs_fiber_smf_28_cutoff_v0", canonical="obs_fiber_smf_28_cutoff", version=0, topic="obs", term="fiber_smf_28_cutoff", level=2, source="DATA-1 Section 16", unit="m", tags=["engineering", "fiber"])
smf28_loss = _Node(vdr=parse_decimal("0.18"), key="obs_fiber_smf_28_loss_1550_v0", canonical="obs_fiber_smf_28_loss_1550", version=0, topic="obs", term="fiber_smf_28_loss_1550", level=2, source="DATA-1 Section 16", unit="dB/km", tags=["engineering", "fiber"])

# Speaker effective diameters (m)
_speakers = [("12inch", "0.305"), ("10inch", "0.254"), ("8inch", "0.203"),
             ("6inch", "0.152"), ("5inch", "0.127"), ("1inch", "0.025")]
_speaker_nodes = []
for name, diam in _speakers:
    _speaker_nodes.append(_Node(vdr=parse_decimal(diam), key=f"obs_speaker_{name}_deff_v0", canonical=f"obs_speaker_{name}_deff", version=0, topic="obs", term=f"speaker_{name}_deff", level=2, source="DATA-1 Section 13", unit="m", tags=["engineering", "acoustics"]))

# Audio sample rates
sr_cd = _Node(vdr=VDR(44100, 1), key="eng_sample_rate_CD_v0", canonical="eng_sample_rate_CD", version=0, topic="eng", term="sample_rate_CD", level=0, source="DATA-1", unit="Hz", tags=["engineering", "audio"])
sr_studio = _Node(vdr=VDR(48000, 1), key="eng_sample_rate_studio_v0", canonical="eng_sample_rate_studio", version=0, topic="eng", term="sample_rate_studio", level=0, source="DATA-1", unit="Hz", tags=["engineering", "audio"])
sr_hires = _Node(vdr=VDR(96000, 1), key="eng_sample_rate_high_res_v0", canonical="eng_sample_rate_high_res", version=0, topic="eng", term="sample_rate_high_res", level=0, source="DATA-1", unit="Hz", tags=["engineering", "audio"])
sr_ultra = _Node(vdr=VDR(192000, 1), key="eng_sample_rate_ultra_v0", canonical="eng_sample_rate_ultra", version=0, topic="eng", term="sample_rate_ultra", level=0, source="DATA-1", unit="Hz", tags=["engineering", "audio"])

# Just intonation intervals
_ji = [("octave", 2, 1), ("perfect_fifth", 3, 2), ("perfect_fourth", 4, 3),
       ("major_third", 5, 4), ("minor_third", 6, 5), ("major_sixth", 5, 3), ("minor_seventh", 9, 5)]
_ji_nodes = []
for name, n, d in _ji:
    _ji_nodes.append(_Node(vdr=VDR(n, d), key=f"eng_just_intonation_{name}_v0", canonical=f"eng_just_intonation_{name}", version=0, topic="eng", term=f"just_intonation_{name}", level=0, source="DATA-1 H12-H18", unit="dimensionless", tags=["engineering", "audio"]))

# Semiconductor
wafer_300mm = _Node(vdr=parse_decimal("0.3"), key="eng_wafer_300mm_diameter_v0", canonical="eng_wafer_300mm_diameter", version=0, topic="eng", term="wafer_300mm_diameter", level=2, source="SEMI standard", unit="m", tags=["engineering", "semiconductor"])
euv_wavelength = _Node(vdr=parse_decimal("0.0000000135"), key="eng_euv_wavelength_v0", canonical="eng_euv_wavelength", version=0, topic="eng", term="euv_wavelength", level=2, source="EUV lithography", unit="m", tags=["engineering", "semiconductor"])
arf_wavelength = _Node(vdr=parse_decimal("0.000000193"), key="eng_arf_wavelength_v0", canonical="eng_arf_wavelength", version=0, topic="eng", term="arf_wavelength", level=2, source="ArF immersion lithography", unit="m", tags=["engineering", "semiconductor"])
silicon_lattice = _Node(vdr=parse_decimal("5.431020511e-10"), key="eng_silicon_lattice_v0", canonical="eng_silicon_lattice", version=0, topic="eng", term="silicon_lattice", level=2, source="CODATA 2022", unit="m", tags=["engineering", "semiconductor"])

# RF frequencies
gps_l1 = _Node(vdr=VDR(1575420000, 1), key="eng_rf_gps_l1_freq_v0", canonical="eng_rf_gps_l1_freq", version=0, topic="eng", term="rf_gps_l1_freq", level=2, source="154 * 10.23 MHz", unit="Hz", tags=["engineering", "RF"])
gps_l2 = _Node(vdr=VDR(1227600000, 1), key="eng_rf_gps_l2_freq_v0", canonical="eng_rf_gps_l2_freq", version=0, topic="eng", term="rf_gps_l2_freq", level=2, source="120 * 10.23 MHz", unit="Hz", tags=["engineering", "RF"])
gps_base = _Node(vdr=VDR(10230000, 1), key="eng_rf_gps_base_freq_v0", canonical="eng_rf_gps_base_freq", version=0, topic="eng", term="rf_gps_base_freq", level=2, source="GPS ICD", unit="Hz", tags=["engineering", "RF"])
_5g_scs = [(15000, "15khz"), (30000, "30khz"), (60000, "60khz"), (120000, "120khz")]
_5g_nodes = []
for freq, name in _5g_scs:
    _5g_nodes.append(_Node(vdr=VDR(freq, 1), key=f"eng_rf_5g_{name}_freq_v0", canonical=f"eng_rf_5g_{name}_freq", version=0, topic="eng", term=f"rf_5g_{name}_freq", level=2, source="3GPP", unit="Hz", tags=["engineering", "RF"]))

# WGS84 geodesy
wgs84_semimajor = _Node(vdr=VDR(6378137, 1), key="eng_wgs84_semimajor_v0", canonical="eng_wgs84_semimajor", version=0, topic="eng", term="wgs84_semimajor", level=2, source="WGS84", unit="m", tags=["engineering", "geodesy"])
wgs84_inv_flat = _Node(vdr=VDR(298257223563, 1000000000), key="eng_wgs84_inverse_flattening_v0", canonical="eng_wgs84_inverse_flattening", version=0, topic="eng", term="wgs84_inverse_flattening", level=2, source="WGS84", unit="dimensionless", tags=["engineering", "geodesy"])

ALL = ([copper_resistivity, vacuum_permittivity, speed_of_sound_air, stefan_boltzmann, euler_mascheroni,
        bessel_j0_first, bessel_j1_first]
       + _awg_nodes + _disc_nodes
       + [smf28_mfd_1310, smf28_mfd_1550, smf28_na, smf28_cutoff, smf28_loss]
       + _speaker_nodes
       + [sr_cd, sr_studio, sr_hires, sr_ultra]
       + _ji_nodes
       + [wafer_300mm, euv_wavelength, arf_wavelength, silicon_lattice,
          gps_l1, gps_l2, gps_base] + _5g_nodes
       + [wgs84_semimajor, wgs84_inv_flat])

