"""Big Bang Nucleosynthesis: CMB, primordial abundances, N_eff, fitting coefficients."""

from vdr.core import VDR
from vdr.data._node import _Node
from vdr.data._parse import parse_decimal

t_cmb = _Node(vdr=parse_decimal("2.7255"), key="cosmo_t_cmb_v0", canonical="cosmo_t_cmb", version=0, topic="cosmo", term="t_cmb", level=2, source="Fixsen 2009. ApJ 707, 916. COBE/FIRAS.", unit="K", digits=5, uncertainty_vdr=parse_decimal("0.0006"), tags=["cosmology", "CMB", "temperature", "measured"])
n_gamma_cmb = _Node(vdr=parse_decimal("410.7"), key="cosmo_n_gamma_cmb_v0", canonical="cosmo_n_gamma_cmb", version=0, topic="cosmo", term="n_gamma_cmb", level=3, source="From T_CMB via n_gamma = (2*zeta(3)/pi^2)*T^3.", unit="cm^-3", digits=4, tags=["cosmology", "CMB", "photon", "derived"])
neff_standard = _Node(vdr=parse_decimal("3.044"), key="cosmo_neff_standard_v0", canonical="cosmo_neff_standard", version=0, topic="cosmo", term="neff_standard", level=1, source="de Salas & Pastor 2016. JCAP 07, 051.", unit="dimensionless", digits=4, tags=["cosmology", "neutrino", "N_eff", "theoretical"], notes="N_eff = 3.044 for 3 SM neutrinos. Differs from 3 due to partial reheating.")
neff_planck = _Node(vdr=parse_decimal("2.99"), key="cosmo_neff_planck_v0", canonical="cosmo_neff_planck", version=0, topic="cosmo", term="neff_planck", level=2, source="Planck 2018.", unit="dimensionless", digits=3, uncertainty_vdr=parse_decimal("0.17"), tags=["cosmology", "Planck", "neutrino", "measured"], notes="Consistent with SM value 3.044 at 0.3 sigma.")

# Primordial abundances measured
yp_measured = _Node(vdr=parse_decimal("0.2449"), key="cosmo_yp_measured_v0", canonical="cosmo_yp_measured", version=0, topic="cosmo", term="yp_measured", level=2, source="Aver, Olive, Skillman 2015. JCAP 07, 011.", unit="dimensionless", digits=4, uncertainty_vdr=parse_decimal("0.0040"), tags=["cosmology", "BBN", "helium", "measured"])
dh_measured = _Node(vdr=parse_decimal("2.527e-5"), key="cosmo_dh_measured_v0", canonical="cosmo_dh_measured", version=0, topic="cosmo", term="dh_measured", level=2, source="Cooke, Pettini, Steidel 2018. ApJ 855, 102.", unit="dimensionless", digits=4, uncertainty_vdr=parse_decimal("0.030e-5"), tags=["cosmology", "BBN", "deuterium", "measured"])
li7_measured = _Node(vdr=parse_decimal("0.000000000160"), key="cosmo_li7_measured_v0", canonical="cosmo_li7_measured", version=0, topic="cosmo", term="li7_measured", level=2, source="Spite plateau. Sbordone et al. 2010.", unit="dimensionless", digits=2, uncertainty_vdr=parse_decimal("0.000000000030"), tags=["cosmology", "BBN", "lithium", "measured"], notes="The lithium problem: BBN predicts ~4.7e-10, observed ~1.6e-10.")
li7_measured_unc = _Node(vdr=parse_decimal("0.000000000030"), key="cosmo_li7_measured_unc_v0", canonical="cosmo_li7_measured_unc", version=0, topic="cosmo", term="li7_measured_unc", level=2, source="Sbordone et al. 2010.", unit="dimensionless", digits=2, tags=["cosmology", "BBN", "lithium", "uncertainty"])
he3_measured = _Node(vdr=parse_decimal("0.0000110"), key="cosmo_he3_measured_v0", canonical="cosmo_he3_measured", version=0, topic="cosmo", term="he3_measured", level=2, source="Bania, Rood, Balser 2002.", unit="dimensionless", digits=2, uncertainty_vdr=parse_decimal("0.0000020"), tags=["cosmology", "BBN", "helium3", "measured"])
he3_measured_unc = _Node(vdr=parse_decimal("0.0000020"), key="cosmo_he3_measured_unc_v0", canonical="cosmo_he3_measured_unc", version=0, topic="cosmo", term="he3_measured_unc", level=2, source="Bania et al. 2002.", unit="dimensionless", digits=2, tags=["cosmology", "BBN", "helium3", "uncertainty"])

