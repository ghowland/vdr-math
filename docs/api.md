# vdr-math Complete API Reference

## Install

```
pip install vdr-math
```

Python 3.8+. No dependencies. Optional: `pip install vdr-math[decimal]` for mpmath decimal export.

## Import

```python
from vdr import VDR, Remainder, Vec, Mat
```

Active multiplication and functional remainder awareness install automatically on import.

---

## Core: VDR Objects

A VDR object is an ordered triple `[V, D, R]` where V is an integer numerator, D is a nonzero integer denominator, and R is a remainder holding exact unresolved structure.

When R is zero the object is closed and equals V/D. When R is nonzero the object is active and equals (V + R) / D, where R is interpreted within the D frame.

### Construction

```python
VDR(3)                            # integer 3 -> [3, 1, 0]
VDR(1, 2)                         # rational 1/2 -> [1, 2, 0]
VDR(1, 3, 5)                      # active: (1+5)/3 -> [1, 3, 5]
VDR(1, 3, Remainder(1))           # same as above
VDR(1, 3, Remainder(0, [VDR(1, 7)]))  # composite remainder
VDR.from_fraction(Fraction(5, 6)) # from stdlib Fraction
VDR.from_int(42)                  # from int
```

V and D must be int. D must be nonzero. R is int, Remainder, or None.

### Arithmetic Operators

```python
a + b       # addition
a - b       # subtraction
a * b       # multiplication
a / b       # division
-a          # negation
abs(a)      # absolute value
```

All operators accept VDR, int, or Fraction on either side.

```python
VDR(1, 2) + 1          # VDR(3, 2)
3 * VDR(1, 7)           # VDR(3, 7)
1 / VDR(3)              # VDR(1, 3)
VDR(1, 2) == Fraction(1, 2)  # True
```

### Comparison Operators

```python
a == b      # value equality (normalizes both sides)
a != b
a < b       # ordering via fraction projection
a <= b
a > b
a >= b
```

Comparison works against VDR, int, or Fraction.

### Predicates

```python
x.is_closed           # True when R is zero
x.is_active           # True when R is nonzero
x.is_globally_closed  # True when entire remainder tree is zero
```

### Projection and Export

```python
x.to_fraction()       # exact Fraction for closed; flattened for active
x.to_float()          # lossy 64-bit float
float(x)              # same as to_float()
x.normalize()         # canonical form: sign convention, GCD reduce, N7 collapse
x.compact()           # absorb atomic R into V via divmod, keep D
x.bracket()           # string "[V, D, R]"
```

### Structural Metrics

```python
x.depth()             # nesting depth of remainder tree
x.size()              # total node count
x.den_complexity()    # (distinct_denoms, sum_denoms, node_count)
```

### Structural vs Value Equality

```python
a.structural_eq(b)    # slot-by-slot recursive match
a.value_eq(b)         # match after normalization
a == b                # uses value equality
hash(a) == hash(b)    # consistent with value equality; works as dict key
```

### Rebase

Change the top-level denominator while preserving exact value.

```python
x = VDR(1, 2)
x.rebase(6)           # VDR(3, 6) — clean rebase
x.rebase(7)           # active rebase with mismatch witness in R
x.rebase(7).to_fraction() == Fraction(1, 2)  # True
```

### Module Constants

```python
from vdr.core import ZERO, ONE, NEG_ONE

ZERO    # VDR(0, 1)
ONE     # VDR(1, 1)
NEG_ONE # VDR(-1, 1)
```

---

## Remainder Objects

```python
from vdr.core import Remainder

Remainder(0)                       # zero remainder (closed)
Remainder(5)                       # atomic remainder, base=5
Remainder(1, [VDR(1, 7)])          # composite: base 1 plus child VDR(1,7)
```

### Remainder Methods

```python
r.is_zero              # True when base==0 and no children
r.is_atomic            # True when no children
r.negate()             # negate base and all children
r.combine(other, sign=1)  # add (sign=1) or subtract (sign=-1)
r.lift(k)              # transport into scaled frame by factor k
r.legacy_value()       # flatten to Fraction
r.normalize()          # canonical form
r.structural_eq(other) # slot-by-slot match
```

---

## Linear Algebra: Vec and Mat

### Vec

```python
from vdr.linalg import Vec

v = Vec([VDR(1), VDR(2), VDR(3)])
v = Vec.from_ints([1, 2, 3])
v = Vec.from_fracs([(1, 2), (3, 4)])
v = Vec.zero(3)
```

#### Vec Operations

```python
len(v)          # dimension
v[i]            # element access
v.dim           # dimension property
v + w           # vector addition
v - w           # vector subtraction
-v              # negation
v.scale(s)      # scalar multiplication (s is VDR or int)
v * s           # same as scale
s * v           # same as scale
v.dot(w)        # exact dot product
v.norm_sq()     # squared norm (no sqrt, stays exact)
v == w          # element-wise value equality
v.to_fractions()  # list of Fraction values
```

