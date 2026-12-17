"""Cosmological parameters: Hubble, density fractions, dark energy, baryon-photon ratio."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

# Hubble constant measurements
h0_sh0es = _Node(vdr=parse_decimal("73.04"), key="cosmo_h0_shoes_v0", canonical="cosmo_h0_shoes", version=0, topic="cosmo", term="h0_shoes", level=2, source="Riess et al. (SH0ES) 2022. ApJ 934, L7.", unit="km/s/Mpc", digits=4, uncertainty_vdr=parse_decimal("1.04"), tags=["cosmology", "Hubble", "local", "SH0ES", "measured"], notes="Cepheid-calibrated SNe Ia. Tension with Planck at ~5 sigma.")
h0_h0licow = _Node(vdr=VDR(733, 10), key="cosmo_h0_h0licow_v0", canonical="cosmo_h0_h0licow", version=0, topic="cosmo", term="h0_h0licow", level=2, source="Wong et al. 2020, MNRAS 498, 1420", unit="km/s/Mpc", tags=["Hubble", "local-medium"], notes="Strong lensing time delays.")
h0_cchp = _Node(vdr=VDR(349, 5), key="cosmo_h0_cchp_v0", canonical="cosmo_h0_cchp", version=0, topic="cosmo", term="h0_cchp", level=2, source="Freedman 2021, ApJ 919, 16", unit="km/s/Mpc", tags=["Hubble", "medium"], notes="TRGB calibration.")
h0_des_bao_bbn = _Node(vdr=VDR(337, 5), key="cosmo_h0_des_bao_bbn_v0", canonical="cosmo_h0_des_bao_bbn", version=0, topic="cosmo", term="h0_des_bao_bbn", level=2, source="DES Collaboration 2022", unit="km/s/Mpc", tags=["Hubble", "high"], notes="BAO + BBN.")
h0_planck = _Node(vdr=VDR(337, 5), key="cosmo_h0_planck_v0", canonical="cosmo_h0_planck", version=0, topic="cosmo", term="h0_planck", level=2, source="Planck Collaboration 2020, A&A 641, A6", unit="km/s/Mpc", uncertainty_vdr=VDR(1, 2), tags=["Hubble", "maximum"], notes="CMB power spectrum fit assuming Lambda-CDM.")
h0_cumulative_ratio = _Node(vdr=VDR(337, 365), key="cosmo_h0_cumulative_ratio_v0", canonical="cosmo_h0_cumulative_ratio", version=0, topic="cosmo", term="h0_cumulative_ratio", level=2, source="H0(Planck)/H0(SH0ES) = (337/5)/(73) = 337/365.", unit="dimensionless", tags=["cosmology", "Hubble", "ratio", "measured"], notes="Cumulative H0 ratio far/near. 337/365 = 0.92329.")

# Density parameters (Planck 2018)
omega_b = _Node(vdr=parse_decimal("0.0490"), key="cosmo_omega_b_planck_v0", canonical="cosmo_omega_b_planck", version=0, topic="cosmo", term="omega_b_planck", level=2, source="Planck 2018 (TT,TE,EE+lowE+lensing).", unit="dimensionless", digits=3, uncertainty_vdr=parse_decimal("0.0003"), tags=["cosmology", "Planck", "baryon", "measured"])
omega_b_unc = _Node(vdr=parse_decimal("0.0004"), key="cosmo_omega_b_planck_unc_v0", canonical="cosmo_omega_b_planck_unc", version=0, topic="cosmo", term="omega_b_planck_unc", level=2, source="Planck 2018.", unit="dimensionless", digits=1, tags=["cosmo", "baryon", "Planck", "uncertainty"])
omega_m = _Node(vdr=parse_decimal("0.3111"), key="cosmo_omega_m_planck_v0", canonical="cosmo_omega_m_planck", version=0, topic="cosmo", term="omega_m_planck", level=2, source="Planck 2018.", unit="dimensionless", digits=4, uncertainty_vdr=parse_decimal("0.0056"), tags=["cosmology", "Planck", "matter", "measured"])
omega_dm = _Node(vdr=parse_decimal("0.2607"), key="cosmo_omega_dm_planck_v0", canonical="cosmo_omega_dm_planck", version=0, topic="cosmo", term="omega_dm_planck", level=2, source="Planck 2018. Omega_DM = Omega_m - Omega_b.", unit="dimensionless", digits=4, uncertainty_vdr=parse_decimal("0.0053"), tags=["cosmology", "Planck", "dark_matter", "measured"])
omega_dm_unc = _Node(vdr=parse_decimal("0.002"), key="cosmo_omega_dm_planck_unc_v0", canonical="cosmo_omega_dm_planck_unc", version=0, topic="cosmo", term="omega_dm_planck_unc", level=2, source="Planck 2018.", unit="dimensionless", digits=1, tags=["cosmo", "DM", "Planck", "uncertainty"])
omega_de = _Node(vdr=parse_decimal("0.6889"), key="cosmo_omega_de_planck_v0", canonical="cosmo_omega_de_planck", version=0, topic="cosmo", term="omega_de_planck", level=2, source="Planck 2018. Omega_DE = 1 - Omega_m.", unit="dimensionless", digits=4, uncertainty_vdr=parse_decimal("0.0056"), tags=["cosmology", "Planck", "dark_energy", "measured"])
omega_lambda_unc = _Node(vdr=parse_decimal("0.004"), key="cosmo_omega_lambda_planck_unc_v0", canonical="cosmo_omega_lambda_planck_unc", version=0, topic="cosmo", term="omega_lambda_planck_unc", level=2, source="Planck 2018.", unit="dimensionless", digits=1, tags=["cosmo", "dark_energy", "Planck", "uncertainty"])
dm_to_baryon = _Node(vdr=parse_decimal("5.3204"), key="cosmo_dm_to_baryon_planck_v0", canonical="cosmo_dm_to_baryon_planck", version=0, topic="cosmo", term="dm_to_baryon_planck", level=2, source="Planck 2018. Omega_DM/Omega_b = 0.2607/0.0490.", unit="dimensionless", digits=5, tags=["cosmology", "Planck", "ratio", "measured"], notes="Compare to (22/13)*pi = 5.3165.")
lambda_log10 = _Node(vdr=parse_decimal("-121.54"), key="cosmo_lambda_log10_planck_v0", canonical="cosmo_lambda_log10_planck", version=0, topic="cosmo", term="lambda_log10_planck", level=2, source="Planck 2018", unit="log10(Lambda/M_Planck^4)", tags=["cosmology"])

# Vacuum energy density
rho_lambda_cgs = _Node(vdr=parse_decimal("5.88e-30"), key="cosmo_rho_lambda_measured_v0", canonical="cosmo_rho_lambda_measured", version=0, topic="cosmo", term="rho_lambda_measured", level=2, source="Omega_DE * rho_crit.", unit="g/cm^3", digits=3, tags=["cosmology", "dark_energy", "vacuum", "derived"])
rho_lambda_gev4 = _Node(vdr=parse_decimal("2.85e-47"), key="cosmo_rho_lambda_gev4_v0", canonical="cosmo_rho_lambda_gev4", version=0, topic="cosmo", term="rho_lambda_gev4", level=2, source="Converted from g/cm^3 via natural units.", unit="GeV^4", digits=3, tags=["cosmology", "dark_energy", "vacuum", "natural_units"], notes="CC problem: QFT predicts ~10^71 GeV^4, observed 10^-47. Ratio ~10^118.")
rho_crit = _Node(vdr=parse_decimal("8.53e-30"), key="cosmo_rho_crit_v0", canonical="cosmo_rho_crit", version=0, topic="cosmo", term="rho_crit", level=3, source="From H0(Planck). rho_crit = 3*H0^2/(8*pi*G).", unit="g/cm^3", digits=3, tags=["cosmology", "critical_density", "derived"])

# Baryon-to-photon ratio
eta_planck = _Node(vdr=parse_decimal("6.104e-10"), key="cosmo_eta_planck_v0", canonical="cosmo_eta_planck", version=0, topic="cosmo", term="eta_planck", level=2, source="Planck 2018. Baryon-to-photon ratio.", unit="dimensionless", digits=4, uncertainty_vdr=parse_decimal("0.058e-10"), tags=["cosmology", "Planck", "BBN", "measured"], notes="eta = n_b/n_gamma. eta_10 = 6.104 +/- 0.058.")

# VP step
hubble_vp_step = _Node(vdr=VDR(1, 3), key="cosmo_hubble_vp_step_v0", canonical="cosmo_hubble_vp_step", version=0, topic="cosmo", term="hubble_vp_step", level=1, source="PHYS-6. VP step = 1/(3*pi) per boundary transit.", unit="dimensionless", tags=["cosmology", "Hubble", "running", "VP", "structural"], notes="Stored as 1/3 — multiply by 1/pi from Q335 at runtime.")

ALL = [
    h0_sh0es, h0_h0licow, h0_cchp, h0_des_bao_bbn, h0_planck, h0_cumulative_ratio,
    omega_b, omega_b_unc, omega_m, omega_dm, omega_dm_unc, omega_de, omega_lambda_unc,
    dm_to_baryon, lambda_log10,
    rho_lambda_cgs, rho_lambda_gev4, rho_crit, eta_planck, hubble_vp_step,
]
