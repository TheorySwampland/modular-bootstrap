"""Exact rational certificate for a scalar polynomial-kernel separation.

All assertions use fractions and a proved exponential Taylor remainder.
There is no floating-point sampling and no dependency beyond Python.
"""

from fractions import Fraction as Q


def exp_interval(x):
    """Enclose exp(x), using a degree-40 Taylor polynomial and geometric tail."""
    assert abs(x) <= 4
    if x < 0:
        lower, upper = exp_interval(-x)
        return 1 / upper, 1 / lower
    term = Q(1)
    total = term
    for k in range(1, 41):
        term *= x / k
        total += term
    first_omitted = term * x / 41
    tail = first_omitted / (1 - x / 42)
    return total, total + tail


def exact(x):
    return x, x


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def sub(left, right):
    return left[0] - right[1], left[1] - right[0]


def mul(left, right):
    products = [a * b for a in left for b in right]
    return min(products), max(products)


def scale(interval, factor):
    return mul(interval, exact(factor))


def positive(name, interval):
    assert interval[0] > 0, name
    print("Certified:", name)


p = scale(exp_interval(Q(-2)), Q(1, 2))
one_plus_p = add(exact(Q(1)), p)

# exp(a) has a positive derivative, so these comparisons certify the
# logarithmic inequalities appearing in the analytic proof.
positive(
    "log((exp(-1.98)-p)/(1+p)) > -2.719016",
    sub(
        sub(exp_interval(Q(-99, 50)), p),
        mul(one_plus_p, exp_interval(Q(-339877, 125000))),
    ),
)
positive(
    "log(2 exp(2)+1) > 2.75862",
    sub(
        add(scale(exp_interval(Q(2)), Q(2)), exact(Q(1))),
        exp_interval(Q(137931, 50000)),
    ),
)
positive(
    "log((p-exp(-3.4))/(1+p)) < -3.438",
    sub(
        mul(one_plus_p, exp_interval(Q(-1719, 500))),
        sub(p, exp_interval(Q(-17, 5))),
    ),
)
positive(
    "log((p-exp(-3.8))/(1+p)) < -3.1599",
    sub(
        mul(one_plus_p, exp_interval(Q(-31599, 10000))),
        sub(p, exp_interval(Q(-19, 5))),
    ),
)
positive(
    "sqrt(.99) > .9949874",
    exact(Q(99, 100) - Q(4974937, 5000000) ** 2),
)
positive(
    "sqrt(1.7) < 1.3038405",
    exact(Q(2607681, 2000000) ** 2 - Q(17, 10)),
)
positive(
    "sqrt(1.9) < 1.378405",
    exact(Q(275681, 200000) ** 2 - Q(19, 10)),
)

# Elementary arithmetic for F(x)=2 sqrt(x)-(17/20)x
# +(1/25) log(abs(exp(-2x)-p)/(1+p)).
low = 2 * Q(4974937, 5000000) - Q(17, 20) * Q(99, 100)
low -= Q(1, 25) * Q(339877, 125000)
assert low == Q(12996427, 12500000)  # 1.03971416
assert low > Q(103971, 100000)

near_high = Q(23, 20) - Q(1, 25) * Q(137931, 50000)
far_one = Q(20, 17) - Q(1, 25) * Q(1719, 500)
far_two = Q(1162681, 1000000) - Q(1, 25) * Q(31599, 10000)
far_three = Q(114181, 100000) - Q(1, 25) * Q(137931, 50000)
for bound in (near_high, far_one, far_two, far_three):
    assert bound < Q(51983, 50000)  # 1.03966

print("Conclusion: F(.99) > 1.03971416 > 1.03971.")
print("Together with the analytic interval argument: sup_{x>=1} F(x) < 1.03966.")
