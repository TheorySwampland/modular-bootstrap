# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Check exact pairing and covariant spin-filter identities."""

import json

import sympy as sp


def verify():
    u, v, x, y, rho = sp.symbols("u v x y rho", positive=True)
    parity = sp.symbols("parity")
    s, t, r = sp.symbols("s t r", positive=True)
    a0 = (1 - parity) / 2 * sp.exp(-s) - r * sp.exp(-4 * t) + r / 2 * parity * sp.exp(-t)
    reciprocal = (1 - parity) / 2 * sp.exp(-t) - sp.exp(-4 * s) / r + parity * sp.exp(-s) / (2 * r)
    paired = sp.exp(-s) / 2 - sp.exp(-4 * s) + r * (sp.exp(-t) / 2 - sp.exp(-4 * t))
    assert sp.expand(a0 + r * reciprocal - paired) == 0

    ell1 = (u**2 * x - v**2 * y - (u - v) / 2) / rho
    ell2 = -2 * (u**3 * x + v**3 * y) / rho**2 + (u**2 + v**2) / (2 * rho**2)

    def vector_derivative(expr):
        return (-u**2 * sp.diff(expr, u) + v**2 * sp.diff(expr, v)) / rho

    assert sp.simplify(vector_derivative(ell1) - ell2) == 0
    kernel = sp.Integer(1)
    checked = []
    E, J, N, z = sp.symbols("E J N z", real=True)
    # Use the exact symmetric point u=v=pi. Set E=pi*N^2/2,
    # J=z*N so b1=z*N and b2=-N^2+O(1).
    for degree in range(7):
        at_fixed_point = sp.expand(kernel.subs({u: sp.pi, v: sp.pi, rho: sp.pi**2}))
        at_energy_spin = sp.expand(at_fixed_point.subs({x: (E + J) / 2, y: (E - J) / 2}))
        scaled = sp.Poly(sp.expand(at_energy_spin.subs({E: sp.pi * N**2 / 2, J: z * N})), N)
        assert sp.simplify(scaled.coeff_monomial(N**degree) - sp.hermite_prob(degree, z)) == 0
        if degree == 2:
            assert sp.simplify(at_energy_spin - (J**2 - 2 * E / sp.pi + 1 / sp.pi**2)) == 0
        checked.append(degree)
        kernel = sp.expand(vector_derivative(kernel) + ell1 * kernel)

    E = sp.symbols("E", nonnegative=True)
    f = lambda value: sp.exp(-value) / 2 - sp.exp(-4 * value)
    special = f(2 * sp.pi * E) + f(sp.pi * E / 2) / 2
    assert sp.expand(special - (sp.exp(-sp.pi * E / 2) / 4 - sp.exp(-8 * sp.pi * E))) == 0
    threshold = 4 * sp.log(2) / (15 * sp.pi)
    assert sp.simplify(special.subs(E, threshold)) == 0

    def radial(expr):
        return u * sp.diff(expr, u) + v * sp.diff(expr, v) + expr / 2

    def spin_log(expr):
        return u * sp.diff(expr, u) - v * sp.diff(expr, v)

    exponential = sp.exp(-u * x - v * y)
    beta, a = sp.symbols("beta a", positive=True)
    diagonal = {u: beta, v: beta}
    assert sp.simplify((radial(radial(exponential)) / exponential).subs(diagonal)
                       - ((beta * (x + y))**2 - 2 * beta * (x + y) + sp.Rational(1, 4))) == 0
    assert sp.simplify((spin_log(spin_log(exponential)) / exponential).subs(diagonal)
                       - ((beta * (x - y))**2 - beta * (x + y))) == 0
    vacuum = sp.exp(a * (u + v) / 2) * (1 - sp.exp(-u)) * (1 - sp.exp(-v))
    m = beta * a + 2 * beta / (sp.exp(beta) - 1)
    n = m - 2 * beta**2 * sp.exp(beta) / (sp.exp(beta) - 1)**2
    assert sp.simplify((radial(radial(vacuum)) / vacuum).subs(diagonal) - ((m + sp.Rational(1, 2))**2 + n)) == 0
    assert sp.simplify((spin_log(spin_log(vacuum)) / vacuum).subs(diagonal) - n) == 0
    z, eta, w, t = sp.symbols("z eta w t", real=True)
    p = lambda value: value**2 - (1 + eta) * value + w
    g = z**2 - z - 2 * t / (1 - 2 * t) * (15 * z**2 - 3 * z)
    q = z - 6 * z * t / (1 - 2 * t)
    assert sp.factor((p(z) - 2 * t * p(4 * z)) / (1 - 2 * t) - (w + g - eta * q)) == 0
    return {
        "pair_cancels_parity": True,
        "conjugate_second_derivative": True,
        "hermite_leading_degree_checked": checked,
        "two_pi_threshold_exact": str(threshold),
        "quadratic_primary_and_vacuum_symbols": True,
        "quadratic_scalar_normalization": True,
        "proof_scope": "Symbolic verification supplements the analytic all-degree proof.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