### Mat

```python
from vdr.linalg import Mat

m = Mat.from_ints([[1, 2], [3, 4]])
m = Mat.from_fracs([[(1, 2), (3, 4)], [(5, 6), (7, 8)]])
m = Mat.identity(3)
m = Mat.zero(2, 3)
```

#### Mat Properties

```python
m.nrows         # number of rows
m.ncols         # number of columns
m.shape         # (nrows, ncols)
m.is_square     # True if nrows == ncols
m[i, j]         # element access
m[i]            # row as Vec
m.row(i)        # row as Vec
m.col(j)        # column as Vec
m.T             # transpose
m.trace()       # sum of diagonal
```

#### Mat Arithmetic

```python
m + n           # matrix addition
m - n           # matrix subtraction
-m              # negation
m.scale(s)      # scalar multiplication
m * n           # matrix multiplication (dispatches to matmul)
m * v           # matrix-vector product (dispatches to matvec)
m * s           # scalar multiplication
m.matmul(n)     # explicit matrix multiplication
m.matvec(v)     # explicit matrix-vector product
```

#### Determinant

```python
m.det()             # auto-dispatch: cofactor for n<=4, Gauss for n>=5
m.det_cofactor()    # O(n!) cofactor expansion
m.det_gauss()       # O(n^3) Gaussian elimination
```

#### Inverse

```python
m.inv()             # auto-dispatch: adjugate for n<=4, Gauss for n>=5
m.inv_adjugate()    # via adj(A)/det(A)
m.inv_gauss()       # via augmented [A|I] elimination
```

#### Solve Ax = b

```python
m.solve(b)          # auto-dispatch: Cramer for n<=4, Gauss for n>=5
m.solve_cramer(b)   # Cramer's rule
m.solve_gauss(b)    # Gaussian elimination with back-substitution
```

#### Rank and RREF

```python
m.rank()            # exact rank via Gaussian elimination
m.rref()            # reduced row echelon form
```

#### Display and Export

```python
m.pretty()          # human-readable aligned display
m.to_fractions()    # nested list of Fraction values
```

---

## Serialization

```python
from vdr.linalg import parse_vdr, vdr_to_dict, vdr_from_dict, vdr_to_latex

parse_vdr("[1, 2, 0]")           # VDR(1, 2)
parse_vdr("[1, 3, [1, 6, 0]]")   # nested active

d = vdr_to_dict(VDR(1, 2))       # {"v": 1, "d": 2, "r": {"base": 0, "children": []}}
vdr_from_dict(d)                  # VDR(1, 2)

vdr_to_latex(VDR(1, 2))          # "\\frac{1}{2}"
vdr_to_latex(VDR(5))             # "5"
```

---

## Export: Lossy Boundary

```python
from vdr.export import to_fraction, to_float, to_decimal

to_fraction(VDR(1, 7))           # Fraction(1, 7)
to_float(VDR(1, 7))              # 0.14285714285714285
to_decimal(VDR(1, 7), digits=50) # "0.14285714285714285714285714285714285714285714285714"
```

Loss belongs to the target format. VDR is exact. The export step is where precision ends.

---

## Basis: D-Frame Management

```python
from vdr.basis import (
    set_default, get_default, q_basis_denominator,
    to_qbasis, vec_to_qbasis, mat_to_qbasis,
    qb_add, qb_mul, qb_div,
)

get_default()                    # 335
set_default(bits=668)            # 200-digit precision
q_basis_denominator(bits=10)     # 1024

to_qbasis(VDR(1, 3), bits=10)   # project 1/3 onto 2^10 grid
vec_to_qbasis(v, bits=10)       # project each Vec element
mat_to_qbasis(m, bits=10)       # project each Mat element

qb_add(a, b, bits=10)           # addition in basis frame
qb_mul(a, b, bits=10)           # multiply with divmod, D stays fixed, overflow in R
qb_div(a, b, bits=10)           # divide with divmod, mismatch witness in R
```

The divmod rule: when multiplication would increase D, divmod the product back into the frame. Q goes to V, remainder goes to R. D never changes.

---

## Functional Remainders

Store a callable in the R slot. Each depth produces a complete exact rational.

```python
from vdr.fn import (
    FnRemainder, resolve, resolve_recursive, is_functional,
    make_newton_fn, make_series_fn, make_iterative_fn, make_constant_fn,
    discrete_derivative, discrete_derivative_nth,
    discrete_integral, discrete_integral_trapz,
)
```

### Newton Factory (Quadratic Convergence)

```python
sqrt2_fn = make_newton_fn("sqrt2", lambda x: (x + VDR(2)/x) / VDR(2))
obj = VDR(0, 1, sqrt2_fn)
val = resolve(obj, depth=10)    # >100 correct digits of sqrt(2)
```

