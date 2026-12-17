"""General relativity tests: gravitational redshift, GPS, pulsars, Mercury, cosmological."""

from vdr.data._node import _Node
from vdr.data._parse import parse_decimal
from vdr.core import VDR

newton_g = _Node(vdr=parse_decimal("6.67430e-11"), key="gr_newton_g_v0", canonical="gr_newton_g", version=0, topic="gr", term="newton_g", level=2, source="CODATA 2018. G = 6.67430(15) x 10^-11.", unit="m^3 kg^-1 s^-2", digits=6, uncertainty_vdr=parse_decimal("0.00015e-11"), tags=["gravity", "measured", "CODATA"], notes="22 ppm uncertainty — worst of any fundamental constant.")
gm_earth = _Node(vdr=parse_decimal("3.986004418e14"), key="gr_gm_earth_v0", canonical="gr_gm_earth", version=0, topic="gr", term="gm_earth", level=2, source="IAU 2015, Ries et al.", unit="m^3 s^-2", digits=10, tags=["gravity", "measured", "solar_system"], notes="Known to 0.002 ppb from satellite laser ranging.")
mass_earth = _Node(vdr=parse_decimal("5.9722e24"), key="gr_mass_earth_v0", canonical="gr_mass_earth", version=0, topic="gr", term="mass_earth", level=2, source="IAU 2015 nominal.", unit="kg", digits=5, tags=["gravity", "measured", "solar_system"])
radius_earth = _Node(vdr=VDR(6371000, 1), key="gr_radius_earth_v0", canonical="gr_radius_earth", version=0, topic="gr", term="radius_earth", level=2, source="IAU 2015 nominal mean radius.", unit="m", digits=7, tags=["gravity", "measured", "solar_system"])
gm_sun = _Node(vdr=parse_decimal("1.32712440018e20"), key="gr_gm_sun_v0", canonical="gr_gm_sun", version=0, topic="gr", term="gm_sun", level=2, source="IAU 2015 nominal.", unit="m^3 s^-2", digits=12, tags=["gravity", "measured", "solar_system"])
radius_sun = _Node(vdr=parse_decimal("6.957e8"), key="gr_radius_sun_v0", canonical="gr_radius_sun", version=0, topic="gr", term="radius_sun", level=2, source="IAU 2015 nominal solar radius.", unit="m", digits=4, tags=["gravity", "measured", "solar_system"])

# Pound-Rebka
pound_rebka_height = _Node(vdr=parse_decimal("22.5"), key="gr_pound_rebka_height_v0", canonical="gr_pound_rebka_height", version=0, topic="gr", term="pound_rebka_height", level=2, source="Pound & Rebka 1959, Jefferson Tower, Harvard.", unit="m", digits=3, tags=["gravity", "measured", "GR_test"])
pound_rebka_shift = _Node(vdr=parse_decimal("2.57e-15"), key="gr_pound_rebka_measured_shift_v0", canonical="gr_pound_rebka_measured_shift", version=0, topic="gr", term="pound_rebka_measured_shift", level=2, source="Pound & Snider 1965. 1% agreement with GR.", unit="dimensionless", digits=3, uncertainty_vdr=parse_decimal("0.26e-15"), tags=["gravity", "measured", "GR_test"])

# GPS
gps_orbit_radius = _Node(vdr=VDR(26560000, 1), key="gr_gps_orbit_radius_v0", canonical="gr_gps_orbit_radius", version=0, topic="gr", term="gps_orbit_radius", level=2, source="GPS ICD-200.", unit="m", digits=4, tags=["gravity", "measured", "GPS"])
gps_orbit_velocity = _Node(vdr=VDR(3874, 1), key="gr_gps_orbit_velocity_v0", canonical="gr_gps_orbit_velocity", version=0, topic="gr", term="gps_orbit_velocity", level=2, source="sqrt(GM_E/a) = 3874 m/s.", unit="m/s", digits=4, tags=["gravity", "measured", "GPS"])
gps_net_shift = _Node(vdr=parse_decimal("38.64e-6"), key="gr_gps_net_shift_measured_v0", canonical="gr_gps_net_shift_measured", version=0, topic="gr", term="gps_net_shift_measured", level=2, source="Ashby 2003. +45.85 (grav) - 7.21 (velocity) = +38.64 us/day.", unit="s/day", digits=4, tags=["gravity", "measured", "GPS", "GR_test"], notes="Positive = satellite runs fast.")

