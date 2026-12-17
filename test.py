# Quick value access
from vdr.data import v, u, node, search

alpha = v("coupling_alpha_em_inverse")       # VDR(137035999177, 1000000000)
m_e = v("mass_electron")                     # VDR(51099895069, 100000000000)
pi = v("geom_pi")                            # Q335 pi as exact fraction

# Value with uncertainty
val, unc = u("coupling_alpha_inv_rb_recoil") # (VDR, VDR)
val, unc = u("mass_electron")                # (VDR, None)

# Full metadata
n = node("mass_electron")
n.source                                      # "CODATA 2022"
n.unit                                        # "MeV"
n.level                                       # 2 (measured)
n.legacy_refs                                 # {"data4": "B2", "phys24": "m_e"}

# Search
search("pion")                                # [mass_pion_charged, mass_pion_neutral, ...]
search("alpha")                               # all nodes with alpha in canonical name
search("laporta")                             # Laporta master integrals

# Filtered access
from vdr.data import load
ds = load()
ds.topic("qed")                               # all QED nodes
ds.tagged("measured")                          # all measured values
ds.level(0)                                    # exact/definition only
ds.level(1)                                    # theoretical only

# Direct import for static analysis
from vdr.data.v2026_00.mass_lepton import electron
from vdr.data.v2026_00.q335 import pi, zeta3, ln2
from vdr.data.v2026_00.coupling import alpha_em, alpha_s_mz
from vdr.data.v2026_00.beta_cd import db1_cd, db2_cd, db3_cd, gap_cd
from vdr.data.v2026_00.whatif import whatif_cd_su3, whatif_cd_su2, whatif_cd_y

# Computation using data values
from vdr import VDR
schwinger = v("qed_a1_schwinger")             # VDR(1, 2)
alpha = v("coupling_alpha_em")                # VDR(1000000000, 137035999177)
pi_val = v("geom_pi")
a1_contribution = schwinger * alpha / pi_val  # exact rational

# Verify the CD gap ratio
gap = v("gap_cabibbo_doublet_ratio")          # VDR(38, 27)
assert gap == VDR(38, 27)