Digits double per step. Depth 7 gives >100 digits.

### Series Factory

```python
def leibniz_term(n):
    sign = 1 if n % 2 == 0 else -1
    return VDR(sign, 2*n + 1)

pi4_fn = make_series_fn("leibniz_pi4", leibniz_term)
result = pi4_fn.expand(1000)    # pi/4 to ~3 digits (slow convergence)
```

### Iterative Factory

```python
fn = make_iterative_fn("contract", lambda x: x / VDR(2) + VDR(1), VDR(100))
fn.expand(20)                   # converges to 2
```

### Constant Factory

```python
fn = make_constant_fn("pi_approx", lambda: VDR(22, 7))
fn.expand(0)                    # VDR(22, 7) at any depth
```

### Resolve

```python
resolve(obj, depth=10)          # expand functional remainder, return concrete VDR
resolve_recursive(obj, depth=5) # resolve all functional remainders in tree
is_functional(obj)              # True if R slot holds FnRemainder
```

### Discrete Calculus

```python
f = lambda x: x * x
df = discrete_derivative(f, VDR(1, 1000))
df(VDR(3))                      # VDR(6001, 1000) exact

d3f = discrete_derivative_nth(lambda x: x*x*x, VDR(1), order=3)
d3f(VDR(0))                     # VDR(6) — exactly 3!

d4f = discrete_derivative_nth(lambda x: x*x*x, VDR(1), order=4)
d4f(VDR(0))                     # VDR(0) — exactly zero, no noise floor

result = discrete_integral(lambda x: x*x, VDR(0), VDR(1), 10)
# VDR(57, 200) — left Riemann sum, exact

result = discrete_integral_trapz(lambda x: x*x, VDR(0), VDR(1), 100)
# trapezoidal rule, more accurate, still exact
```

---

## Number Theory

```python
from vdr.math.number_theory import (
    harmonic, euler_totient, farey, egyptian_fractions,
    stern_brocot, vdr_gcd, vdr_lcm, vdr_pow, vdr_mod,
    convergents, e_cf, factorial,
)

harmonic(10)                    # VDR(7381, 2520) exact
euler_totient(100)              # 40
farey(5)                        # 11 fractions, mediant property verified
egyptian_fractions(3, 7)        # [VDR(1,3), VDR(1,11), VDR(1,231)]
vdr_gcd(VDR(12), VDR(8))       # VDR(4)
vdr_lcm(VDR(12), VDR(8))       # VDR(24)
vdr_pow(VDR(2, 3), 5)          # (2/3)^5 exact
vdr_mod(VDR(17), 5)            # VDR(2)
convergents([3, 7, 15, 1])     # [3/1, 22/7, 333/106, 355/113]
e_cf(10)                        # first 10 CF coefficients of e
factorial(10)                   # VDR(3628800)
```

---

## Continued Fractions

```python
from vdr.math.continued_fractions import (
    to_cf, from_cf, convergents_from_cf, sb_path,
    sqrt_cf_period, best_rational,
)

to_cf(355, 113)                 # [3, 7, 16]
from_cf([3, 7, 16])            # VDR(355, 113) — roundtrip exact
convergents_from_cf([3, 7, 16]) # [VDR(3), VDR(22,7), VDR(355,113)]
sb_path(3, 5)                   # "LLRL"
sqrt_cf_period(2)               # (1, [2])
sqrt_cf_period(7)               # (2, [1, 1, 1, 4])
best_rational(VDR(314159, 100000), 1000)  # best approx with denom <= 1000
```

---

## Combinatorics

```python
from vdr.math.combinatorics import (
    binom, bell, derangement, multinomial, catalan,
    stirling2, factorial, falling_factorial, catalan_gf,
)

binom(20, 10)                   # VDR(184756)
bell(5)                         # VDR(52)
derangement(7)                  # VDR(1854)
multinomial(10, [3, 3, 4])      # VDR(4200)
catalan(5)                      # VDR(42)
stirling2(5, 3)                 # VDR(25)
factorial(10)                   # VDR(3628800)
falling_factorial(VDR(10), 3)   # VDR(720)
catalan_gf(VDR(1, 4), 10)      # generating function partial sum
```

---

## Sequences

```python
from vdr.math.sequences import (
    fibonacci, fibonacci_seq, lucas, lucas_seq,
    bernoulli, bernoulli_seq, tribonacci, tribonacci_seq,
    rational_recurrence, catalan_seq,
)

fibonacci(30)                   # VDR(832040)
lucas(10)                       # VDR(123)
bernoulli(12)                   # VDR(-691, 2730) exact, cached
tribonacci(10)                  # VDR(149)

# General rational recurrence
rational_recurrence(
    [VDR(3, 2), VDR(-1, 2)],   # coefficients
    [VDR(1), VDR(2)],           # initial values
    14                           # number of terms
)
```