# Gravity Probe A
gpa_measured = _Node(vdr=parse_decimal("4.36e-10"), key="gr_gravity_probe_a_measured_v0", canonical="gr_gravity_probe_a_measured", version=0, topic="gr", term="gravity_probe_a_measured", level=2, source="Vessot & Levine 1980. 70 ppm agreement with GR.", unit="dimensionless", digits=3, uncertainty_vdr=parse_decimal("0.03e-10"), tags=["gravity", "measured", "GR_test"])
gpa_altitude = _Node(vdr=VDR(10000000, 1), key="gr_gravity_probe_a_altitude_v0", canonical="gr_gravity_probe_a_altitude", version=0, topic="gr", term="gravity_probe_a_altitude", level=2, source="Vessot & Levine 1980.", unit="m", digits=2, tags=["gravity", "measured", "GR_test"])

# Shapiro-Cassini
shapiro_gamma = _Node(vdr=parse_decimal("1.000021"), key="gr_shapiro_cassini_gamma_v0", canonical="gr_shapiro_cassini_gamma", version=0, topic="gr", term="shapiro_cassini_gamma", level=2, source="Bertotti, Iess & Tortora 2003. gamma = 1 + (2.1 +/- 2.3)e-5.", unit="dimensionless", digits=6, uncertainty_vdr=parse_decimal("0.000023"), tags=["gravity", "measured", "GR_test", "Shapiro"])

# Solar redshift
solar_redshift = _Node(vdr=parse_decimal("636.3"), key="gr_solar_redshift_measured_v0", canonical="gr_solar_redshift_measured", version=0, topic="gr", term="solar_redshift_measured", level=2, source="GM_sun/(R_sun c) = 636.3 m/s equivalent.", unit="m/s", digits=4, tags=["gravity", "measured", "GR_test"])

# Muon time dilation
muon_gamma = _Node(vdr=parse_decimal("29.3"), key="gr_muon_lorentz_gamma_v0", canonical="gr_muon_lorentz_gamma", version=0, topic="gr", term="muon_lorentz_gamma", level=2, source="Fermilab g-2 ring. p=3.094 GeV/c.", unit="dimensionless", digits=3, tags=["relativity", "measured", "muon"])
muon_rest = _Node(vdr=parse_decimal("2.1969811e-6"), key="gr_muon_lifetime_rest_v0", canonical="gr_muon_lifetime_rest", version=0, topic="gr", term="muon_lifetime_rest", level=2, source="PDG 2024.", unit="s", digits=7, tags=["relativity", "measured", "muon"])
muon_dilated = _Node(vdr=parse_decimal("64.4e-6"), key="gr_muon_lifetime_dilated_measured_v0", canonical="gr_muon_lifetime_dilated_measured", version=0, topic="gr", term="muon_lifetime_dilated_measured", level=2, source="g-2 storage ring. tau_lab = 29.3 * 2.197 us. 0.1% confirmed.", unit="s", digits=3, tags=["relativity", "measured", "muon"])

