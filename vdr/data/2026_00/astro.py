"""Astrophysical constants: solar system masses, distances, GPS parameters."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

gravitational_constant = _Node(vdr=parse_decimal("0.00000000006674"), key="astro_gravitational_constant_v0", canonical="astro_gravitational_constant", version=0, topic="astro", term="gravitational_constant", level=2, source="CODATA 2022", unit="m^3/(kg*s^2)", tags=["gravity"])
mass_sun = _Node(vdr=VDR(1989000000000000000000000000000, 1), key="astro_mass_sun_v0", canonical="astro_mass_sun", version=0, topic="astro", term="mass_sun", level=2, source="IAU", unit="kg")
mass_earth = _Node(vdr=VDR(5972000000000000000000000, 1), key="astro_mass_earth_v0", canonical="astro_mass_earth", version=0, topic="astro", term="mass_earth", level=2, source="IAU", unit="kg")
mass_moon = _Node(vdr=VDR(73420000000000000000000, 1), key="astro_mass_moon_v0", canonical="astro_mass_moon", version=0, topic="astro", term="mass_moon", level=2, source="IAU", unit="kg")
radius_earth = _Node(vdr=VDR(6371000, 1), key="astro_radius_earth_v0", canonical="astro_radius_earth", version=0, topic="astro", term="radius_earth", level=2, source="WGS84 mean", unit="m")
radius_sun = _Node(vdr=VDR(695700000, 1), key="astro_radius_sun_v0", canonical="astro_radius_sun", version=0, topic="astro", term="radius_sun", level=2, source="IAU", unit="m")
au = _Node(vdr=VDR(149600000000, 1), key="astro_au_v0", canonical="astro_au", version=0, topic="astro", term="au", level=2, source="IAU 2012", unit="m")
parsec = _Node(vdr=VDR(30860000000000000, 1), key="astro_parsec_v0", canonical="astro_parsec", version=0, topic="astro", term="parsec", level=2, source="IAU", unit="m")
gps_orbit_radius = _Node(vdr=VDR(26556000, 1), key="astro_gps_orbit_radius_v0", canonical="astro_gps_orbit_radius", version=0, topic="astro", term="gps_orbit_radius", level=2, source="GPS ICD", unit="m")
gps_satellite_velocity = _Node(vdr=VDR(3874, 1), key="astro_gps_satellite_velocity_v0", canonical="astro_gps_satellite_velocity", version=0, topic="astro", term="gps_satellite_velocity", level=2, source="GPS ICD", unit="m/s")
muon_rest_lifetime = _Node(vdr=parse_decimal("0.0000021969811"), key="astro_muon_rest_lifetime_v0", canonical="astro_muon_rest_lifetime", version=0, topic="astro", term="muon_rest_lifetime", level=2, source="PDG", unit="s", tags=["lepton"])

ALL = [
    gravitational_constant, mass_sun, mass_earth, mass_moon,
    radius_earth, radius_sun, au, parsec,
    gps_orbit_radius, gps_satellite_velocity, muon_rest_lifetime,
]