---

## Polynomial Algebra

Polynomials are coefficient lists, constant term first: `[a0, a1, a2]` = a0 + a1*x + a2*x^2.

```python
from vdr.math.polynomial import (
    poly_eval, poly_add, poly_sub, poly_mul, poly_scale, poly_neg,
    poly_divmod, poly_gcd, poly_degree, poly_trim,
    lagrange_interpolate, rational_roots,
    poly_derivative, poly_integral, definite_integral,
    char_poly_2x2, poly_str,
)

p = [VDR(1), VDR(1), VDR(1)]   # 1 + x + x^2
poly_eval(p, VDR(2))            # VDR(7)
poly_str(p)                     # "1 + x + x^2"

poly_add(p, q)                  # polynomial addition
poly_sub(p, q)                  # polynomial subtraction
poly_mul(p, q)                  # polynomial multiplication
poly_scale(p, VDR(3))           # multiply by scalar
poly_neg(p)                     # negate all coefficients
poly_degree(p)                  # 2
poly_trim(p)                    # remove trailing zeros

quot, rem = poly_divmod(p, q)   # polynomial division with remainder
poly_gcd(p, q)                  # GCD via Euclidean algorithm, monic

# Lagrange interpolation
points = [(VDR(0), VDR(1)), (VDR(1), VDR(3)), (VDR(2), VDR(7))]
lagrange_interpolate(points)    # [VDR(1), VDR(1), VDR(1)]

rational_roots(p)               # all rational roots via rational root theorem

poly_derivative(p)              # [VDR(1), VDR(2)]
poly_integral(p)                # [VDR(0), VDR(1), VDR(1,2), VDR(1,3)]
definite_integral(p, VDR(0), VDR(1))  # exact definite integral
```

---

## Symbolic Algebra

```python
from vdr.math.symbolic import (
    partial_fractions_simple, ratfun_add, ratfun_mul, ratfun_eval, power_sum,
)

# Partial fractions: 1/((x-1)(x-2)) = -1/(x-1) + 1/(x-2)
pf = partial_fractions_simple([VDR(1)], [VDR(1), VDR(2)])
# Returns [(VDR(-1), VDR(1)), (VDR(1), VDR(2))]

# Rational function arithmetic (num_poly, den_poly) tuples
ratfun_add(([VDR(1)], [VDR(-1), VDR(1)]),
           ([VDR(1)], [VDR(-2), VDR(1)]))
ratfun_eval(([VDR(1)], [VDR(2), VDR(1)]), VDR(3))  # evaluate at x=3

# Power sums
power_sum(3, 100)               # 1^3 + 2^3 + ... + 100^3 = 25502500
```

---

## Probability

```python
from vdr.math.probability import (
    binom_pmf, binom_pmf_full, bayes_update, bayes_sequential,
    markov_steady_state, markov_step, markov_power,
    expected_value, variance, gamblers_ruin,
)

# Binomial PMF sums to exactly 1
pmf = binom_pmf_full(10, VDR(1, 3))
total = VDR(0)
for p in pmf:
    total = total + p
assert total == VDR(1)

binom_pmf(10, 3, VDR(1, 3))    # P(X=3) for Binomial(10, 1/3)

# Bayesian updating
bayes_update(VDR(1, 2), VDR(3))                # VDR(3, 4)
bayes_sequential(VDR(1, 2), [VDR(3), VDR(2)])  # list of posteriors

# Markov steady state sums to exactly 1
P = Mat.from_fracs([[(1, 2), (1, 2)], [(1, 4), (3, 4)]])
ss = markov_steady_state(P)     # [VDR(1, 3), VDR(2, 3)]

markov_step(state_vec, P)       # one step: state * P
markov_power(state_vec, P, 100) # 100 steps

expected_value(values, probs)   # sum(v_i * p_i) exact
variance(values, probs)         # E[X^2] - E[X]^2 exact
gamblers_ruin(3, 10)            # VDR(7, 10)
```

---

## Geometry

```python
from vdr.math.geometry import (
    line_intersect, polygon_area, shoelace_signed,
    barycentric, point_in_triangle, dist_sq,
    circumcenter, midpoint, collinear,
)

# Points are (VDR, VDR) tuples
pt = line_intersect((VDR(0),VDR(0)), (VDR(2),VDR(2)),
                    (VDR(0),VDR(2)), (VDR(2),VDR(0)))
# (VDR(1), VDR(1)) exact, no epsilon

polygon_area([(VDR(0),VDR(0)), (VDR(1),VDR(0)), (VDR(0),VDR(1))])
# VDR(1, 2)

l1, l2, l3 = barycentric(p, a, b, c)
assert l1 + l2 + l3 == VDR(1)  # exact

point_in_triangle(p, a, b, c)   # exact boolean, no epsilon
dist_sq(p1, p2)                 # squared distance (avoids sqrt)
circumcenter(a, b, c)           # equidistant from all three vertices exactly
midpoint(p1, p2)                # exact midpoint
collinear(p1, p2, p3)           # exact boolean via signed area == 0
```