# Hulse-Taylor binary pulsar
ht_pdot_measured = _Node(vdr=parse_decimal("-2.4025e-12"), key="gr_hulse_taylor_pdot_measured_v0", canonical="gr_hulse_taylor_pdot_measured", version=0, topic="gr", term="hulse_taylor_pdot_measured", level=2, source="Weisberg & Taylor 2005. After Shklovskii correction.", unit="s/s", digits=5, uncertainty_vdr=parse_decimal("0.0022e-12"), tags=["gravity", "measured", "GR_test", "pulsar"])
ht_pdot_gr = _Node(vdr=parse_decimal("-2.4026e-12"), key="gr_hulse_taylor_pdot_gr_v0", canonical="gr_hulse_taylor_pdot_gr", version=0, topic="gr", term="hulse_taylor_pdot_gr", level=2, source="Peters 1964 quadrupole formula. Ratio meas/pred = 0.9996 +/- 0.0009.", unit="s/s", digits=5, tags=["gravity", "computed", "GR_test", "pulsar"])

# Mercury perihelion
mercury_perihelion = _Node(vdr=parse_decimal("42.9799"), key="gr_mercury_perihelion_measured_v0", canonical="gr_mercury_perihelion_measured", version=0, topic="gr", term="mercury_perihelion_measured", level=2, source="Park et al. 2017.", unit="arcsec/century", digits=6, tags=["gravity", "measured", "GR_test", "solar_system"])
mercury_semimajor = _Node(vdr=parse_decimal("5.791e10"), key="gr_mercury_semimajor_v0", canonical="gr_mercury_semimajor", version=0, topic="gr", term="mercury_semimajor", level=2, source="IAU. 0.387 AU.", unit="m", digits=4, tags=["solar_system", "measured"])
mercury_eccentricity = _Node(vdr=parse_decimal("0.20563"), key="gr_mercury_eccentricity_v0", canonical="gr_mercury_eccentricity", version=0, topic="gr", term="mercury_eccentricity", level=2, source="IAU.", unit="dimensionless", digits=5, tags=["solar_system", "measured"])
mercury_period = _Node(vdr=parse_decimal("7600521.6"), key="gr_mercury_period_v0", canonical="gr_mercury_period", version=0, topic="gr", term="mercury_period", level=2, source="87.9691 days = 7,600,521.6 s.", unit="s", digits=8, tags=["solar_system", "measured"])

# Cosmological time dilation
sn1a_stretch = _Node(vdr=parse_decimal("2.0"), key="gr_sn1a_stretch_factor_z1_v0", canonical="gr_sn1a_stretch_factor_z1", version=0, topic="gr", term="sn1a_stretch_factor_z1", level=2, source="Blondin et al. 2008. SN Ia at z=1 stretched by (1+z)=2.", unit="dimensionless", digits=2, tags=["cosmology", "measured", "GR_test"])

# Planck scales
planck_time = _Node(vdr=parse_decimal("5.391247e-44"), key="gr_planck_time_v0", canonical="gr_planck_time", version=0, topic="gr", term="planck_time", level=0, source="CODATA 2018. sqrt(hbar G / c^5).", unit="s", digits=7, tags=["gravity", "Planck", "SI"])
planck_length = _Node(vdr=parse_decimal("1.616255e-35"), key="gr_planck_length_v0", canonical="gr_planck_length", version=0, topic="gr", term="planck_length", level=0, source="CODATA 2018. sqrt(hbar G / c^3).", unit="m", digits=7, tags=["gravity", "Planck", "SI"])
g_surface = _Node(vdr=parse_decimal("9.80665"), key="gr_g_surface_earth_v0", canonical="gr_g_surface_earth", version=0, topic="gr", term="g_surface_earth", level=2, source="CGPM 1901. Exact by definition.", unit="m/s^2", digits=6, tags=["gravity", "measured", "SI"])

ALL = [
    newton_g, gm_earth, mass_earth, radius_earth, gm_sun, radius_sun,
    pound_rebka_height, pound_rebka_shift,
    gps_orbit_radius, gps_orbit_velocity, gps_net_shift,
    gpa_measured, gpa_altitude, shapiro_gamma, solar_redshift,
    muon_gamma, muon_rest, muon_dilated,
    ht_pdot_measured, ht_pdot_gr,
    mercury_perihelion, mercury_semimajor, mercury_eccentricity, mercury_period,
    sn1a_stretch, planck_time, planck_length, g_surface,
]

