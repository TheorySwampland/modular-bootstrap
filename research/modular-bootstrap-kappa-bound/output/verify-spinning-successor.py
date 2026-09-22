#!/usr/bin/env python3
"""Exact algebra and benchmark factors for the successor angular witness."""
from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path


def main():
    algebra_path = Path(__file__).with_name("verify-scalar-shell.py")
    spec = importlib.util.spec_from_file_location("scalar_weyl", algebra_path)
    algebra = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(algebra)
    D = {(0, 0, 0): F(1, 4), (1, 0, 1): F(-1),
         (2, 0, 2): F(-1), (0, 2, 2): F(1)}
    angular = {(0, 4, 4): F(1), (1, 2, 3): F(6), (0, 2, 2): F(9)}
    successor = algebra.compose(D, angular)
    expected = {
        (0, 6, 6): F(1), (2, 4, 6): F(-1),
        (1, 4, 5): F(5), (3, 2, 5): F(-6),
        (0, 4, 4): F(85, 4), (2, 2, 4): F(-27),
        (1, 2, 3): F(-27, 2), (0, 2, 2): F(9, 4)}
    assert successor == expected
    assert all(j >= 2 and j % 2 == 0 for e, j, r in successor)
    kappa, beta, gamma = F(1, 10), F(1, 5), F(1, 4)
    source_factor = -4*kappa**2/(1-kappa/gamma)
    shell_factor = -4*beta**2/(1-beta/gamma)
    assert source_factor == -F(1, 15)
    assert shell_factor == -F(4, 5)
    assert source_factor-shell_factor == F(11, 15) > 0
    assert 40-2*(12+6) == 4 > 1
    record = {
        "scope": "Exact differential algebra, scalar parity, coefficient signs and Laguerre summability margin only; closure, source asymptotics and energy bounds need the analytic proof",
        "checks_passed": 6,
        "window_order": 64,
        "operator": [{"E_power": e, "J_power": j, "derivative_order": r,
                      "coefficient": str(value)}
                     for (e, j, r), value in sorted(successor.items())],
        "source_factor_over_pi_squared": str(source_factor),
        "shell_factor_over_pi_squared": str(shell_factor),
        "residual_factor_over_pi_squared": str(source_factor-shell_factor),
        "laguerre_cauchy_series_exponent": -4}
    path = Path(__file__).with_name("spinning-successor-certificate.json")
    path.write_text(json.dumps(record, indent=2)+"\n")
    print("6 exact checks passed; wrote", path.name)


if __name__ == "__main__":
    main()