---

## Optimization

```python
from vdr.math.optimization import newton_optimize, bisection, simplex_2d

newton_optimize(f_prime, f_double_prime, x0, steps)
bisection(f, a, b, steps)       # exact rational midpoints
simplex_2d(c, A_ub, b_ub)      # exact vertex enumeration
```

---

## Differential Equations

```python
from vdr.math.differential_eq import (
    euler_step, euler_solve, rk4_step, rk4_solve,
    mat_exp, picard_iterate, picard_exp_coefficients,
    lotka_volterra_step, lotka_volterra_solve,
)

# Euler method: exact at each step, no drift
traj = euler_solve(lambda x, y: y, VDR(1), VDR(0), VDR(1, 10), 10)
# y(1) = (11/10)^10 exact

# RK4: ~140x more accurate than Euler, still exact per step
traj = rk4_solve(lambda x, y: y, VDR(1), VDR(0), VDR(1, 10), 10)

# Matrix exponential (truncated Taylor)
mat_exp(A, VDR(1, 10), terms=10)

# Lotka-Volterra predator-prey
traj = lotka_volterra_solve(
    (VDR(10), VDR(5)), VDR(1, 100),
    VDR(1, 10), VDR(1, 100), VDR(1, 10), VDR(1, 100), 200
)
```

VDR eliminates arithmetic error but not method error. Euler at h=1/10 gives (11/10)^10 regardless of exact or approximate arithmetic.

---

## Graph Theory

```python
from vdr.math.graph import (
    dijkstra, bellman_ford, prim_mst,
    floyd_warshall, pagerank, max_flow,
)

# Dijkstra with exact rational weights
adj = {0: [(1, VDR(1, 3))], 1: [(2, VDR(1, 2))], 2: []}
dist = dijkstra(adj, 0)

# PageRank sums to exactly 1
pr = pagerank(transition_matrix)

# Bellman-Ford handles negative weights
bellman_ford(n, edges, src)

# Floyd-Warshall all-pairs shortest paths
floyd_warshall(n, dist_matrix)   # None for no-edge

# Prim MST
edges, total = prim_mst(n, adj_list)

# Max flow (Edmonds-Karp)
max_flow(n, capacity_matrix, source, sink)
```

---

## Game Theory

```python
from vdr.math.game_theory import minimax_2x2, shapley_values, cournot_duopoly

p, q, val = minimax_2x2(payoff_matrix)  # exact mixed strategies
phi = shapley_values(v_func, n_players)  # sums to exactly v(N)
q1, q2, pi1, pi2 = cournot_duopoly(VDR(100), VDR(1), VDR(10), VDR(20))
```

---

## Cryptographic Primitives

```python
from vdr.math.cryptographic import rsa_keygen, rsa_encrypt, rsa_decrypt, baby_giant

n, e, d = rsa_keygen(61, 53, 17)
c = rsa_encrypt(42, e, n)
m = rsa_decrypt(c, d, n)         # 42 exactly
baby_giant(2, 8, 13)             # 3 (discrete log)
```

---

## Coding Theory

```python
from vdr.math.coding_theory import gf_inv, hamming74_encode, hamming74_correct, min_distance

gf_inv(3, 7)                    # 5 (3*5 = 1 mod 7)
codeword = hamming74_encode([1, 0, 1, 1])
corrected = hamming74_correct(received_with_error)
```

---

## Algebraic Topology

```python
from vdr.math.topology import (
    simplicial_complex_boundaries, boundary_matrix,
    verify_d_squared_zero, betti_numbers, euler_characteristic,
)

simplices = {
    0: [(0,), (1,), (2,)],
    1: [(0,1), (0,2), (1,2)],
    2: [(0,1,2)],
}
boundaries = simplicial_complex_boundaries(simplices)
betti = betti_numbers(boundaries)   # [1, 0] for filled triangle
euler_characteristic(betti)          # 1
verify_d_squared_zero(d2, d1)       # True — exact zero matrix
```

---

## Tropical and Lattice Algebra

```python
from vdr.math.tropical import (
    trop_add, trop_mul, trop_mat_mul, trop_det,
    gram_matrix, gram_schmidt_exact, lovasz_condition,
    lll_reduce, size_reduce,
)

# Tropical (min-plus) semiring
trop_add(VDR(3), VDR(5))        # VDR(3) — min
trop_mul(VDR(3), VDR(5))        # VDR(8) — ordinary add

# Exact Gram-Schmidt: cross-dot products exactly 0
ortho, mu = gram_schmidt_exact(basis_vectors)
assert ortho[0].dot(ortho[1]) == VDR(0)

# LLL reduction: exact Lovasz condition, no float rounding
reduced = lll_reduce(basis)
```