# BBN fitting coefficients (Pitrou et al. 2018)
yp_a = _Node(vdr=parse_decimal("0.2485"), key="bbn_yp_a_coeff_v0", canonical="bbn_yp_a_coeff", version=0, topic="bbn", term="yp_a_coeff", level=1, source="Pitrou et al. 2018. Baseline at eta_10=6.", unit="dimensionless", digits=4, tags=["BBN", "helium", "fitting", "theoretical"])
yp_b = _Node(vdr=parse_decimal("0.0016"), key="bbn_yp_b_coeff_v0", canonical="bbn_yp_b_coeff", version=0, topic="bbn", term="yp_b_coeff", level=1, source="Pitrou et al. 2018. dY_p/d(eta_10).", unit="dimensionless", digits=2, tags=["BBN", "helium", "fitting", "theoretical"])
dh_a = _Node(vdr=parse_decimal("2.57"), key="bbn_dh_a_coeff_v0", canonical="bbn_dh_a_coeff", version=0, topic="bbn", term="dh_a_coeff", level=1, source="Pitrou et al. 2018. D/H (x10^-5) at eta_10=6.", unit="dimensionless", digits=3, tags=["BBN", "deuterium", "fitting", "theoretical"])
dh_b = _Node(vdr=parse_decimal("-0.44"), key="bbn_dh_b_coeff_v0", canonical="bbn_dh_b_coeff", version=0, topic="bbn", term="dh_b_coeff", level=1, source="Pitrou et al. 2018. d(D/H*10^5)/d(eta_10).", unit="dimensionless", digits=2, tags=["BBN", "deuterium", "fitting", "theoretical"], notes="D/H is the best baryometer.")
li7_a = _Node(vdr=parse_decimal("4.68"), key="bbn_li7_a_coeff_v0", canonical="bbn_li7_a_coeff", version=0, topic="bbn", term="li7_a_coeff", level=1, source="Pitrou et al. 2018. Li-7/H (x10^10) at eta_10=6.", unit="dimensionless", digits=3, tags=["BBN", "lithium", "fitting", "theoretical"])
li7_b = _Node(vdr=parse_decimal("0.67"), key="bbn_li7_b_coeff_v0", canonical="bbn_li7_b_coeff", version=0, topic="bbn", term="li7_b_coeff", level=1, source="Pitrou et al. 2018.", unit="dimensionless", digits=2, tags=["BBN", "lithium", "fitting", "theoretical"])
he3_a = _Node(vdr=parse_decimal("1.04"), key="bbn_he3_a_coeff_v0", canonical="bbn_he3_a_coeff", version=0, topic="bbn", term="he3_a_coeff", level=1, source="Pitrou et al. 2018. He-3/H (x10^5) at eta_10=6.", unit="dimensionless", digits=3, tags=["BBN", "helium3", "fitting", "theoretical"])
he3_b = _Node(vdr=parse_decimal("-0.14"), key="bbn_he3_b_coeff_v0", canonical="bbn_he3_b_coeff", version=0, topic="bbn", term="he3_b_coeff", level=1, source="Pitrou et al. 2018.", unit="dimensionless", digits=2, tags=["BBN", "helium3", "fitting", "theoretical"])

ALL = [
    t_cmb, n_gamma_cmb, neff_standard, neff_planck,
    yp_measured, dh_measured, li7_measured, li7_measured_unc, he3_measured, he3_measured_unc,
    yp_a, yp_b, dh_a, dh_b, li7_a, li7_b, he3_a, he3_b,
]

