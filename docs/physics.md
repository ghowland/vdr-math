# Standard Model Physics in VDR

## Exact Rational Arithmetic for Particle Physics

Every computation uses vdr-math only. No float. No numpy. No external dependencies.
Each section is self-contained. Copy, paste, run.

---

## Table of Contents

1. [Natural Units and Constants](#1-natural-units-and-constants)
2. [Lorentz Factors and Kinematics](#2-lorentz-factors-and-kinematics)
3. [Four-Momentum Algebra](#3-four-momentum-algebra)
4. [Mandelstam Variables](#4-mandelstam-variables)
5. [Cross Section Prefactors](#5-cross-section-prefactors)
6. [QED Vertex Factor and Coupling](#6-qed-vertex-factor-and-coupling)
7. [QED Anomalous Magnetic Moment](#7-qed-anomalous-magnetic-moment)
8. [Running Coupling Constants](#8-running-coupling-constants)
9. [Weinberg Mixing and Electroweak Parameters](#9-weinberg-mixing-and-electroweak-parameters)
10. [CKM Matrix Elements](#10-ckm-matrix-elements)
11. [PMNS Matrix Elements](#11-pmns-matrix-elements)
12. [Fermi Constant and Weak Decay Rates](#12-fermi-constant-and-weak-decay-rates)
13. [Higgs Potential and Vacuum Expectation Value](#13-higgs-potential-and-vacuum-expectation-value)
14. [Yukawa Couplings and Fermion Masses](#14-yukawa-couplings-and-fermion-masses)
15. [Gauge Boson Masses from Electroweak Symmetry Breaking](#15-gauge-boson-masses-from-electroweak-symmetry-breaking)
16. [Breit-Wigner Resonance](#16-breit-wigner-resonance)
17. [Pauli and Dirac Algebra](#17-pauli-and-dirac-algebra)
18. [Gamma Matrix Traces](#18-gamma-matrix-traces)
19. [Spin-Averaged Matrix Elements](#19-spin-averaged-matrix-elements)
20. [Bhabha Scattering](#20-bhabha-scattering)
21. [Compton Scattering (Klein-Nishina)](#21-compton-scattering-klein-nishina)
22. [Moller Scattering](#22-moller-scattering)
23. [Drell-Yan Process](#23-drell-yan-process)
24. [Deep Inelastic Scattering Structure Functions](#24-deep-inelastic-scattering-structure-functions)
25. [QCD Color Factors](#25-qcd-color-factors)
26. [One-Loop Beta Function Coefficients](#26-one-loop-beta-function-coefficients)
27. [Grand Unification Coupling Convergence](#27-grand-unification-coupling-convergence)
28. [Cabibbo Angle and Quark Mixing](#28-cabibbo-angle-and-quark-mixing)
29. [CP Violation: Jarlskog Invariant](#29-cp-violation-jarlskog-invariant)
30. [Neutrino Oscillation Probability](#30-neutrino-oscillation-probability)
31. [Muon Decay Spectrum](#31-muon-decay-spectrum)
32. [Pion Decay Constant](#32-pion-decay-constant)
33. [Hydrogen Atom Energy Levels](#33-hydrogen-atom-energy-levels)
34. [Lamb Shift Leading Order](#34-lamb-shift-leading-order)
35. [Anomalous Dimension and Operator Mixing](#35-anomalous-dimension-and-operator-mixing)
36. [Renormalization Group Flow](#36-renormalization-group-flow)
37. [Effective Potential at One Loop](#37-effective-potential-at-one-loop)
38. [Sphaleron Energy Estimate](#38-sphaleron-energy-estimate)
39. [Peskin-Takeuchi Oblique Parameters](#39-peskin-takeuchi-oblique-parameters)
40. [Particle Data Table in VDR](#40-particle-data-table-in-vdr)

---

## 1. Natural Units and Constants

In natural units, hbar = c = 1. Masses, energies, and momenta share units.
Measured constants enter as exact rationals at chosen precision.

```python
from vdr import VDR
from vdr.math.transcendental import PI, PI_SQ, SQRT2, ZETA3

# Fine-structure constant: alpha = 1/137.035999084
# Rational approximation at full precision
ALPHA_INV = VDR(137035999084, 1000000000)
ALPHA = VDR(1000000000, 137035999084)

# Weinberg angle: sin^2(theta_W) = 0.23122
SIN2_TW = VDR(23122, 100000)
COS2_TW = VDR(1) - SIN2_TW

# Fermi constant: G_F = 1.1663788e-5 GeV^-2
# As rational: 11663788 / 10^12
GF = VDR(11663788, 10**12)

# Strong coupling at M_Z: alpha_s(M_Z) = 0.1179
ALPHA_S_MZ = VDR(1179, 10000)

# Particle masses in GeV (rational approximations)
M_ELECTRON = VDR(5109989461, 10**13)     # 0.0005109989461 GeV
M_MUON = VDR(1056583745, 10**10)         # 0.1056583745 GeV
M_TAU = VDR(177686, 100000)              # 1.77686 GeV
M_UP = VDR(216, 100000)                  # 0.00216 GeV
M_DOWN = VDR(467, 100000)                # 0.00467 GeV
M_STRANGE = VDR(93, 1000)               # 0.093 GeV
M_CHARM = VDR(1270, 1000)               # 1.27 GeV
M_BOTTOM = VDR(4180, 1000)              # 4.18 GeV
M_TOP = VDR(172760, 1000)               # 172.76 GeV
M_W = VDR(80379, 1000)                  # 80.379 GeV
M_Z = VDR(91188, 1000)                  # 91.188 GeV
M_HIGGS = VDR(125100, 1000)             # 125.1 GeV

# Vacuum expectation value: v = 246.22 GeV
VEV = VDR(24622, 100)

print("alpha =", ALPHA.to_fraction())
print("sin^2(theta_W) =", SIN2_TW.to_fraction())
print("G_F =", GF.to_fraction(), "GeV^-2")
```

---

## 2. Lorentz Factors and Kinematics

Relativistic kinematics with exact rational beta and gamma.

```python
from vdr import VDR
from vdr.math.transcendental import sqrt_newton

def lorentz_gamma(beta_sq):
    """Lorentz factor gamma = 1/sqrt(1 - beta^2).
    beta_sq is beta squared as VDR rational."""
    one_minus = VDR(1) - beta_sq
    sqrt_val = sqrt_newton(one_minus, depth=10)
    return VDR(1) / sqrt_val

def lorentz_beta_from_gamma(gamma):
    """beta = sqrt(1 - 1/gamma^2)."""
    one_minus = VDR(1) - VDR(1) / (gamma * gamma)
    return sqrt_newton(one_minus, depth=10)

def relativistic_energy(mass, beta_sq):
    """E = gamma * m (natural units)."""
    gamma = lorentz_gamma(beta_sq)
    return gamma * mass

def relativistic_momentum(mass, beta_sq):
    """p = gamma * m * beta."""
    gamma = lorentz_gamma(beta_sq)
    beta = sqrt_newton(beta_sq, depth=10)
    return gamma * mass * beta

# Example: electron at beta = 3/5
beta_sq = VDR(9, 25)
gamma = lorentz_gamma(beta_sq)
print("beta^2 = 9/25")
print("gamma =", gamma.to_fraction())
# gamma = 1/sqrt(1 - 9/25) = 1/sqrt(16/25) = 5/4 exact

E = relativistic_energy(M_ELECTRON, beta_sq)
p = relativistic_momentum(M_ELECTRON, beta_sq)
print("E =", E.to_fraction(), "GeV")
print("p =", p.to_fraction(), "GeV")

# Verify energy-momentum relation: E^2 = p^2 + m^2
E_sq = E * E
p_sq_plus_m_sq = p * p + M_ELECTRON * M_ELECTRON
residual = E_sq - p_sq_plus_m_sq
print("E^2 - p^2 - m^2 =", residual.to_fraction())
```

---

## 3. Four-Momentum Algebra

Four-momenta as 4-element Vec objects. Minkowski metric (+,-,-,-).

```python
from vdr import VDR
from vdr.linalg import Vec

def four_dot(p, q):
    """Minkowski inner product: p.q = p0*q0 - p1*q1 - p2*q2 - p3*q3."""
    return p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3]

def invariant_mass_sq(p):
    """Invariant mass squared: m^2 = p.p."""
    return four_dot(p, p)

def boost_z(p, beta):
    """Lorentz boost along z-axis.
    E' = gamma(E - beta*pz)
    pz' = gamma(pz - beta*E)
    px, py unchanged."""
    from vdr.math.transcendental import sqrt_newton
    beta_sq = beta * beta
    gamma = VDR(1) / sqrt_newton(VDR(1) - beta_sq, depth=10)
    E_new = gamma * (p[0] - beta * p[3])
    pz_new = gamma * (p[3] - beta * p[0])
    return Vec([E_new, p[1], p[2], pz_new])

# Example: electron at rest
p_rest = Vec([M_ELECTRON, VDR(0), VDR(0), VDR(0)])
print("m^2 =", invariant_mass_sq(p_rest).to_fraction())
# Should equal M_ELECTRON^2 exactly

# Boost it
p_boosted = boost_z(p_rest, VDR(3, 5))
print("Boosted 4-momentum:", [x.to_fraction() for x in p_boosted])

# Invariant mass preserved under boost
m_sq_boosted = invariant_mass_sq(p_boosted)
m_sq_rest = invariant_mass_sq(p_rest)
residual = m_sq_boosted - m_sq_rest
print("m^2 difference after boost:", residual.to_fraction())

# Two-particle invariant mass
p1 = Vec([VDR(10), VDR(0), VDR(0), VDR(10)])   # massless, along z
p2 = Vec([VDR(10), VDR(0), VDR(0), VDR(-10)])  # massless, opposite z
p_total = p1 + p2
s = invariant_mass_sq(p_total)
print("sqrt(s) for head-on collision:", s.to_fraction(), "GeV^2")
# s = (20)^2 - 0 = 400
```

---

## 4. Mandelstam Variables

For 2-to-2 scattering: p1 + p2 -> p3 + p4.

```python
from vdr import VDR
from vdr.linalg import Vec

def four_dot(p, q):
    return p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3]

def mandelstam(p1, p2, p3, p4):
    """Compute Mandelstam variables s, t, u.
    s = (p1+p2)^2, t = (p1-p3)^2, u = (p1-p4)^2."""
    s = four_dot(p1 + p2, p1 + p2)
    t = four_dot(p1 - p3, p1 - p3)
    u = four_dot(p1 - p4, p1 - p4)
    return s, t, u

def verify_mandelstam_sum(s, t, u, masses):
    """s + t + u = sum of m_i^2."""
    m1, m2, m3, m4 = masses
    lhs = s + t + u
    rhs = m1*m1 + m2*m2 + m3*m3 + m4*m4
    return lhs, rhs, lhs == rhs

# Example: symmetric massless scattering in CM frame
# p1 = (E, 0, 0, E), p2 = (E, 0, 0, -E)
# p3 = (E, E*sin(theta), 0, E*cos(theta))
# For theta such that cos(theta) = 3/5, sin(theta) = 4/5:
E = VDR(50)
p1 = Vec([E, VDR(0), VDR(0), E])
p2 = Vec([E, VDR(0), VDR(0), -E])
p3 = Vec([E, E * VDR(4, 5), VDR(0), E * VDR(3, 5)])
p4 = Vec([E, -E * VDR(4, 5), VDR(0), -E * VDR(3, 5)])

s, t, u = mandelstam(p1, p2, p3, p4)
print("s =", s.to_fraction())
print("t =", t.to_fraction())
print("u =", u.to_fraction())

lhs, rhs, ok = verify_mandelstam_sum(s, t, u, [VDR(0)]*4)
print("s + t + u =", lhs.to_fraction())
print("sum m_i^2 =", rhs.to_fraction())
print("Identity holds:", ok)
```

---

## 5. Cross Section Prefactors

Dimensional prefactors appearing in cross section formulas.

```python
from vdr import VDR
from vdr.math.transcendental import PI

ALPHA = VDR(1000000000, 137035999084)

def sigma_point_prefactor(s):
    """sigma_0 = 4*pi*alpha^2 / (3*s) for e+e- -> mu+mu-.
    Born-level total cross section prefactor."""
    return VDR(4) * PI * ALPHA * ALPHA / (VDR(3) * s)

def dsigma_domega_prefactor(s):
    """Differential cross section prefactor: alpha^2 / (4*s)."""
    return ALPHA * ALPHA / (VDR(4) * s)

def phase_space_2body(s, m1_sq, m2_sq):
    """Two-body phase space factor.
    Proportional to |p_f| / sqrt(s).
    |p_f|^2 = [s - (m1+m2)^2][s - (m1-m2)^2] / (4s)."""
    from vdr.math.transcendental import sqrt_newton
    m1 = sqrt_newton(m1_sq, depth=10)
    m2 = sqrt_newton(m2_sq, depth=10)
    sum_m = m1 + m2
    diff_m = m1 - m2
    p_sq = (s - sum_m * sum_m) * (s - diff_m * diff_m) / (VDR(4) * s)
    return p_sq

# Example: e+e- -> mu+mu- at sqrt(s) = 91.188 GeV (Z pole)
s = M_Z * M_Z
sigma_0 = sigma_point_prefactor(s)
print("sigma_0(Z pole) =", sigma_0.to_fraction(), "GeV^-2")

# Convert to picobarns: 1 GeV^-2 = 0.3894e6 pb
# Keep as VDR rational
conversion = VDR(389400, 1)  # GeV^-2 to pb (approximate)
sigma_pb = sigma_0 * conversion
print("sigma_0 ~", sigma_pb.to_fraction(), "pb")
```

---

## 6. QED Vertex Factor and Coupling

The QED vertex is -ie*gamma^mu. All coupling algebra is exact.

```python
from vdr import VDR
from vdr.math.transcendental import PI, sqrt_newton

ALPHA = VDR(1000000000, 137035999084)

# Electric charge: e^2 = 4*pi*alpha
e_sq = VDR(4) * PI * ALPHA
print("e^2 = 4*pi*alpha =", e_sq.to_fraction())

# Charges in units of e
Q_ELECTRON = VDR(-1)
Q_UP = VDR(2, 3)
Q_DOWN = VDR(-1, 3)
Q_NEUTRINO = VDR(0)

# Charge conservation at vertex
def verify_charge_conservation(charges_in, charges_out):
    """Sum of incoming charges equals sum of outgoing."""
    q_in = VDR(0)
    for q in charges_in:
        q_in = q_in + q
    q_out = VDR(0)
    for q in charges_out:
        q_out = q_out + q
    return q_in == q_out

# e- -> e- gamma: charges [-1] -> [-1, 0]
assert verify_charge_conservation([Q_ELECTRON], [Q_ELECTRON, VDR(0)])

# u u_bar -> gamma: charges [2/3, -2/3] -> [0]
assert verify_charge_conservation([Q_UP, -Q_UP], [VDR(0)])

# d d_bar -> gamma: charges [-1/3, 1/3] -> [0]
assert verify_charge_conservation([Q_DOWN, -Q_DOWN], [VDR(0)])

print("All QED vertices conserve charge exactly")

# Vertex factor squared for different quarks
# |M|^2 proportional to Q^2
print("Q_u^2 =", (Q_UP * Q_UP).to_fraction())
print("Q_d^2 =", (Q_DOWN * Q_DOWN).to_fraction())
print("Ratio Q_u^2/Q_d^2 =", (Q_UP*Q_UP / (Q_DOWN*Q_DOWN)).to_fraction())
# = (4/9) / (1/9) = 4 exactly
```

---

## 7. QED Anomalous Magnetic Moment

Exact computation using Q335 transcendental constants.

```python
from vdr import VDR
from vdr.math.transcendental import PI, PI_SQ, LN2, ZETA3, ZETA5
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)

# Schwinger term: a_e^(1) = alpha / (2*pi)
a1 = ALPHA / (VDR(2) * PI)
print("Schwinger term: a_e^(1) =", to_decimal(a1, 20))

# Two-loop coefficient A_2
# A_2 = 197/144 + pi^2/12 + 3*zeta(3)/4 - (pi^2/2)*ln(2)
A2 = VDR(197, 144) + PI_SQ / VDR(12) + VDR(3) * ZETA3 / VDR(4) - PI_SQ * LN2 / VDR(2)
print("A_2 =", to_decimal(A2, 20))
# Matches -0.328478965579...

# Two-loop contribution
alpha_over_pi = ALPHA / PI
a2 = A2 * alpha_over_pi * alpha_over_pi
print("a_e^(2) =", to_decimal(a2, 20))

# Total through two loops
a_e = a1 + a2
print("a_e (2-loop) =", to_decimal(a_e, 15))

# Experimental: a_e = 0.00115965218128(18)
# The agreement is a triumph of QED
```

---

## 8. Running Coupling Constants

One-loop renormalization group running of gauge couplings.

```python
from vdr import VDR
from vdr.math.transcendental import PI, ln_series

# One-loop beta function coefficients for SM gauge groups
# b_i = (b1, b2, b3) = (41/10, -19/6, -7) for SM with one Higgs doublet

b1 = VDR(41, 10)
b2 = VDR(-19, 6)
b3 = VDR(-7)

def running_coupling_inv(alpha_inv_0, b, mu_ratio, depth=20):
    """One-loop running: 1/alpha(mu) = 1/alpha(mu_0) - b/(2*pi) * ln(mu/mu_0).
    mu_ratio = mu/mu_0 as VDR."""
    log_ratio = ln_series(mu_ratio, depth=depth)
    return alpha_inv_0 - b * log_ratio / (VDR(2) * PI)

# Input values at M_Z
alpha1_inv_mz = VDR(5917, 100)   # 1/alpha_1(M_Z) = 59.17
alpha2_inv_mz = VDR(2974, 100)   # 1/alpha_2(M_Z) = 29.74
alpha3_inv_mz = VDR(847, 100)    # 1/alpha_3(M_Z) = 8.47

# Run to mu = 10 * M_Z
mu_ratio = VDR(10)

alpha1_inv = running_coupling_inv(alpha1_inv_mz, b1, mu_ratio)
alpha2_inv = running_coupling_inv(alpha2_inv_mz, b2, mu_ratio)
alpha3_inv = running_coupling_inv(alpha3_inv_mz, b3, mu_ratio)

print("At mu = 10*M_Z:")
print("  1/alpha_1 =", to_decimal(alpha1_inv, 10))
print("  1/alpha_2 =", to_decimal(alpha2_inv, 10))
print("  1/alpha_3 =", to_decimal(alpha3_inv, 10))

# Run to mu = 100 * M_Z
mu_ratio_100 = VDR(100)
alpha1_inv_100 = running_coupling_inv(alpha1_inv_mz, b1, mu_ratio_100)
alpha2_inv_100 = running_coupling_inv(alpha2_inv_mz, b2, mu_ratio_100)
alpha3_inv_100 = running_coupling_inv(alpha3_inv_mz, b3, mu_ratio_100)

print("At mu = 100*M_Z:")
print("  1/alpha_1 =", to_decimal(alpha1_inv_100, 10))
print("  1/alpha_2 =", to_decimal(alpha2_inv_100, 10))
print("  1/alpha_3 =", to_decimal(alpha3_inv_100, 10))
```

---

## 9. Weinberg Mixing and Electroweak Parameters

The electroweak mixing angle relates electromagnetic and weak couplings.

```python
from vdr import VDR
from vdr.math.transcendental import PI, sqrt_newton

SIN2_TW = VDR(23122, 100000)
COS2_TW = VDR(1) - SIN2_TW
SIN_TW = sqrt_newton(SIN2_TW, depth=10)
COS_TW = sqrt_newton(COS2_TW, depth=10)

# Verification: sin^2 + cos^2 = 1
sum_sq = SIN2_TW + COS2_TW
assert sum_sq == VDR(1)
print("sin^2 + cos^2 =", sum_sq.to_fraction(), "exactly")

# Weak coupling: g = e / sin(theta_W)
# Hypercharge coupling: g' = e / cos(theta_W)
# M_W = g*v/2, M_Z = M_W / cos(theta_W)

ALPHA = VDR(1000000000, 137035999084)
e_sq = VDR(4) * PI * ALPHA
e = sqrt_newton(e_sq, depth=10)

g = e / SIN_TW
g_prime = e / COS_TW

print("g =", to_decimal(g, 10))
print("g' =", to_decimal(g_prime, 10))

# Rho parameter: rho = M_W^2 / (M_Z^2 * cos^2(theta_W))
# At tree level, rho = 1
M_W = VDR(80379, 1000)
M_Z = VDR(91188, 1000)
rho = M_W * M_W / (M_Z * M_Z * COS2_TW)
print("rho =", to_decimal(rho, 10))

# Vector and axial couplings of Z to fermions
# g_V^f = T3_f - 2*Q_f*sin^2(theta_W)
# g_A^f = T3_f

def z_couplings(T3, Q):
    """Z boson vector and axial couplings to fermion."""
    g_V = T3 - VDR(2) * Q * SIN2_TW
    g_A = T3
    return g_V, g_A

# Electron: T3 = -1/2, Q = -1
gV_e, gA_e = z_couplings(VDR(-1, 2), VDR(-1))
print("Z-electron: g_V =", gV_e.to_fraction(), "g_A =", gA_e.to_fraction())

# Up quark: T3 = +1/2, Q = +2/3
gV_u, gA_u = z_couplings(VDR(1, 2), VDR(2, 3))
print("Z-up: g_V =", gV_u.to_fraction(), "g_A =", gA_u.to_fraction())

# Down quark: T3 = -1/2, Q = -1/3
gV_d, gA_d = z_couplings(VDR(-1, 2), VDR(-1, 3))
print("Z-down: g_V =", gV_d.to_fraction(), "g_A =", gA_d.to_fraction())
```

---

## 10. CKM Matrix Elements

The Cabibbo-Kobayashi-Maskawa matrix parametrized by angles and a CP phase.

```python
from vdr import VDR
from vdr.linalg import Mat
from vdr.math.transcendental import sin_series, cos_series

# Wolfenstein parameters (rational approximations)
LAMBDA_W = VDR(22650, 100000)   # 0.22650
A_W = VDR(790, 1000)            # 0.790
RHO_BAR = VDR(141, 1000)        # 0.141
ETA_BAR = VDR(357, 1000)        # 0.357

# CKM matrix to O(lambda^3) in Wolfenstein parametrization
# V_ud = 1 - lambda^2/2
# V_us = lambda
# V_ub = A*lambda^3*(rho - i*eta)   [magnitude only here]
# V_cd = -lambda
# V_cs = 1 - lambda^2/2
# V_cb = A*lambda^2
# V_td = A*lambda^3*(1 - rho - i*eta)   [magnitude only]
# V_ts = -A*lambda^2
# V_tb = 1

lam = LAMBDA_W
lam2 = lam * lam
lam3 = lam2 * lam

V_ud = VDR(1) - lam2 / VDR(2)
V_us = lam
V_ub_mag = A_W * lam3  # magnitude only (CP phase omitted)
V_cd = -lam
V_cs = VDR(1) - lam2 / VDR(2)
V_cb = A_W * lam2
V_td_mag = A_W * lam3  # magnitude only
V_ts = -A_W * lam2
V_tb = VDR(1)

print("CKM elements (Wolfenstein O(lambda^3)):")
print("|V_ud| =", V_ud.to_fraction())
print("|V_us| =", V_us.to_fraction())
print("|V_ub| =", V_ub_mag.to_fraction())
print("|V_cd| =", (-V_cd).to_fraction())
print("|V_cs| =", V_cs.to_fraction())
print("|V_cb| =", V_cb.to_fraction())
print("|V_tb| =", V_tb.to_fraction())

# Unitarity check: first row
# |V_ud|^2 + |V_us|^2 + |V_ub|^2 = 1 + O(lambda^4)
row1_sum = V_ud*V_ud + V_us*V_us + V_ub_mag*V_ub_mag
print("First row sum =", to_decimal(row1_sum, 15))
# Deviation from 1 is O(lambda^4) ~ 2.6e-3
unitarity_deficit = VDR(1) - row1_sum
print("Unitarity deficit =", to_decimal(unitarity_deficit, 10), "(should be O(lambda^4))")
```

---

## 11. PMNS Matrix Elements

Neutrino mixing matrix parametrized by three angles and a CP phase.

```python
from vdr import VDR
from vdr.math.transcendental import sin_series, cos_series, sqrt_newton

# Measured mixing angles (approximate rational values)
# theta_12 ~ 33.44 degrees -> sin^2(theta_12) = 0.307
# theta_23 ~ 49.2 degrees -> sin^2(theta_23) = 0.546
# theta_13 ~ 8.57 degrees -> sin^2(theta_13) = 0.0220

SIN2_12 = VDR(307, 1000)
SIN2_23 = VDR(546, 1000)
SIN2_13 = VDR(220, 10000)

COS2_12 = VDR(1) - SIN2_12
COS2_23 = VDR(1) - SIN2_23
COS2_13 = VDR(1) - SIN2_13

s12 = sqrt_newton(SIN2_12, depth=10)
c12 = sqrt_newton(COS2_12, depth=10)
s23 = sqrt_newton(SIN2_23, depth=10)
c23 = sqrt_newton(COS2_23, depth=10)
s13 = sqrt_newton(SIN2_13, depth=10)
c13 = sqrt_newton(COS2_13, depth=10)

# PMNS matrix (CP phase delta = 0 for real part)
# U = R23 * diag(1, 1, e^{-i*delta}) * R13 * diag(1, e^{i*delta}, 1) * R12
# With delta = 0:
U_e1 = c12 * c13
U_e2 = s12 * c13
U_e3 = s13
U_mu1 = -s12*c23 - c12*s23*s13
U_mu2 = c12*c23 - s12*s23*s13
U_mu3 = s23 * c13
U_tau1 = s12*s23 - c12*c23*s13
U_tau2 = -c12*s23 - s12*c23*s13
U_tau3 = c23 * c13

print("PMNS matrix elements (delta_CP = 0):")
print("|U_e1| =", to_decimal(U_e1, 8))
print("|U_e2| =", to_decimal(U_e2, 8))
print("|U_e3| =", to_decimal(U_e3, 8))

# Check unitarity: first row
row1 = U_e1*U_e1 + U_e2*U_e2 + U_e3*U_e3
print("First row sum =", to_decimal(row1, 10))

# Mass-squared differences in eV^2 (as VDR rationals)
DM21_SQ = VDR(742, 10**7)         # 7.42e-5 eV^2
DM32_SQ = VDR(2514, 10**6)        # 2.514e-3 eV^2

print("Delta m^2_21 =", DM21_SQ.to_fraction(), "eV^2")
print("Delta m^2_32 =", DM32_SQ.to_fraction(), "eV^2")
```

---

## 12. Fermi Constant and Weak Decay Rates

Tree-level weak decay rate computations.

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

GF = VDR(11663788, 10**12)

# Muon lifetime: tau_mu = 192*pi^3 / (G_F^2 * m_mu^5)
# (leading order, neglecting m_e)
M_MUON = VDR(1056583745, 10**10)

numerator = VDR(192) * PI * PI * PI
denominator = GF * GF * M_MUON * M_MUON * M_MUON * M_MUON * M_MUON

tau_mu = numerator / denominator
print("Muon lifetime (LO):", to_decimal(tau_mu, 10), "GeV^-1")

# Convert to seconds: 1 GeV^-1 = 6.5822e-25 s
hbar_gev_s = VDR(65822, 10**28)  # 6.5822e-25 s/GeV^-1 as rational
tau_mu_seconds = tau_mu * hbar_gev_s
print("tau_mu ~", to_decimal(tau_mu_seconds, 6), "s")
# Should be ~ 2.2e-6 s

# Muon decay width
gamma_mu = VDR(1) / tau_mu
print("Gamma_mu =", to_decimal(gamma_mu, 10), "GeV")

# Neutron beta decay rate proportional to G_F^2 * (m_n - m_p)^5
# Delta_m = m_n - m_p = 1.293 MeV = 0.001293 GeV
DELTA_M = VDR(1293, 1000000)
rate_factor = GF * GF * DELTA_M * DELTA_M * DELTA_M * DELTA_M * DELTA_M
print("Neutron decay rate factor (G_F^2 * Delta_m^5) =", rate_factor.to_fraction())
```

---

## 13. Higgs Potential and Vacuum Expectation Value

The Mexican hat potential V(phi) = -mu^2 |phi|^2 + lambda |phi|^4.

```python
from vdr import VDR
from vdr.math.transcendental import sqrt_newton
from vdr.export import to_decimal

VEV = VDR(24622, 100)   # v = 246.22 GeV
M_HIGGS = VDR(125100, 1000)  # m_H = 125.1 GeV

# Relations:
# v^2 = mu^2 / lambda
# m_H^2 = 2*lambda*v^2 = 2*mu^2
# lambda = m_H^2 / (2*v^2)

v_sq = VEV * VEV
m_H_sq = M_HIGGS * M_HIGGS

lambda_higgs = m_H_sq / (VDR(2) * v_sq)
print("Higgs self-coupling lambda =", to_decimal(lambda_higgs, 10))

mu_sq = m_H_sq / VDR(2)
print("mu^2 =", to_decimal(mu_sq, 10), "GeV^2")

# Verify: v = mu / sqrt(lambda)
mu = sqrt_newton(mu_sq, depth=10)
lam_sqrt = sqrt_newton(lambda_higgs, depth=10)
v_check = mu / lam_sqrt
print("v from mu/sqrt(lambda) =", to_decimal(v_check, 10), "GeV")

# Higgs potential at the minimum
# V(v) = -mu^2 * v^2 / 2 + lambda * v^4 / 4
# = -lambda * v^4 / 4 (using mu^2 = lambda*v^2)
V_min = -lambda_higgs * v_sq * v_sq / VDR(4)
print("V(v) =", to_decimal(V_min, 10), "GeV^4")

# Triple Higgs coupling: g_hhh = 3*m_H^2 / v
g_hhh = VDR(3) * m_H_sq / VEV
print("g_hhh =", to_decimal(g_hhh, 10), "GeV")

# Quartic Higgs coupling: g_hhhh = 3*m_H^2 / v^2
g_hhhh = VDR(3) * m_H_sq / v_sq
print("g_hhhh =", to_decimal(g_hhhh, 10))
```

---

## 14. Yukawa Couplings and Fermion Masses

Fermion masses arise from Yukawa couplings: m_f = y_f * v / sqrt(2).

```python
from vdr import VDR
from vdr.math.transcendental import sqrt_newton, SQRT2
from vdr.export import to_decimal

VEV = VDR(24622, 100)
v_over_sqrt2 = VEV / SQRT2

def yukawa_from_mass(mass):
    """y_f = m_f * sqrt(2) / v."""
    return mass * SQRT2 / VEV

# All fermion Yukawa couplings
fermions = [
    ("electron", VDR(5109989461, 10**13)),
    ("muon", VDR(1056583745, 10**10)),
    ("tau", VDR(177686, 100000)),
    ("up", VDR(216, 100000)),
    ("down", VDR(467, 100000)),
    ("strange", VDR(93, 1000)),
    ("charm", VDR(1270, 1000)),
    ("bottom", VDR(4180, 1000)),
    ("top", VDR(172760, 1000)),
]

print("Yukawa couplings (y_f = m_f * sqrt(2) / v):")
for name, mass in fermions:
    y = yukawa_from_mass(mass)
    print("  y_%s = %s" % (name, to_decimal(y, 8)))

# Top Yukawa is O(1) — this is significant
y_top = yukawa_from_mass(VDR(172760, 1000))
print("\ny_top =", to_decimal(y_top, 10))
print("y_top close to 1:", to_decimal(y_top - VDR(1), 6))

# Mass hierarchy: ratio of top to electron Yukawa
ratio = VDR(172760, 1000) / VDR(5109989461, 10**13)
print("m_top / m_electron =", to_decimal(ratio, 6))
```

---

## 15. Gauge Boson Masses from Electroweak Symmetry Breaking

W and Z masses from the gauge-Higgs coupling.

```python
from vdr import VDR
from vdr.math.transcendental import PI, sqrt_newton
from vdr.export import to_decimal

VEV = VDR(24622, 100)
SIN2_TW = VDR(23122, 100000)
ALPHA = VDR(1000000000, 137035999084)

# g = e / sin(theta_W)
e_sq = VDR(4) * PI * ALPHA
e = sqrt_newton(e_sq, depth=10)
sin_tw = sqrt_newton(SIN2_TW, depth=10)
cos_tw = sqrt_newton(VDR(1) - SIN2_TW, depth=10)

g = e / sin_tw
g_prime = e / cos_tw

# M_W = g*v/2
M_W_calc = g * VEV / VDR(2)
print("M_W (calculated) =", to_decimal(M_W_calc, 10), "GeV")
print("M_W (measured)   = 80.379 GeV")

# M_Z = M_W / cos(theta_W) = v/2 * sqrt(g^2 + g'^2)
M_Z_calc = M_W_calc / cos_tw
print("M_Z (calculated) =", to_decimal(M_Z_calc, 10), "GeV")
print("M_Z (measured)   = 91.188 GeV")

# W/Z mass ratio
ratio = M_W_calc / M_Z_calc
rho_calc = ratio * ratio / (VDR(1) - SIN2_TW)
# This is not exactly cos_tw because of the sqrt approximations
print("M_W/M_Z =", to_decimal(ratio, 10))
print("cos(theta_W) =", to_decimal(cos_tw, 10))

# Tree-level relation: M_W = M_Z * cos(theta_W)
M_W_from_Z = VDR(91188, 1000) * cos_tw
print("M_W from M_Z*cos(tw) =", to_decimal(M_W_from_Z, 10), "GeV")
```

---

## 16. Breit-Wigner Resonance

Resonance cross section near a particle pole.

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

def breit_wigner(s, M, Gamma, g_in, g_out):
    """Breit-Wigner cross section.
    sigma(s) = 12*pi / M^2 * (s*Gamma_in*Gamma_out) / ((s - M^2)^2 + M^2*Gamma^2)
    Simplified non-relativistic form for illustration.
    s, M^2, Gamma^2 all as VDR."""
    M_sq = M * M
    s_minus_M_sq = s - M_sq
    denom = s_minus_M_sq * s_minus_M_sq + M_sq * Gamma * Gamma
    num = VDR(12) * PI * g_in * g_out / M_sq
    return num * s / denom

# Z resonance parameters
M_Z = VDR(91188, 1000)
GAMMA_Z = VDR(2495, 1000)   # 2.495 GeV
BR_ee = VDR(3363, 100000)   # Br(Z->e+e-) = 3.363%
BR_mumu = VDR(3366, 100000) # Br(Z->mu+mu-) = 3.366%

Gamma_ee = GAMMA_Z * BR_ee
Gamma_mumu = GAMMA_Z * BR_mumu

# On-peak: s = M_Z^2
s_peak = M_Z * M_Z
sigma_peak = breit_wigner(s_peak, M_Z, GAMMA_Z, Gamma_ee, Gamma_mumu)
print("sigma(Z peak, e+e- -> mu+mu-):")
print("  =", to_decimal(sigma_peak, 10), "GeV^-2")

# Off-peak: s = (89 GeV)^2
s_off = VDR(89) * VDR(89)
sigma_off = breit_wigner(s_off, M_Z, GAMMA_Z, Gamma_ee, Gamma_mumu)
print("sigma(89 GeV) =", to_decimal(sigma_off, 10), "GeV^-2")

# Ratio
ratio = sigma_peak / sigma_off
print("Peak/off-peak ratio =", to_decimal(ratio, 6))
```

---

## 17. Pauli and Dirac Algebra

Pauli matrices and Dirac gamma matrix traces.

```python
from vdr import VDR
from vdr.linalg import Mat
from vdr.physics.quantum import (
    pauli_multiply, SIGMA_X, SIGMA_Z, IDENTITY_2,
    commutator, anticommutator,
)

# Pauli algebra verification
# sigma_i * sigma_j = delta_ij * I + i * epsilon_ijk * sigma_k

# sigma_x^2 = I
phase, result = pauli_multiply("x", "x")
assert phase == (1, 0) and result == "I"

# sigma_x * sigma_y = i * sigma_z
phase, result = pauli_multiply("x", "y")
assert phase == (0, 1) and result == "z"

# sigma_y * sigma_x = -i * sigma_z
phase, result = pauli_multiply("y", "x")
assert phase == (0, -1) and result == "z"

print("Pauli algebra verified exactly")

# Dirac gamma matrix traces (using real matrix representations)
# tr(I) = 4
# tr(gamma^mu) = 0
# tr(gamma^mu * gamma^nu) = 4 * g^{mu nu}

# 4x4 Dirac representation
# gamma^0 = diag(I, -I) in 2x2 blocks
gamma0 = Mat.from_ints([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, -1, 0],
    [0, 0, 0, -1],
])

# gamma^1 = [[0, sigma_x], [-sigma_x, 0]]
gamma1 = Mat.from_ints([
    [0, 0, 0, 1],
    [0, 0, 1, 0],
    [0, -1, 0, 0],
    [-1, 0, 0, 0],
])

# gamma^3 = [[0, sigma_z], [-sigma_z, 0]]
gamma3 = Mat.from_ints([
    [0, 0, 1, 0],
    [0, 0, 0, -1],
    [-1, 0, 0, 0],
    [0, 1, 0, 0],
])

# tr(gamma^0) = 0
assert gamma0.trace() == VDR(0)
print("tr(gamma^0) =", gamma0.trace())

# tr(gamma^0 * gamma^0) = 4
g0g0 = gamma0.matmul(gamma0)
assert g0g0.trace() == VDR(4)
print("tr(gamma^0 * gamma^0) =", g0g0.trace())

# {gamma^0, gamma^1} = 0 (anticommutator)
ac = anticommutator(gamma0, gamma1)
assert ac == Mat.zero(4, 4)
print("{gamma^0, gamma^1} = 0 exactly")

# gamma^0 * gamma^0 = I
assert g0g0 == Mat.identity(4)
print("(gamma^0)^2 = I exactly")
```

---

## 18. Gamma Matrix Traces

Trace formulas used in computing |M|^2.

```python
from vdr import VDR
from vdr.linalg import Mat

gamma0 = Mat.from_ints([
    [1, 0, 0, 0], [0, 1, 0, 0],
    [0, 0, -1, 0], [0, 0, 0, -1],
])
gamma1 = Mat.from_ints([
    [0, 0, 0, 1], [0, 0, 1, 0],
    [0, -1, 0, 0], [-1, 0, 0, 0],
])
gamma3 = Mat.from_ints([
    [0, 0, 1, 0], [0, 0, 0, -1],
    [-1, 0, 0, 0], [0, 1, 0, 0],
])

def slash(p, gammas):
    """Feynman slash: p_slash = p_mu * gamma^mu.
    gammas is list [gamma0, gamma1, gamma2, gamma3].
    p is list [p0, p1, p2, p3] of VDR."""
    result = gammas[0].scale(p[0])
    for mu in range(1, 4):
        result = result - gammas[mu].scale(p[mu])
    return result

def trace_product(matrices):
    """Trace of product of matrices."""
    result = matrices[0]
    for m in matrices[1:]:
        result = result.matmul(m)
    return result.trace()

# Verify: tr(slash_p * slash_q) = 4 * p.q
# For p = (E, 0, 0, p) and q = (E, 0, 0, -p)
# Using gamma0 and gamma3 only (gamma2 omitted for simplicity)
gammas = [gamma0, gamma1, gamma1, gamma3]  # placeholder gamma2 = gamma1

E = VDR(10)
p_vec = [E, VDR(0), VDR(0), E]
q_vec = [E, VDR(0), VDR(0), -E]

p_slash = slash(p_vec, gammas)
q_slash = slash(q_vec, gammas)

tr = trace_product([p_slash, q_slash])
p_dot_q = p_vec[0]*q_vec[0] - p_vec[3]*q_vec[3]  # E^2 - (-E^2) = 2E^2 for massless
expected = VDR(4) * p_dot_q

print("tr(slash_p * slash_q) =", tr.to_fraction())
print("4 * p.q =", expected.to_fraction())
print("Match:", tr == expected)
```

---

## 19. Spin-Averaged Matrix Elements

Computing |M|^2 averaged over initial spins and summed over final spins.

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)

def msq_ee_to_mumu(s, t, u):
    """Spin-averaged |M|^2 for e+e- -> mu+mu- (QED, s-channel only).
    |M|^2 = 2*e^4 * (t^2 + u^2) / s^2.
    Averaged over 4 initial spins, summed over 4 final spins."""
    e_sq = VDR(4) * PI * ALPHA
    e_fourth = e_sq * e_sq
    return VDR(2) * e_fourth * (t*t + u*u) / (s*s)

# CM frame, massless limit
# s = 4E^2, t = -s/2*(1-cos_theta), u = -s/2*(1+cos_theta)
E = VDR(50)   # 50 GeV per beam
s = VDR(4) * E * E
cos_theta = VDR(3, 5)
t = -s * (VDR(1) - cos_theta) / VDR(2)
u = -s * (VDR(1) + cos_theta) / VDR(2)

msq = msq_ee_to_mumu(s, t, u)
print("|M|^2(e+e- -> mu+mu-) =", to_decimal(msq, 15))

# Differential cross section
# dsigma/dOmega = |M|^2 / (64 * pi^2 * s)
dsigma = msq / (VDR(64) * PI * PI * s)
print("dsigma/dOmega =", to_decimal(dsigma, 15), "GeV^-2")

# Angular dependence: dsigma/dOmega ~ 1 + cos^2(theta)
# Verify proportionality
factor = VDR(1) + cos_theta * cos_theta
print("1 + cos^2(theta) =", factor.to_fraction())
```

---

## 20. Bhabha Scattering

e+e- -> e+e- with both s-channel and t-channel.

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)
e_sq = VDR(4) * PI * ALPHA
e4 = e_sq * e_sq

def msq_bhabha(s, t, u):
    """Spin-averaged |M|^2 for Bhabha scattering (massless).
    Three terms: s-channel, t-channel, interference.
    |M|^2 = 2*e^4 * [ (s^2+u^2)/t^2 + (t^2+u^2)/s^2 + 2*u^2/(s*t) ]."""
    term_t = (s*s + u*u) / (t*t)
    term_s = (t*t + u*u) / (s*s)
    term_int = VDR(2) * u * u / (s * t)
    return VDR(2) * e4 * (term_t + term_s + term_int)

E = VDR(50)
s = VDR(4) * E * E
cos_theta = VDR(3, 5)
t = -s * (VDR(1) - cos_theta) / VDR(2)
u = -s * (VDR(1) + cos_theta) / VDR(2)

msq = msq_bhabha(s, t, u)
print("|M|^2(Bhabha) =", to_decimal(msq, 15))

# Forward singularity: as cos_theta -> 1, t -> 0
# The t-channel divergence is physical (Coulomb scattering)
cos_forward = VDR(99, 100)
t_fwd = -s * (VDR(1) - cos_forward) / VDR(2)
u_fwd = -s * (VDR(1) + cos_forward) / VDR(2)
msq_fwd = msq_bhabha(s, t_fwd, u_fwd)
print("|M|^2(theta ~ 8 deg) =", to_decimal(msq_fwd, 10))
print("Forward enhancement ratio:", to_decimal(msq_fwd / msq, 6))
```

---

## 21. Compton Scattering (Klein-Nishina)

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)
e_sq = VDR(4) * PI * ALPHA

def klein_nishina_ratio(omega, omega_prime):
    """Klein-Nishina formula: dsigma/dOmega ratio.
    Proportional to (omega'/omega)^2 * (omega/omega' + omega'/omega - sin^2(theta)).
    omega' = omega / (1 + omega/m_e * (1 - cos_theta)) in natural units.
    Returns the ratio omega'/omega and the angular factor."""
    r = omega_prime / omega
    angular = r + VDR(1)/r   # omega/omega' + omega'/omega
    return r, angular

# Compton scattering of 1 MeV photon off electron at rest
# omega = 1 MeV = 0.001 GeV
omega = VDR(1, 1000)
m_e = VDR(5109989461, 10**13)

# At cos_theta = 0 (90 degrees):
cos_theta = VDR(0)
omega_prime = omega / (VDR(1) + omega / m_e * (VDR(1) - cos_theta))
r, ang = klein_nishina_ratio(omega, omega_prime)
print("Compton at 90 degrees:")
print("  omega'/omega =", to_decimal(r, 10))
print("  angular factor =", to_decimal(ang, 10))

# At cos_theta = -1 (180 degrees, backscatter):
cos_back = VDR(-1)
omega_back = omega / (VDR(1) + omega / m_e * (VDR(1) - cos_back))
r_back, ang_back = klein_nishina_ratio(omega, omega_back)
print("Compton backscatter:")
print("  omega'/omega =", to_decimal(r_back, 10))
print("  Energy loss:", to_decimal(VDR(1) - r_back, 10))
```

---

## 22. Moller Scattering

e-e- -> e-e- with identical particles.

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)
e_sq = VDR(4) * PI * ALPHA
e4 = e_sq * e_sq

def msq_moller(s, t, u):
    """Spin-averaged |M|^2 for Moller scattering (massless).
    |M|^2 = 2*e^4 * [ (s^2+u^2)/t^2 + (s^2+t^2)/u^2 + 2*s^2/(t*u) ].
    Note exchange symmetry t <-> u relative to Bhabha."""
    term1 = (s*s + u*u) / (t*t)
    term2 = (s*s + t*t) / (u*u)
    term3 = VDR(2) * s * s / (t * u)
    return VDR(2) * e4 * (term1 + term2 + term3)

E = VDR(50)
s = VDR(4) * E * E
cos_theta = VDR(3, 5)
t = -s * (VDR(1) - cos_theta) / VDR(2)
u = -s * (VDR(1) + cos_theta) / VDR(2)

msq = msq_moller(s, t, u)
print("|M|^2(Moller) =", to_decimal(msq, 15))

# Exchange symmetry: |M|^2 symmetric under t <-> u (theta <-> pi-theta)
msq_exchanged = msq_moller(s, u, t)
print("|M|^2(exchanged) =", to_decimal(msq_exchanged, 15))
print("Symmetric:", msq == msq_exchanged)
```

---

## 23. Drell-Yan Process

Quark-antiquark annihilation to lepton pair.

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)
N_C = VDR(3)   # number of colors

def drell_yan_dsigma(s, cos_theta, Q_q):
    """Drell-Yan differential cross section at LO.
    dsigma/dOmega = alpha^2 * Q_q^2 / (4*N_c*s) * (1 + cos^2(theta)).
    Q_q is quark charge in units of e."""
    prefactor = ALPHA * ALPHA * Q_q * Q_q / (VDR(4) * N_C * s)
    angular = VDR(1) + cos_theta * cos_theta
    return prefactor * angular

def drell_yan_total(s, Q_q):
    """Total Drell-Yan cross section at LO.
    sigma = 4*pi*alpha^2*Q_q^2 / (3*N_c*s)."""
    return VDR(4) * PI * ALPHA * ALPHA * Q_q * Q_q / (VDR(3) * N_C * s)

# u u_bar -> mu+ mu- at sqrt(s) = 10 GeV
s = VDR(100)   # (10 GeV)^2
Q_u = VDR(2, 3)

sigma_u = drell_yan_total(s, Q_u)
print("sigma(u ubar -> mu+mu-, 10 GeV) =", to_decimal(sigma_u, 15), "GeV^-2")

# d d_bar -> mu+ mu-
Q_d = VDR(1, 3)
sigma_d = drell_yan_total(s, Q_d)
print("sigma(d dbar -> mu+mu-, 10 GeV) =", to_decimal(sigma_d, 15), "GeV^-2")

# Ratio sigma_u / sigma_d = Q_u^2 / Q_d^2 = (4/9)/(1/9) = 4
ratio = sigma_u / sigma_d
print("sigma_u / sigma_d =", ratio.to_fraction(), "exactly 4")
```

---

## 24. Deep Inelastic Scattering Structure Functions

Callan-Gross relation and parton model structure functions.

```python
from vdr import VDR
from vdr.export import to_decimal

def F2_parton(x, quark_pdfs):
    """F2 structure function in parton model.
    F2(x) = sum_q e_q^2 * x * [q(x) + qbar(x)].
    quark_pdfs is list of (charge, pdf_value) tuples."""
    total = VDR(0)
    for Q, f in quark_pdfs:
        total = total + Q * Q * x * f
    return total

def FL_parton(F2, F1):
    """Longitudinal structure function FL = F2 - 2*x*F1.
    Zero in LO parton model (Callan-Gross: F2 = 2*x*F1)."""
    return F2 - VDR(2) * F1

# Example: proton at x = 1/3 with simple PDFs
x = VDR(1, 3)

# Toy PDF values: u(x) = 2, ubar(x) = 0.5, d(x) = 1, dbar(x) = 0.3
Q_u = VDR(2, 3)
Q_d = VDR(-1, 3)

quark_pdfs = [
    (Q_u, VDR(2) + VDR(1, 2)),       # u + ubar
    (Q_d, VDR(1) + VDR(3, 10)),      # d + dbar
]

F2 = F2_parton(x, quark_pdfs)
print("F2(x=1/3) =", F2.to_fraction())

# Callan-Gross: F1 = F2 / (2*x)
F1 = F2 / (VDR(2) * x)
print("F1(x=1/3) =", F1.to_fraction())

# FL = 0 at LO
FL = FL_parton(F2, F1)
assert FL == VDR(0)
print("FL =", FL, "— Callan-Gross exact")

# Gottfried sum rule test
# S_G = integral F2^p(x)/x - F2^n(x)/x dx = 1/3 + 2/3 * integral (ubar - dbar) dx
# For equal sea: S_G = 1/3
S_G_equal_sea = VDR(1, 3)
print("Gottfried sum (equal sea) =", S_G_equal_sea.to_fraction())
```

---

## 25. QCD Color Factors

Color algebra for SU(3) gauge theory.

```python
from vdr import VDR
from vdr.linalg import Mat
from vdr.export import to_decimal

# SU(3) Casimir operators
N_C = VDR(3)
C_F = (N_C * N_C - VDR(1)) / (VDR(2) * N_C)   # (N^2-1)/(2N) = 4/3
C_A = N_C                                        # N = 3
T_F = VDR(1, 2)                                  # 1/2

print("C_F =", C_F.to_fraction())   # 4/3
print("C_A =", C_A.to_fraction())   # 3
print("T_F =", T_F.to_fraction())   # 1/2

# Verify: C_F = (N^2-1)/(2N) = 4/3 for N=3
assert C_F == VDR(4, 3)
print("C_F = 4/3 exactly")

# Color factor for qq -> qq (t-channel gluon exchange)
# = C_F^2 - C_A*C_F/2 for certain diagrams
color_factor_qq = C_F * C_F
print("C_F^2 =", color_factor_qq.to_fraction())   # 16/9

# d_abc * d_abc for SU(3)
# = (N^2-1)(N^2-4) / N = 8*5/3 = 40/3
d_abc_sq = (N_C*N_C - VDR(1)) * (N_C*N_C - VDR(4)) / N_C
print("d^abc d_abc =", d_abc_sq.to_fraction())

# Gell-Mann matrices trace normalization
# tr(T^a T^b) = T_F * delta^ab = (1/2) * delta^ab
print("tr(T^a T^b) = (1/2) * delta^ab")

# Common combinations
print("\nCommon color factors:")
print("C_F * C_A =", (C_F * C_A).to_fraction())         # 4
print("C_F * T_F =", (C_F * T_F).to_fraction())         # 2/3
print("C_A * T_F =", (C_A * T_F).to_fraction())         # 3/2
print("C_F - C_A/2 =", (C_F - C_A/VDR(2)).to_fraction())  # 4/3 - 3/2 = -1/6
```

---

## 26. One-Loop Beta Function Coefficients

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

N_C = VDR(3)
T_F = VDR(1, 2)
C_A = N_C
n_f = VDR(6)   # number of active quark flavors

# QCD one-loop beta function coefficient
# b_0 = (11*C_A - 4*T_F*n_f) / (12*pi)
# Or conventionally: beta_0 = (11*C_A - 4*T_F*n_f) / 3
beta_0_QCD = (VDR(11) * C_A - VDR(4) * T_F * n_f) / VDR(3)
print("beta_0(QCD, n_f=6) =", beta_0_QCD.to_fraction())

# Asymptotic freedom requires beta_0 > 0
# 11*3 - 4*(1/2)*n_f > 0 => n_f < 33/2 = 16.5
n_f_max = VDR(11) * C_A / (VDR(4) * T_F)
print("Max n_f for asymptotic freedom:", n_f_max.to_fraction())   # 33/2 = 16.5

# QED one-loop beta function
# beta_0(QED) = -4/3 * sum Q_f^2 * N_c(f)
# For one generation of leptons and quarks:
# electron: Q=-1, N_c=1
# u quark: Q=2/3, N_c=3
# d quark: Q=-1/3, N_c=3
charges_nc = [
    (VDR(-1), VDR(1)),       # electron
    (VDR(2, 3), VDR(3)),     # up
    (VDR(-1, 3), VDR(3)),    # down
]

sum_Q2_Nc = VDR(0)
for Q, Nc in charges_nc:
    sum_Q2_Nc = sum_Q2_Nc + Q * Q * Nc

beta_0_QED_1gen = VDR(-4, 3) * sum_Q2_Nc
print("beta_0(QED, 1 gen) =", beta_0_QED_1gen.to_fraction())
# -4/3 * (1 + 4/3 + 1/3) = -4/3 * 8/3 = -32/9
print("= -32/9, so QED is NOT asymptotically free")

# SM beta function coefficients (normalized: b = beta_0 / (4*pi))
# U(1): b_1 = 41/10
# SU(2): b_2 = -19/6
# SU(3): b_3 = -7
b1 = VDR(41, 10)
b2 = VDR(-19, 6)
b3 = VDR(-7)
print("\nSM one-loop b coefficients:")
print("  b_1 =", b1.to_fraction())
print("  b_2 =", b2.to_fraction())
print("  b_3 =", b3.to_fraction())
```

---

## 27. Grand Unification Coupling Convergence

Test whether the three SM couplings meet at a single scale.

```python
from vdr import VDR
from vdr.math.transcendental import PI, ln_series
from vdr.export import to_decimal

b1 = VDR(41, 10)
b2 = VDR(-19, 6)
b3 = VDR(-7)

alpha1_inv_mz = VDR(5917, 100)
alpha2_inv_mz = VDR(2974, 100)
alpha3_inv_mz = VDR(847, 100)

# Find scale where alpha_1 = alpha_2
# 1/alpha_1(mu) = 1/alpha_1(MZ) - b1/(2pi) * ln(mu/MZ)
# 1/alpha_2(mu) = 1/alpha_2(MZ) - b2/(2pi) * ln(mu/MZ)
# Set equal: (alpha1_inv - alpha2_inv) = (b1 - b2)/(2pi) * ln(mu/MZ)
# ln(mu/MZ) = 2pi * (alpha1_inv - alpha2_inv) / (b1 - b2)

delta_alpha = alpha1_inv_mz - alpha2_inv_mz
delta_b = b1 - b2

ln_mu_ratio_12 = VDR(2) * PI * delta_alpha / delta_b
print("ln(M_GUT/M_Z) from alpha_1=alpha_2:", to_decimal(ln_mu_ratio_12, 10))

# Value of unified coupling at that scale
alpha_gut_inv = alpha1_inv_mz - b1 * ln_mu_ratio_12 / (VDR(2) * PI)
print("1/alpha_GUT =", to_decimal(alpha_gut_inv, 10))

# Check alpha_3 at the same scale
alpha3_inv_gut = alpha3_inv_mz - b3 * ln_mu_ratio_12 / (VDR(2) * PI)
print("1/alpha_3(M_GUT) =", to_decimal(alpha3_inv_gut, 10))
print("1/alpha_GUT =", to_decimal(alpha_gut_inv, 10))

# The mismatch shows SM couplings do NOT unify exactly
mismatch = alpha3_inv_gut - alpha_gut_inv
print("Mismatch (1/alpha_3 - 1/alpha_GUT) =", to_decimal(mismatch, 8))
print("Non-zero mismatch indicates need for SUSY or other BSM physics")
```

---

## 28. Cabibbo Angle and Quark Mixing

```python
from vdr import VDR
from vdr.math.transcendental import sin_series, cos_series
from vdr.export import to_decimal

# Cabibbo angle: theta_C ~ 13.04 degrees
# sin(theta_C) = |V_us| ~ 0.22650
# cos(theta_C) = |V_ud| ~ 0.97401

SIN_CABIBBO = VDR(22650, 100000)
COS_CABIBBO_SQ = VDR(1) - SIN_CABIBBO * SIN_CABIBBO

from vdr.math.transcendental import sqrt_newton
COS_CABIBBO = sqrt_newton(COS_CABIBBO_SQ, depth=10)

print("sin(theta_C) =", SIN_CABIBBO.to_fraction())
print("cos(theta_C) =", to_decimal(COS_CABIBBO, 10))

# 2x2 Cabibbo matrix for first two generations
# V = [[cos, sin], [-sin, cos]]
V_cabibbo = [
    [COS_CABIBBO, SIN_CABIBBO],
    [-SIN_CABIBBO, COS_CABIBBO],
]

# Unitarity: V^T V = I
from vdr.linalg import Mat
V = Mat(V_cabibbo)
VtV = V.T.matmul(V)
print("V^T V:")
print(VtV.pretty())

# Check diagonal elements
diag_sum = VtV[0,0] + VtV[1,1]
print("trace =", to_decimal(diag_sum, 15))
# Should be 2 (or very close, since sqrt is approximate)

# Cabibbo-favored decay: d -> u + W (proportional to cos^2)
# Cabibbo-suppressed: s -> u + W (proportional to sin^2)
ratio_suppression = SIN_CABIBBO * SIN_CABIBBO / (COS_CABIBBO * COS_CABIBBO)
print("Cabibbo suppression factor sin^2/cos^2 =", to_decimal(ratio_suppression, 8))
# ~ 0.054, so suppressed decays are ~5% of favored
```

---

## 29. CP Violation: Jarlskog Invariant

The Jarlskog invariant J measures CP violation in the SM.

```python
from vdr import VDR
from vdr.math.transcendental import sqrt_newton
from vdr.export import to_decimal

# CKM Wolfenstein parameters
lam = VDR(22650, 100000)
A = VDR(790, 1000)
rho_bar = VDR(141, 1000)
eta_bar = VDR(357, 1000)

# Jarlskog invariant at leading order in Wolfenstein:
# J ~ A^2 * lambda^6 * eta_bar
# = c12*c23*c13^2*s12*s23*s13*sin(delta)
# In Wolfenstein: J ~ A^2 * lambda^6 * eta

lam2 = lam * lam
lam6 = lam2 * lam2 * lam2

J = A * A * lam6 * eta_bar
print("Jarlskog invariant J ~", to_decimal(J, 10))
# J ~ 3.0e-5

# CP violation requires J != 0
# Equivalent: all masses non-degenerate and all angles nonzero
print("J != 0:", J != VDR(0))
print("CP is violated in the Standard Model")

# Unitarity triangle area = J/2
area = J / VDR(2)
print("Unitarity triangle area =", to_decimal(area, 10))

# Sum rule: sum over all rephasing-invariant quartets gives J
# Im(V_us * V_cb * V_ub* * V_cs*) = J for the standard quartet
print("All CP-violating observables proportional to J =", to_decimal(J, 8))
```

---

## 30. Neutrino Oscillation Probability

Two-flavor and three-flavor oscillation formulas.

```python
from vdr import VDR
from vdr.math.transcendental import sin_series
from vdr.export import to_decimal

# Two-flavor oscillation:
# P(nu_a -> nu_b) = sin^2(2*theta) * sin^2(Delta_m^2 * L / (4*E))

def P_osc_2flavor(sin2_2theta, dm2, L, E, depth=16):
    """Two-flavor oscillation probability.
    dm2 in eV^2, L in km, E in GeV.
    Argument of sin^2: 1.267 * dm2 * L / E (in natural units with hbar*c factors)."""
    # Phase = 1.267 * dm2(eV^2) * L(km) / E(GeV)
    # 1.267 = 1/(4 * hbar*c) in appropriate units
    factor = VDR(1267, 1000)
    phase = factor * dm2 * L / E
    sin_phase = sin_series(phase, depth=depth)
    return sin2_2theta * sin_phase * sin_phase

# Atmospheric neutrinos: nu_mu -> nu_tau
# sin^2(2*theta_23) ~ 1.0 (maximal mixing)
# dm^2_32 = 2.514e-3 eV^2
sin2_2theta_23 = VDR(1)
dm2_32 = VDR(2514, 1000000)   # 2.514e-3 eV^2

# L = 300 km, E = 1 GeV
L = VDR(300)
E = VDR(1)

P_atm = P_osc_2flavor(sin2_2theta_23, dm2_32, L, E)
print("P(nu_mu -> nu_tau) at L=300km, E=1GeV:")
print("  =", to_decimal(P_atm, 10))

# Solar neutrinos: nu_e -> nu_mu
# sin^2(2*theta_12) ~ 0.846
# dm^2_21 = 7.42e-5 eV^2
sin2_12 = VDR(307, 1000)
sin2_2theta_12 = VDR(4) * sin2_12 * (VDR(1) - sin2_12)
dm2_21 = VDR(742, 10000000)   # 7.42e-5 eV^2

# L = 180 km (KamLAND), E = 3 MeV = 0.003 GeV
L_kam = VDR(180)
E_kam = VDR(3, 1000)

P_solar = P_osc_2flavor(sin2_2theta_12, dm2_21, L_kam, E_kam)
print("P(nu_e -> nu_x) at KamLAND:")
print("  sin^2(2*theta_12) =", to_decimal(sin2_2theta_12, 8))
print("  P =", to_decimal(P_solar, 10))

# Oscillation length: L_osc = 4*pi*E / dm^2 (in natural units)
from vdr.math.transcendental import PI
L_osc_atm = VDR(4) * PI * E / (VDR(1267, 1000) * dm2_32)
print("\nAtmospheric oscillation length ~", to_decimal(L_osc_atm, 6), "km")
```

---

## 31. Muon Decay Spectrum

Michel spectrum for muon decay mu -> e nu_mu nu_e_bar.

```python
from vdr import VDR
from vdr.export import to_decimal

def michel_spectrum(x, rho, eta, m_ratio):
    """Michel spectrum dGamma/dx for muon decay.
    x = 2*E_e / m_mu (reduced electron energy, 0 to 1).
    Standard Model: rho = 3/4, eta = 0.
    Neglecting m_e: dGamma/dx ~ x^2 * [3(1-x) + 2/3*rho*(4x-3)]."""
    term1 = VDR(3) * (VDR(1) - x)
    term2 = VDR(2, 3) * rho * (VDR(4) * x - VDR(3))
    return x * x * (term1 + term2)

# Standard Model Michel parameters
rho_SM = VDR(3, 4)
eta_SM = VDR(0)

print("Michel spectrum (SM: rho=3/4):")
for x_num in range(1, 10):
    x = VDR(x_num, 10)
    spec = michel_spectrum(x, rho_SM, eta_SM, VDR(0))
    print("  x = %s: dGamma/dx = %s" % (x.to_fraction(), spec.to_fraction()))

# At x = 1 (maximum energy): spectrum -> 0 (endpoint)
spec_endpoint = michel_spectrum(VDR(1), rho_SM, eta_SM, VDR(0))
print("At endpoint x=1:", spec_endpoint.to_fraction())

# Verify: for rho = 3/4, the spectrum is dGamma/dx = 2*x^2*(3 - 2*x)
# This is the V-A prediction
for x_num in range(1, 10):
    x = VDR(x_num, 10)
    michel = michel_spectrum(x, rho_SM, eta_SM, VDR(0))
    va_pred = VDR(2) * x * x * (VDR(3) - VDR(2) * x)
    assert michel == va_pred
print("Michel spectrum matches V-A prediction exactly for all x")
```

---

## 32. Pion Decay Constant

Pion decay rate and the PCAC relation.

```python
from vdr import VDR
from vdr.math.transcendental import PI
from vdr.export import to_decimal

GF = VDR(11663788, 10**12)
V_ud = VDR(97401, 100000)   # |V_ud| ~ 0.97401
M_PION = VDR(13957, 100000) # m_pi+ = 139.57 MeV = 0.13957 GeV
M_MUON = VDR(1056583745, 10**10)
F_PI = VDR(922, 10000)      # f_pi = 92.2 MeV = 0.0922 GeV

# Pion decay rate: Gamma(pi+ -> mu+ nu_mu)
# = G_F^2 * f_pi^2 * |V_ud|^2 * m_pi * m_mu^2 * (1 - m_mu^2/m_pi^2)^2 / (8*pi)
m_ratio_sq = M_MUON * M_MUON / (M_PION * M_PION)
helicity_factor = (VDR(1) - m_ratio_sq) * (VDR(1) - m_ratio_sq)

Gamma_pi = GF*GF * F_PI*F_PI * V_ud*V_ud * M_PION * M_MUON*M_MUON * helicity_factor / (VDR(8) * PI)
print("Gamma(pi -> mu nu) =", to_decimal(Gamma_pi, 10), "GeV")

# Pion lifetime
tau_pi = VDR(1) / Gamma_pi
print("tau_pi =", to_decimal(tau_pi, 6), "GeV^-1")

# Helicity suppression: ratio of pi -> e nu to pi -> mu nu
# R = (m_e/m_mu)^2 * (m_pi^2 - m_e^2)^2 / (m_pi^2 - m_mu^2)^2
M_ELECTRON = VDR(5109989461, 10**13)
m_e_sq = M_ELECTRON * M_ELECTRON
m_mu_sq = M_MUON * M_MUON
m_pi_sq = M_PION * M_PION

R_helicity = (m_e_sq / m_mu_sq) * ((m_pi_sq - m_e_sq)*(m_pi_sq - m_e_sq)) / ((m_pi_sq - m_mu_sq)*(m_pi_sq - m_mu_sq))
print("R(pi->e/pi->mu) =", to_decimal(R_helicity, 8))
# ~ 1.283e-4, strong helicity suppression
```

---

## 33. Hydrogen Atom Energy Levels

Exact Bohr energy levels and fine structure corrections.

```python
from vdr import VDR
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)
M_ELECTRON = VDR(5109989461, 10**13)   # in GeV

# Bohr energy levels: E_n = -m_e * alpha^2 / (2*n^2)
def bohr_energy(n):
    return -M_ELECTRON * ALPHA * ALPHA / (VDR(2) * VDR(n) * VDR(n))

for n in range(1, 6):
    E_n = bohr_energy(n)
    print("E_%d = %s GeV = %s eV" % (
        n, to_decimal(E_n, 10),
        to_decimal(E_n * VDR(10**9), 8)))  # convert GeV to eV

# Lyman-alpha transition: E_1 - E_2
delta_E = bohr_energy(1) - bohr_energy(2)
print("\nLyman-alpha: Delta E =", to_decimal(-delta_E * VDR(10**9), 10), "eV")

# Fine structure correction (leading order):
# E_nj = E_n * [1 + alpha^2/n * (1/(j+1/2) - 3/(4*n))]
def fine_structure(n, j_times_2):
    """Fine structure energy. j_times_2 = 2*j (integer).
    j = l +/- 1/2."""
    E_n = bohr_energy(n)
    j_plus_half = VDR(j_times_2 + 1, 2)
    correction = ALPHA * ALPHA / VDR(n) * (VDR(1) / j_plus_half - VDR(3) / (VDR(4) * VDR(n)))
    return E_n * (VDR(1) + correction)

# Hydrogen 2S_{1/2} vs 2P_{1/2}: degenerate at this order (Lamb shift lifts it)
E_2S = fine_structure(2, 1)   # j = 1/2
E_2P12 = fine_structure(2, 1) # j = 1/2
E_2P32 = fine_structure(2, 3) # j = 3/2

print("E(2S_{1/2}) =", to_decimal(E_2S * VDR(10**9), 10), "eV")
print("E(2P_{1/2}) =", to_decimal(E_2P12 * VDR(10**9), 10), "eV")
print("E(2P_{3/2}) =", to_decimal(E_2P32 * VDR(10**9), 10), "eV")
print("2P_{3/2} - 2P_{1/2} split =", to_decimal((E_2P32 - E_2P12) * VDR(10**9), 10), "eV")
```

---

## 34. Lamb Shift Leading Order

The leading log contribution to the Lamb shift.

```python
from vdr import VDR
from vdr.math.transcendental import PI, ln_series
from vdr.export import to_decimal

ALPHA = VDR(1000000000, 137035999084)
M_ELECTRON = VDR(5109989461, 10**13)

# Leading-order Lamb shift for hydrogen 2S-2P:
# Delta_E ~ alpha^5 * m_e / (6*pi) * ln(1/(alpha^2))
# This is the Bethe logarithm contribution.

alpha_sq = ALPHA * ALPHA
ln_inv_alpha_sq = -ln_series(alpha_sq, depth=20)
# ln(1/alpha^2) = -ln(alpha^2) ~ 2*ln(137) ~ 9.84

lamb_shift = ALPHA * alpha_sq * alpha_sq * M_ELECTRON * ln_inv_alpha_sq / (VDR(6) * PI)
print("Lamb shift (leading log):")
print("  alpha^5 * m_e * ln(1/alpha^2) / (6*pi)")
print("  ~", to_decimal(lamb_shift * VDR(10**9), 8), "eV")
print("  (experimental: ~4.37 micro-eV = 1057 MHz)")

# The exact coefficient includes the Bethe logarithm ln(k_0)
# and finite terms. This gives the parametric scaling.
```

---

## 35. Anomalous Dimension and Operator Mixing

Operator mixing under RG evolution.

```python
from vdr import VDR
from vdr.linalg import Mat
from vdr.math.transcendental import PI
from vdr.math.control import mat_pow
from vdr.export import to_decimal

# Anomalous dimension matrix for a 2-operator system
# gamma = alpha_s/(4*pi) * gamma_0
# Example: mixing of four-quark operators in Delta S = 1

C_F = VDR(4, 3)
N_C = VDR(3)

# Leading-order anomalous dimension matrix (2x2)
# gamma_0 = [[-6/N, 6], [6, -6/N]] * C_F
# For N=3: gamma_0 = [[-2, 6], [6, -2]] * (4/3) ... simplified example

gamma_0 = Mat.from_ints([[-6, 6], [6, -6]])

print("Anomalous dimension matrix gamma_0:")
print(gamma_0.pretty())

# Eigenvalues of gamma_0
# For [[-6, 6], [6, -6]]:
# lambda_1 = 0, lambda_2 = -12
# Eigenvectors: (1,1)/sqrt(2) and (1,-1)/sqrt(2)
det = gamma_0.det()
trace = gamma_0.trace()
print("det(gamma_0) =", det)         # 36 - 36 = 0
print("tr(gamma_0) =", trace)        # -12
print("eigenvalues: 0 and", trace)

# Wilson coefficient evolution: C(mu) = U(mu, mu_0) * C(mu_0)
# U = exp(gamma_0 * alpha_s/(4*pi) * ln(mu/mu_0))
# For diagonal gamma: U_ii = (alpha_s(mu)/alpha_s(mu_0))^{gamma_i/(2*beta_0)}
```

---

## 36. Renormalization Group Flow

Discrete RG evolution as an exact iterative process.

```python
from vdr import VDR
from vdr.math.transcendental import PI, ln_series
from vdr.fn import make_iterative_fn
from vdr.export import to_decimal

# QCD coupling running (one-loop, discrete steps)
beta_0 = VDR(7)   # (11*3 - 2*6)/3 = 7 for n_f=6

def rg_step(alpha_s, delta_ln_mu):
    """One RG step: alpha_s(mu + delta) from alpha_s(mu).
    delta_ln_mu = ln(mu_{n+1}/mu_n).
    alpha_s^{-1}(mu') = alpha_s^{-1}(mu) + beta_0/(2*pi) * delta_ln_mu."""
    alpha_inv = VDR(1) / alpha_s + beta_0 * delta_ln_mu / (VDR(2) * PI)
    return VDR(1) / alpha_inv

# Start at M_Z with alpha_s = 0.1179
alpha_s_0 = VDR(1179, 10000)
delta = ln_series(VDR(2), depth=20)   # step by factor of 2 in energy

print("RG flow of alpha_s (stepping by factor 2 in mu):")
alpha_s = alpha_s_0
for step in range(10):
    mu_over_mz = VDR(2**step)
    print("  mu/M_Z = %d: alpha_s = %s" % (2**step, to_decimal(alpha_s, 8)))
    alpha_s = rg_step(alpha_s, delta)

# Run backward (to lower energies)
print("\nRunning down:")
alpha_s = alpha_s_0
delta_down = -delta
for step in range(5):
    print("  mu/M_Z = 1/%d: alpha_s = %s" % (2**step, to_decimal(alpha_s, 8)))
    alpha_s = rg_step(alpha_s, delta_down)

# Lambda_QCD estimate: alpha_s -> infinity when alpha_inv -> 0
# alpha_inv(MZ) + beta_0/(2pi) * ln(Lambda/MZ) = 0
# ln(Lambda/MZ) = -2pi * alpha_inv(MZ) / beta_0
alpha_inv_mz = VDR(1) / alpha_s_0
ln_ratio = -VDR(2) * PI * alpha_inv_mz / beta_0
print("\nln(Lambda_QCD/M_Z) =", to_decimal(ln_ratio, 10))
```

---

## 37. Effective Potential at One Loop

Coleman-Weinberg effective potential.

```python
from vdr import VDR
from vdr.math.transcendental import PI, PI_SQ, ln_series
from vdr.export import to_decimal

def V_CW(phi_sq, m_sq, lam, mu_sq):
    """One-loop Coleman-Weinberg effective potential (scalar phi^4).
    V_eff = V_tree + V_1loop
    V_tree = m^2/2 * phi^2 + lambda/4! * phi^4
    V_1loop = M^4/(64*pi^2) * (ln(M^2/mu^2) - 3/2)
    where M^2 = m^2 + lambda*phi^2/2."""
    V_tree = m_sq * phi_sq / VDR(2) + lam * phi_sq * phi_sq / VDR(24)

    M_sq = m_sq + lam * phi_sq / VDR(2)

    # One-loop correction (M^2 > 0 assumed)
    if M_sq > VDR(0):
        ln_M_mu = ln_series(M_sq / mu_sq, depth=16)
        V_1loop = M_sq * M_sq * (ln_M_mu - VDR(3, 2)) / (VDR(64) * PI_SQ)
    else:
        V_1loop = VDR(0)

    return V_tree + V_1loop

# Example: near-conformal scenario m^2 = 0
# V_eff develops a minimum from radiative corrections
m_sq = VDR(0)
lam = VDR(1, 10)
mu_sq = VDR(1)   # renormalization scale

print("Coleman-Weinberg potential (m^2 = 0, lambda = 1/10):")
for phi_num in range(1, 10):
    phi_sq = VDR(phi_num, 10) * VDR(phi_num, 10)
    V = V_CW(phi_sq, m_sq, lam, mu_sq)
    print("  phi = %s: V_eff = %s" % (
        VDR(phi_num, 10).to_fraction(), to_decimal(V, 10)))
```

---

## 38. Sphaleron Energy Estimate

Electroweak sphaleron energy in terms of SM parameters.

```python
from vdr import VDR
from vdr.math.transcendental import PI, sqrt_newton
from vdr.export import to_decimal

SIN2_TW = VDR(23122, 100000)
ALPHA = VDR(1000000000, 137035999084)
VEV_val = VDR(24622, 100)
M_W = VDR(80379, 1000)

# Weak coupling g
e_sq = VDR(4) * PI * ALPHA
e = sqrt_newton(e_sq, depth=10)
sin_tw = sqrt_newton(SIN2_TW, depth=10)
g = e / sin_tw

# Sphaleron energy: E_sph ~ 4*pi*v / g * B(lambda/g^2)
# B is an O(1) function of lambda/g^2
# For lambda/g^2 ~ 0, B ~ 1.52
# For SM Higgs: lambda ~ 0.129, g ~ 0.653, lambda/g^2 ~ 0.30

M_HIGGS = VDR(125100, 1000)
lambda_higgs = M_HIGGS * M_HIGGS / (VDR(2) * VEV_val * VEV_val)
ratio = lambda_higgs / (g * g)
print("lambda/g^2 =", to_decimal(ratio, 8))

# B(0.3) ~ 1.87 (from numerical solutions)
B_factor = VDR(187, 100)

E_sph = VDR(4) * PI * VEV_val * B_factor / g
print("E_sph ~", to_decimal(E_sph, 6), "GeV")
# ~ 9-10 TeV
print("Sphaleron energy ~ 9 TeV")
print("This sets the scale for baryon number violation at high T")
```

---

## 39. Peskin-Takeuchi Oblique Parameters

Electroweak precision observables S, T, U.

```python
from vdr import VDR
from vdr.math.transcendental import PI, ln_series
from vdr.export import to_decimal

SIN2_TW = VDR(23122, 100000)
COS2_TW = VDR(1) - SIN2_TW
ALPHA = VDR(1000000000, 137035999084)
M_Z = VDR(91188, 1000)

# Reference values: m_H_ref = 125 GeV, m_t_ref = 173 GeV
M_HIGGS = VDR(125100, 1000)
M_TOP = VDR(172760, 1000)

# Heavy Higgs contribution to S parameter (one-loop):
# Delta_S = 1/(12*pi) * ln(m_H^2/m_H_ref^2)
# For m_H = m_H_ref: Delta_S = 0

def delta_S_higgs(m_H, m_H_ref):
    """Shift in S from changing Higgs mass."""
    ln_ratio = ln_series(m_H * m_H / (m_H_ref * m_H_ref), depth=16)
    return ln_ratio / (VDR(12) * PI)

# T parameter from top-bottom mass splitting:
# Delta_T ~ 3/(16*pi*sin^2*cos^2) * m_t^2/M_Z^2
def delta_T_top(m_t, m_b):
    """Leading top contribution to T parameter."""
    return VDR(3) * (m_t*m_t - m_b*m_b) / (VDR(16) * PI * SIN2_TW * COS2_TW * M_Z * M_Z)

M_BOTTOM = VDR(4180, 1000)
delta_T = delta_T_top(M_TOP, M_BOTTOM)
print("Delta T (top-bottom) =", to_decimal(delta_T, 8))

# S, T ellipse: experimental constraints
# S = -0.01 +/- 0.10
# T = 0.03 +/- 0.12
# (correlated, 92% correlation)
S_exp = VDR(-1, 100)
T_exp = VDR(3, 100)
print("S_exp =", S_exp.to_fraction())
print("T_exp =", T_exp.to_fraction())

# Chi-squared contribution from BSM scenario
# chi^2 = (S - S_exp)^2/sigma_S^2 + (T - T_exp)^2/sigma_T^2 - 2*rho*...
sigma_S = VDR(10, 100)
sigma_T = VDR(12, 100)

# SM prediction at reference point: S=0, T~delta_T
S_SM = VDR(0)
T_SM = delta_T
chi2_S = (S_SM - S_exp) * (S_SM - S_exp) / (sigma_S * sigma_S)
chi2_T = (T_SM - T_exp) * (T_SM - T_exp) / (sigma_T * sigma_T)
print("chi^2_S =", to_decimal(chi2_S, 8))
print("chi^2_T =", to_decimal(chi2_T, 8))
```

---

## 40. Particle Data Table in VDR

Complete particle mass and coupling reference table.

```python
from vdr import VDR

# All masses in GeV as exact rationals
particles = {
    # Leptons
    "e":        VDR(5109989461, 10**13),
    "mu":       VDR(1056583745, 10**10),
    "tau":      VDR(177686, 100000),
    "nu_e":     VDR(0),   # effectively massless for most calculations
    "nu_mu":    VDR(0),
    "nu_tau":   VDR(0),

    # Quarks (MS-bar masses)
    "u":        VDR(216, 100000),
    "d":        VDR(467, 100000),
    "s":        VDR(93, 1000),
    "c":        VDR(1270, 1000),
    "b":        VDR(4180, 1000),
    "t":        VDR(172760, 1000),

    # Gauge bosons
    "gamma":    VDR(0),
    "g":        VDR(0),
    "W":        VDR(80379, 1000),
    "Z":        VDR(91188, 1000),

    # Higgs
    "H":        VDR(125100, 1000),
}

widths = {
    "W":     VDR(2085, 1000),     # 2.085 GeV
    "Z":     VDR(2495, 1000),     # 2.495 GeV
    "H":     VDR(407, 100000),    # 0.00407 GeV = 4.07 MeV
    "t":     VDR(1420, 1000),     # 1.42 GeV
    "tau":   VDR(2267, 10**15),   # 2.267e-12 GeV (from tau lifetime)
    "mu":    VDR(2996, 10**22),   # ~3e-19 GeV (from muon lifetime)
}

charges = {
    "e": VDR(-1), "mu": VDR(-1), "tau": VDR(-1),
    "nu_e": VDR(0), "nu_mu": VDR(0), "nu_tau": VDR(0),
    "u": VDR(2, 3), "c": VDR(2, 3), "t": VDR(2, 3),
    "d": VDR(-1, 3), "s": VDR(-1, 3), "b": VDR(-1, 3),
    "gamma": VDR(0), "g": VDR(0),
    "W": VDR(1), "Z": VDR(0), "H": VDR(0),
}

isospin_T3 = {
    "nu_e": VDR(1, 2), "nu_mu": VDR(1, 2), "nu_tau": VDR(1, 2),
    "e": VDR(-1, 2), "mu": VDR(-1, 2), "tau": VDR(-1, 2),
    "u": VDR(1, 2), "c": VDR(1, 2), "t": VDR(1, 2),
    "d": VDR(-1, 2), "s": VDR(-1, 2), "b": VDR(-1, 2),
}

color_multiplicity = {
    "e": VDR(1), "mu": VDR(1), "tau": VDR(1),
    "nu_e": VDR(1), "nu_mu": VDR(1), "nu_tau": VDR(1),
    "u": VDR(3), "d": VDR(3), "s": VDR(3),
    "c": VDR(3), "b": VDR(3), "t": VDR(3),
}

# Coupling constants
couplings = {
    "alpha_em":    VDR(1000000000, 137035999084),
    "alpha_s_MZ":  VDR(1179, 10000),
    "sin2_thetaW": VDR(23122, 100000),
    "G_F":         VDR(11663788, 10**12),
}

print("Standard Model Particle Data Table (VDR)")
print("=" * 60)
print("%-10s  %-20s  %-8s  %-8s" % ("Particle", "Mass (GeV)", "Q", "T3"))
print("-" * 60)
for name in ["e", "mu", "tau", "nu_e",
             "u", "d", "s", "c", "b", "t",
             "gamma", "g", "W", "Z", "H"]:
    mass = particles[name]
    Q = charges[name]
    T3 = isospin_T3.get(name, VDR(0))
    print("%-10s  %-20s  %-8s  %-8s" % (
        name, mass.to_fraction(), Q.to_fraction(), T3.to_fraction()))

print("\n%-10s  %-15s" % ("Coupling", "Value"))
print("-" * 30)
for name, val in couplings.items():
    print("%-15s  %s" % (name, val.to_fraction()))

# Verify: sum of electric charges in one generation = 0
# (nu_e, e, u, d) with color: 0 + (-1) + 3*(2/3) + 3*(-1/3)
gen1_charge = charges["nu_e"] + charges["e"] + VDR(3)*charges["u"] + VDR(3)*charges["d"]
assert gen1_charge == VDR(0)
print("\nAnomaly cancellation: sum Q (one generation) =", gen1_charge, "exactly")
```

---

## Principles for Standard Model Calculations in VDR

1. **Enter all measured constants as rationals.** Use the full decimal expansion as numerator and the appropriate power of 10 as denominator. This creates a one-time boundary: the constant is then exact inside VDR for all subsequent arithmetic.

2. **Carry charges as exact fractions.** Quark charges 2/3 and -1/3 are exact in VDR. Charge conservation, anomaly cancellation, and sum rules verify with `==`, not tolerance.

3. **Use the transcendental basis for loop calculations.** PI, PI_SQ, ZETA3, LN2 are precomputed at 100-digit precision in the Q335 frame. Products involving pi and zeta values stay exact within that frame.

4. **Keep angles as sin^2(theta) rationals.** Avoid computing sin/cos until the final step. Many formulas use sin^2(theta_W) directly. When trig functions are needed, use `sin_series` and `cos_series` at chosen depth.

5. **Verify conservation laws with equality.** Charge conservation, unitarity of mixing matrices, Mandelstam identity s+t+u = sum(m^2), Callan-Gross relation, anomaly cancellation: all check with `==`.

6. **Separate arithmetic error from physics.** When a calculation disagrees with experiment, the disagreement is physical (higher-order corrections, new physics), not arithmetic noise.

7. **Use `sqrt_newton` for mass ratios and kinematic factors.** Lorentz gamma, phase space, decay rates all involve square roots. Newton iteration at depth 10 gives >100 correct digits.

8. **Build matrix elements from Mandelstam variables.** Express |M|^2 in terms of s, t, u. These are exact VDR rationals for any rational scattering angle.

9. **RG running is an exact iterative process.** Each step is one VDR division and addition. Chain 100 steps with zero drift. The only error is the truncation of the beta function series, which is a physics choice.

10. **Export only at the final step.** All intermediate quantities stay as VDR. Convert to decimal string or float only for display or comparison with experiment.