---

## Control Theory

```python
from vdr.math.control import (
    state_evolve, controllability_matrix, observability_matrix,
    is_controllable, is_observable, char_poly,
    cayley_hamilton_verify, transfer_function_eval,
    controllability_gramian, mat_pow,
)

mat_pow(M, 1000)                # exact matrix power via repeated squaring

traj = state_evolve(A, B, x0, inputs)  # zero drift after any number of steps

is_controllable(A, B)           # exact rank check
is_observable(A, C)             # exact rank check

result = cayley_hamilton_verify(A)
assert result == Mat.zero(n, n)  # p(A) = 0 exactly

# Transfer function with complex frequency
transfer_function_eval(num, den, (VDR(0), VDR(1)))  # H(i) as (real, imag)

controllability_gramian(A, B, steps)
```

---

## Wavelets

```python
from vdr.math.wavelets import (
    haar_forward, haar_inverse, haar_multilevel,
    haar_reconstruct_multilevel, parseval_verify,
)

signal = [VDR(1), VDR(3), VDR(5), VDR(7)]
avgs, dets = haar_forward(signal)
recovered = haar_inverse(avgs, dets)
assert recovered == signal       # perfect reconstruction

# Multi-level
decomp = haar_multilevel([VDR(i) for i in range(64)], 6)
recovered = haar_reconstruct_multilevel(decomp)
# Perfect reconstruction at any number of levels
```

---

## Chaos and Sensitivity

```python
from vdr.math.chaos import (
    tent_map, bernoulli_shift, arnold_cat, logistic_map,
    iterate_map, iterate_map_2d, detect_period, detect_period_2d,
    lyapunov_product,
)

orbit = iterate_map(tent_map, VDR(1, 7), 20)
period = detect_period(orbit)    # 3, exact forever

# Arnold cat map on torus
orbit_2d = iterate_map_2d(arnold_cat, VDR(1, 7), VDR(3, 11), 50)
detect_period_2d(orbit_2d)       # 40

logistic_map(VDR(1, 3), VDR(4)) # VDR(8, 9)

lyapunov_product([VDR(2)] * 20) # VDR(1048576) = 2^20
```

---

## Transcendental Arithmetic

### Q335 Precomputed Constants (100-digit precision)

```python
from vdr.math.transcendental import (
    PI, E, LN2, SQRT2, PHI,
    PI_SQ, PI_CU, PI_QU, E_PI,
    LN2_SQ, LN2_QU, LN3, LN5, LN10,
    SQRT3, SQRT5, SQRT7,
    ZETA2, ZETA3, ZETA5,
    LI4_HALF, CATALAN,
    Q335_DENOM,
)

# Addition of Q335 constants is one integer add
pi_plus_e = PI + E    # D stays 2^335
```

### Functional Remainder Versions (Arbitrary Precision)

```python
from vdr.math.transcendental import (
    PI_FN, E_FN, LN2_FN,
    SQRT2_FN, SQRT3_FN, SQRT5_FN, SQRT7_FN,
    ZETA3_FN, ZETA5_FN, CATALAN_FN,
)
from vdr.fn import resolve

val = resolve(VDR(0, 1, SQRT2_FN), depth=20)  # ~200 digits
```

### Series Functions

```python
from vdr.math.transcendental import (
    sqrt_newton, exp_series, sin_series, cos_series,
    ln_series, arctan_series, arcsin_series, pi_machin,
    borwein_zeta, borwein_eta, borwein_coefficients,
    elliptic_k, elliptic_e, hypergeometric_2f1,
    clausen_2, clausen_3,
)

sqrt_newton(VDR(2), depth=10)          # >100 digits of sqrt(2)
exp_series(VDR(1), depth=20)           # e to ~18 digits
sin_series(VDR(1, 4), depth=16)        # sin(1/4) exact rational
cos_series(VDR(1, 4), depth=16)        # cos(1/4) exact rational
ln_series(VDR(2), depth=16)            # ln(2) via arctanh form
arctan_series(VDR(1, 5), depth=160)    # arctan(1/5)
pi_machin(terms=160)                    # pi to ~67 digits

borwein_zeta(3, n=210)                 # Apery's constant to 100+ digits
borwein_zeta(5, n=210)                 # zeta(5) to 100+ digits

elliptic_k(VDR(1, 2), terms=500)       # K(k) at k^2 = 1/2
elliptic_e(VDR(1, 4), terms=500)       # E(k) at k^2 = 1/4

hypergeometric_2f1(VDR(1, 2), VDR(1, 2), VDR(1), VDR(1, 2), terms=500)
```

---

## Signal Processing

### Convolution

