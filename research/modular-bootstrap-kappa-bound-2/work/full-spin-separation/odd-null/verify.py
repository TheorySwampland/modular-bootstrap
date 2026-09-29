# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Normalization and local-limit diagnostics for the odd-null hierarchy."""

import json
import mpmath as mp


mp.mp.dps = 120
pi = mp.pi


def weights(m, L):
    b = L / (2 * m)
    result = {0: mp.mpf(1)}
    for k in range(m):
        c = mp.cos(b * (2 * k + 1))
        factor = {-2: mp.mpf("0.25"), -1: -c, 0: c**2 + mp.mpf("0.5"), 1: -c, 2: mp.mpf("0.25")}
        nxt = {}
        for i, value in result.items():
            for j, coefficient in factor.items():
                nxt[i + j] = nxt.get(i + j, mp.mpf(0)) + value * coefficient
        result = nxt
    return b, result


def normalized_product(m, L, J):
    ratio = lambda k: mp.sin(L * J / (4 * m)) / mp.sin(L * (2 * k + 1) / (4 * m))
    return mp.fprod((1 - ratio(k)**2)**2 for k in range(m))


def scaled_vacuum(m, A, r):
    L = pi / (1 + r**2)
    t = pi * r / (1 + r**2)
    b, coeff = weights(m, L)
    def atom(k):
        theta = k * b
        z = t + 1j * theta
        rate = pi**2 * t / (t**2 + theta**2)
        pref = pi / mp.sqrt(t**2 + theta**2)
        ordinary = mp.exp(8 * A * (rate - pi * r)) * abs(1 - mp.exp(-4 * pi**2 / z))**2
        cusp = mp.exp(2 * A * rate - 8 * pi * A * r) * abs(1 + mp.exp(-pi**2 / z))**2 / 2
        return pref * (ordinary - cusp)
    value = mp.fsum(c * atom(k) for k, c in coeff.items()) * r**(2 * m - 1)
    double_factorial = mp.fprod(range(1, 4 * m, 2))
    target = double_factorial * (2 * pi * A / m**2)**(2 * m)
    return value / target


def main():
    moment = []
    for m in [1, 2, 3, 5]:
        # At the limiting zero root angles, the filter is (cos(theta)-1)^(2m).
        coefficient = {0: mp.mpf(1)}
        for _ in range(2 * m):
            nxt = {}
            for k, c in coefficient.items():
                for j, a in [(-1, mp.mpf("0.5")), (0, mp.mpf(-1)), (1, mp.mpf("0.5"))]:
                    nxt[k + j] = nxt.get(k + j, mp.mpf(0)) + c * a
            coefficient = nxt
        assert all(mp.fsum(c * mp.mpf(k)**degree for k, c in coefficient.items()) == 0 for degree in range(4 * m))
        first = mp.fsum(c * (mp.mpf(k) / (2 * m))**(4 * m) for k, c in coefficient.items())
        expected = mp.factorial(4 * m) / (2**(2 * m) * (2 * m)**(4 * m))
        assert abs(first / expected - 1) < mp.mpf("1e-105")
        moment.append({"m": m, "first_moment_ratio": mp.nstr(first / expected, 12)})

    vacuum = []
    for m, A in [(1, mp.mpf(1)), (2, mp.mpf("1.3")), (3, mp.sqrt(2))]:
        for r in [100, 300, 1000]:
            ratio = scaled_vacuum(m, A, mp.mpf(r))
            assert ratio > 0
            vacuum.append({"m": m, "A": mp.nstr(A, 12), "r": r, "asymptotic_ratio": mp.nstr(ratio, 18)})

    local_limit, variation = [], []
    for L in [pi / 2, 3 * pi / 4]:
        for m in [8, 32, 128]:
            J = mp.mpc("0.3", "0.2")
            error = abs(normalized_product(m, L, J) - mp.cos(pi * J / 2)**2)
            local_limit.append({"L_over_pi": mp.nstr(L / pi, 4), "m": m, "complex_argument": "0.3+0.2i", "absolute_error": mp.nstr(error, 14)})
        rate = 8 / L * mp.quad(lambda u: mp.log(mp.cot(u)), [0, L / 2])
        assert rate > 0
        for m in [4, 8, 16]:
            b, coefficient = weights(m, L)
            p0 = mp.fprod((1 - mp.cos(b * (2 * k + 1)))**2 for k in range(m))
            total = mp.fsum(abs(c) for c in coefficient.values()) / p0
            special = mp.fprod(mp.cot(L * (2 * k + 1) / (4 * m))**4 for k in range(m))
            assert abs(total / special - 1) < mp.mpf("1e-95")
            assert all(((-1)**k) * c > 0 for k, c in coefficient.items())
            variation.append({"L_over_pi": mp.nstr(L / pi, 4), "m": m, "log_TV_over_m": mp.nstr(mp.log(total) / m, 16), "limit_rate": mp.nstr(rate, 16), "exact_product_ratio": mp.nstr(total / special, 10)})

    print(json.dumps({"status": "PASS", "precision_decimal_digits": mp.mp.dps, "moment_check": moment, "complete_vacuum_asymptotic_check": vacuum, "local_complex_limit_check": local_limit, "total_variation_check": variation, "scope": "Analytic proofs establish finite-window separation and the exact total-variation rate; these finite checks verify normalization."}, indent=2))


if __name__ == "__main__":
    main()
