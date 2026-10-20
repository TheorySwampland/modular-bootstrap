"""Check the explicit exponential margins using rational arithmetic only.

This checks constants, not the spectral or analytic arguments in the notes.
The only imported numerical facts are the elementary bounds 3.14 < pi < 22/7.
Run with: uv run python <path-to-this-file>
"""

from fractions import Fraction as Q
import json


def exp_lower(value: Q, degree: int = 80) -> Q:
    """A strict rational lower bound for exp(value), for positive value."""
    assert value > 0
    term = Q(1)
    result = term
    for index in range(1, degree + 1):
        term *= value / index
        result += term
    return result


def main() -> None:
    pi_lower, pi_upper = Q(157, 50), Q(22, 7)
    sqrt_two_upper = Q(70711, 50000)
    assert sqrt_two_upper**2 > 2
    assert Q(99, 100) / (Q(989, 1000)**2 + Q(99, 100)**2) < Q(253, 500)
    assert Q(101, 100) / (2 * Q(99, 100)**2) < Q(129, 250)

    cutoff_rate_lower = 2 * pi_lower * (Q(297, 200) - sqrt_two_upper)
    assert cutoff_rate_lower > Q(11, 25)
    assert Q(1, 50) < pi_lower / 100

    assert exp_lower(Q(987, 100)) > 19200
    assert exp_lower(Q(16, 5)) > 24
    assert exp_lower(Q(4383, 1000)) > 80

    reserve_frame_loss_upper = pi_upper / 100 + (1 + Q(987, 100)) / 50
    jacobian_loss_upper = pi_upper / 100 + (1 + Q(16, 5)) / 50
    rounding_rate_lower = 3 * pi_lower - Q(2, 50) * Q(4383, 1000)
    assert reserve_frame_loss_upper < Q(249, 1000) < Q(11, 25)
    assert jacobian_loss_upper < Q(3, 25)
    assert rounding_rate_lower > Q(231, 25)

    print(json.dumps({
        "status": "all rational margin checks passed",
        "scope": "constant inequalities only; not a proof verifier",
        "pi_bounds_used": [str(pi_lower), str(pi_upper)],
        "cutoff_rate_lower": str(cutoff_rate_lower),
        "reserve_frame_loss_upper": str(reserve_frame_loss_upper),
        "jacobian_loss_upper": str(jacobian_loss_upper),
        "rounding_rate_lower": str(rounding_rate_lower),
    }, indent=2))


if __name__ == "__main__":
    main()