```python
from vdr.signal.convolution import convolve, correlate, deconvolve, toeplitz_mat

y = convolve([VDR(1), VDR(2), VDR(3)], [VDR(1), VDR(1)])
# [VDR(1), VDR(3), VDR(5), VDR(3)]

correlate(a, b)                 # cross-correlation
x = deconvolve(convolve(a, b), b)  # exact recovery: x == a
toeplitz_mat(h, n)              # Toeplitz convolution matrix
```

### Discrete Fourier Transform

```python
from vdr.signal.dft import exact_dft, exact_idft, parseval_verify, twiddle_factor

X = exact_dft([VDR(1), VDR(2), VDR(3), VDR(4)])
recovered = exact_idft(X)
assert recovered == [VDR(1), VDR(2), VDR(3), VDR(4)]  # exact roundtrip

parseval_verify(x, X)           # True — energy preserved exactly

twiddle_factor(k, n, N, depth=16)  # (cos, -sin) with special-case exact values
```

### Digital Filters

```python
from vdr.signal.filters import iir_filter, iir_filter_general, moving_average, z_transform, frequency_response

# First-order IIR: y[n] = a*y[n-1] + x[n]
y = iir_filter([VDR(1)] + [VDR(0)]*19, VDR(1, 2))
# y[n] = (1/2)^n exact forever

# General IIR (direct form I)
iir_filter_general(x, b_coeffs, a_coeffs)

moving_average(signal, window)
z_transform(h, z)               # H(z) = sum h[n]*z^{-n}
frequency_response(b, a, omega) # (mag_sq, real, imag) at e^{jw}
```

### Noise Schedules

```python
from vdr.signal.schedule import (
    linear_schedule, cosine_schedule_rational,
    compute_alphas, compute_alpha_bars,
    compute_sqrt_alpha_bars, compute_sqrt_one_minus_alpha_bars,
)

betas = linear_schedule(5, VDR(1, 100), VDR(1, 20))
alphas = compute_alphas(betas)
alpha_bars = compute_alpha_bars(alphas)
sqrt_ab = compute_sqrt_alpha_bars(alpha_bars, depth=10)
```

---

## Physics

### QED

```python
from vdr.physics.qed import A1, a2_coefficient, a3_coefficient, anomalous_moment, transcendental_weight, ALPHA_Q335

a2 = a2_coefficient()           # matches -0.328478965579... to 100 digits
ae = anomalous_moment(n_loops=3)
transcendental_weight("zeta3")  # 3
```

### Quantum Mechanics

```python
from vdr.physics.quantum import (
    SIGMA_X, SIGMA_Z, IDENTITY_2,
    pauli_multiply, spin_rotation, spin_rotation_components,
    measurement_probabilities, density_matrix,
    verify_unitarity, commutator, anticommutator, expectation_value,
)

pauli_multiply("x", "y")        # ((0, 1), "z") — sigma_x * sigma_y = i*sigma_z
U = spin_rotation("z", VDR(1, 2), depth=16)  # pi/2 rotation
verify_unitarity(U)              # True exact

probs = measurement_probabilities(Vec([VDR(3, 5), VDR(4, 5)]))
# [VDR(9, 25), VDR(16, 25)] — sum exactly 1

expectation_value(SIGMA_Z, state)
commutator(A, B)                 # AB - BA
```

### Orbital Mechanics

```python
from vdr.physics.orbital import (
    kepler_newton, kepler_position, kepler_velocity,
    true_anomaly, orbit_propagate, orbit_closure_verify, orbital_energy,
)

E = kepler_newton(VDR(1), VDR(1, 2), depth=20)  # >100 digits
x, y = kepler_position(VDR(1), VDR(1, 2), E)
positions = orbit_propagate(a, e, M_start, n_steps, dM)
err = orbit_closure_verify(positions)  # exactly 0 for closed orbit
```

### Paraxial Optics

```python
from vdr.physics.optics import (
    free_space, thin_lens, flat_mirror, curved_mirror, thick_lens, interface,
    system_matrix, verify_symplecticity, resonator_stability, matrix_power, beam_parameter,
)

M = system_matrix([free_space(VDR(1)), thin_lens(VDR(2)), free_space(VDR(1))])
verify_symplecticity(M)          # det(M) == 1 exactly

M1000 = matrix_power(M, 1000)
verify_symplecticity(M1000)      # still exactly 1

stable, ht = resonator_stability(M)
q_out = beam_parameter(M, q_in)
```

### Structural Mechanics

```python
from vdr.physics.structural import (
    truss_element_stiffness, assemble_stiffness, apply_boundary_conditions,
    solve_structure, verify_equilibrium, element_forces, reaction_forces,
)

u = solve_structure(K, F)
assert verify_equilibrium(K, u, F)  # K*u == F exactly
```

### Thermodynamics

