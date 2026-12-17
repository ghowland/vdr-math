"""Gap ratios for gauge coupling unification and cosmological prefactors."""

from vdr.core import VDR
from vdr.data._node import _Node

pure_gauge_ratio = _Node(vdr=VDR(2, 1), key="gap_pure_gauge_ratio_v0", canonical="gap_pure_gauge_ratio", version=0, topic="gap", term="pure_gauge_ratio", level=1, source="Table 3 / C2(SU2)/(C2(SU3)-C2(SU2))", unit="dimensionless", tags=["Level1", "exact", "ratio"])

sm_numerator = _Node(vdr=VDR(109, 15), key="gap_sm_numerator_v0", canonical="gap_sm_numerator", version=0, topic="gap", term="sm_numerator", level=1, source="b1_SM - b2_SM", unit="dimensionless", tags=["Level1", "exact"])

sm_denominator = _Node(vdr=VDR(23, 6), key="gap_sm_denominator_v0", canonical="gap_sm_denominator", version=0, topic="gap", term="sm_denominator", level=1, source="b2_SM - b3_SM", unit="dimensionless", tags=["Level1", "exact"])

sm_cd_ratio = _Node(vdr=VDR(38, 27), key="gap_sm_cabibbo_doublet_ratio_v0", canonical="gap_sm_cabibbo_doublet_ratio", version=0, topic="gap", term="sm_cabibbo_doublet_ratio", level=1, source="(b1_mod - b2_mod) / (b2_mod - b3_mod)", unit="dimensionless", tags=["Level1", "exact", "ratio", "CD"])

mssm_ratio = _Node(vdr=VDR(7, 5), key="gap_mssm_ratio_v0", canonical="gap_mssm_ratio", version=0, topic="gap", term="mssm_ratio", level=1, source="MSSM beta coefficients", unit="dimensionless", tags=["Level1", "GUT", "exact", "ratio"], legacy_refs={"data4": "N12", "phys24": "gap_MSSM"})

measured_ratio = _Node(vdr=VDR(464991648695389816, 342360590013162615), key="gap_measured_ratio_v0", canonical="gap_measured_ratio", version=0, topic="gap", term="measured_ratio", level=2, source="Derived from alpha_EM, sin2_tW, alpha_s", unit="dimensionless", tags=["Level2", "GUT", "ratio"], legacy_refs={"data4": "N13", "phys24": "gap_measured"})

dm_to_baryon_prefactor = _Node(vdr=VDR(22, 13), key="cosmo_dm_to_baryon_ratio_prefactor_v0", canonical="cosmo_dm_to_baryon_ratio_prefactor", version=0, topic="cosmo", term="dm_to_baryon_ratio_prefactor", level=1, source="Table 15 / (22/13)*pi formula prefactor", unit="dimensionless", tags=["Level1", "exact", "ratio"], legacy_refs={"data5": "cosmo_dm_to_baryon_ratio_prefactor_v0"})

omega_dm_r2_prefactor = _Node(vdr=VDR(44, 169), key="cosmo_omega_dm_r2_prefactor_v0", canonical="cosmo_omega_dm_r2_prefactor", version=0, topic="cosmo", term="omega_dm_r2_prefactor", level=1, source="Table 15 / (44/169)*R2 formula prefactor", unit="dimensionless", tags=["Level1", "exact", "ratio"], legacy_refs={"data5": "cosmo_omega_dm_r2_prefactor_v0"})

ALL = [
    pure_gauge_ratio, sm_numerator, sm_denominator,
    sm_cd_ratio, mssm_ratio, measured_ratio,
    dm_to_baryon_prefactor, omega_dm_r2_prefactor,
]

