"""One symbolic pilot of a growing integer-spin polynomial family.

This is candidate exploration, not a spectral certificate.
"""

from pathlib import Path
import json

import numpy as np
import sympy as sp


u, j, z, c, a = sp.symbols("u j z c a", real=True)
C = [sp.Integer(1)]
for k in range(8):
    C.append(sp.expand(C[-1] * (j**2 - k**2)))


def heat(poly):
    return sp.expand(
        sp.diff(poly, u)
        + u * sp.diff(poly, u, 2)
        + c * u * sp.diff(poly, j, 2)
        + 2 * j * sp.diff(poly, u, j)
    )


def fourier(poly):
    term = sp.expand(poly.subs({u: -u, j: -j}, simultaneous=True))
    result = term
    order = 0
    while term != 0:
        order += 1
        term = -heat(term) / order
        result += term
    return sp.expand(result)


def roots(poly, variable):
    coefficients = [float(x) for x in sp.Poly(poly, variable).all_coeffs()]
    return sorted(
        float(x.real)
        for x in np.roots(coefficients)
        if abs(x.imag) < 1e-6 * (1 + abs(x.real)) and x.real > 0
    )


records = []
for order in [2, 3, 4, 6, 8]:
    source = u * C[order]
    transformed = fourier(source)
    response = sp.expand(source - transformed)
    remainder = response
    angular = {}
    for k in reversed(range(order + 1)):
        coefficient = sp.expand(remainder).coeff(j, 2 * k)
        angular[k] = coefficient
        remainder = sp.expand(remainder - coefficient * C[k])
    assert remainder == 0
    assert sp.expand(fourier(response) + response) == 0
    energy_roots = []
    leading_signs = {}
    for k, coefficient in angular.items():
        if coefficient == 0:
            continue
        numerical = coefficient.subs(c, 1 / (4 * sp.pi**2)).evalf(35)
        leading_signs[k] = int(sp.sign(sp.Poly(numerical, u).LC()))
        energy_roots.extend(roots(numerical, u))
    vacuum = (
        response.subs({u: -2 * sp.pi * a, j: 0})
        - 2
        * sp.exp(-2 * sp.pi)
        * response.subs({u: 2 * sp.pi * (1 - a), j: 1})
        + sp.exp(-4 * sp.pi)
        * response.subs({u: 2 * sp.pi * (2 - a), j: 0})
    )
    vacuum = sp.expand(vacuum.subs(c, 1 / (4 * sp.pi**2))).evalf(35)
    vacuum_roots = roots(vacuum, a)
    g = max(energy_roots, default=0) / (2 * np.pi)
    record = {
        "order": order,
        "all_central_factorial_leading_coefficients_positive": all(
            x > 0 for x in leading_signs.values()
        ),
        "leading_signs": leading_signs,
        "largest_positive_coefficient_root_in_energy": g,
        "numerical_positive_vacuum_polynomial_roots": vacuum_roots,
        "g_over_largest_vacuum_root": g / max(vacuum_roots)
        if vacuum_roots
        else None,
        "status": "symbolic Fourier identity exact; root locations exploratory",
        "global_primary_cone_certified": False,
    }
    records.append(record)
    print(json.dumps(record), flush=True)

Path(__file__).with_suffix(".json").write_text(
    json.dumps(
        {
            "family": "anti-Fourier projection of (2*pi*E)*C_m(J)",
            "records": records,
            "spectral_bound_claimed": False,
        },
        indent=2,
    )
    + "\n"
)