```python
from vdr.physics.thermo import (
    partition_function, boltzmann_weight, boltzmann_probabilities,
    free_energy, internal_energy, entropy, specific_heat,
    ising_1d_transfer, ising_1d_partition, ising_2d_exact_enumerate,
)

Z = partition_function([VDR(0), VDR(1), VDR(2)], VDR(1))
probs = boltzmann_probabilities(energies, beta)  # sum exactly 1
F = free_energy(Z, beta)
S = entropy(energies, beta)

Z_ising = ising_1d_transfer(VDR(1), VDR(0), VDR(1), 10)
Z_2d = ising_2d_exact_enumerate(VDR(1), VDR(1), 3, 3)  # practical for N<=25
```

### Crystallography

```python
from vdr.physics.crystallography import (
    point_group_matrix, verify_group_closure,
    group_multiplication_table, structure_factor,
)

M = point_group_matrix("C4z")   # 3x3 integer rotation matrix
verify_group_closure(matrices)   # exact structural equality

Fr, Fi = structure_factor(atoms, (1, 1, 0))  # exact complex structure factor
```

### Geodesy

```python
from vdr.physics.geodesy import (
    helmert_forward, helmert_inverse, helmert_roundtrip_verify,
    rotation_matrix_small_angle, coordinate_transform,
    weighted_average, misclosure,
)

transformed = helmert_forward(coords, params)
recovered = helmert_inverse(transformed, params)
assert helmert_roundtrip_verify(coords, params)  # float: ~1nm error; VDR: exact
```

---

## Patterns and Rules

### Always construct with integers

```python
VDR(1, 3)      # correct
VDR(0.333)     # wrong — V must be int
```

### Stay in VDR until the final output

```python
# Do all computation in VDR
result = long_chain_of_operations()

# Export only at the end
print(to_decimal(result, 50))
```

### Assert with == not tolerance

```python
assert result == expected        # correct
# assert abs(result - expected) < 1e-10  # wrong thinking
```

### Check residuals exactly

```python
residual = x * x - VDR(2)
print(residual.to_fraction())    # exact rational you can inspect
```

### Use functional remainders for irrationals

```python
sqrt_newton(VDR(2), depth=10)    # correct
# math.sqrt(2)                   # wrong — enters float
```

### D never changes in a fixed frame

```python
c = qb_mul(a, b, bits=335)
assert c.d == 2**335             # always true
# Overflow goes to R. D stays fixed. Zero loss.
```

### Normalization handles canonical form

```python
VDR(4, 6).normalize()            # VDR(2, 3) — GCD reduced
VDR(1, -3).normalize()           # VDR(-1, 3) — sign convention
# Don't manually reduce fractions
```

### Every function returns errors, never uses catch

All VDR errors inherit from VDRError:

```python
from vdr.core import (
    VDRError,              # base
    ZeroDenominatorError,  # D == 0
    InvalidStructureError, # bad types
    RebaseError,           # rebase failure
    ArithmeticFailure,     # division by zero, active without install
)
from vdr.linalg import LinAlgError  # singular matrix, dimension mismatch
```

---

## Complete Example: Exact Ground-Truth Validation

```python
from vdr import VDR
from vdr.linalg import Vec, Mat
from vdr.math.probability import binom_pmf_full, markov_steady_state
from vdr.math.control import cayley_hamilton_verify
from vdr.physics.optics import free_space, thin_lens, system_matrix, verify_symplecticity, matrix_power

# 1. Probability: PMF sums to exactly 1
pmf = binom_pmf_full(10, VDR(1, 3))
total = VDR(0)
for p in pmf:
    total = total + p
assert total == VDR(1)

# 2. Markov: steady state sums to exactly 1
P = Mat.from_fracs([[(1, 2), (1, 2)], [(1, 4), (3, 4)]])
ss = markov_steady_state(P)
assert ss[0] + ss[1] == VDR(1)

# 3. Linear algebra: Hilbert inverse exact
H = Mat([[VDR(1, i+j+1) for j in range(5)] for i in range(5)])
assert H.matmul(H.inv()) == Mat.identity(5)

# 4. Control: Cayley-Hamilton exact zero
A = Mat.from_ints([[1, 2, 0], [0, 1, 3], [2, 0, 1]])
assert cayley_hamilton_verify(A) == Mat.zero(3, 3)

# 5. Optics: symplecticity after 1000 elements
M = system_matrix([free_space(VDR(1, 10)), thin_lens(VDR(1, 2))] * 500)
assert verify_symplecticity(M)
assert verify_symplecticity(matrix_power(M, 1000))

# 6. 200-operation return to origin
x = VDR(1, 7)
step = VDR(1, 13)
for _ in range(100):
    x = x + step
for _ in range(100):
    x = x - step
assert x == VDR(1, 7)

print("All exact. Zero error. No tolerances.")
```

