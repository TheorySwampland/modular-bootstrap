# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath"]
# ///
"""Audit the exact trace formula, square-root monodromy, and dyadic inversion."""

import json

import mpmath as mp

mp.mp.dps = 100
tol = mp.mpf("1e-85")


def parameters(r, root_l=None, root_b=None):
    if root_l is None:
        root_l = mp.sqrt(1 + r*r)
    if root_b is None:
        root_b = mp.sqrt(mp.mpf(".25") + r*r)
    L = mp.pi / (1 + r*r)
    c = mp.cos(L/2)
    return {
        "L": L, "t": mp.pi*r/(1+r*r), "c": c, "w": mp.mpf(".5") + c*c,
        "q": mp.pi*(r + 1/r), "m": mp.pi*r*(1+r*r)/(r*r+mp.mpf(".25")),
        "d": mp.pi*r, "beta": mp.pi*(1+r*r)/(2*(r*r+mp.mpf(".25"))),
        "R0": (1+r*r)/r, "Rb": (1+r*r)/root_b, "RL": root_l,
    }


def original_kernel(p, energy, spin):
    def crossed(k):
        return (
            p["w"]*p["R0"]*mp.exp(-k*p["q"]*energy)
            - 2*p["c"]*p["Rb"]*mp.exp(-k*p["m"]*energy)*mp.cos(k*p["beta"]*spin)
            + p["RL"]/2*mp.exp(-k*p["d"]*energy)*((-1)**spin if k == 1 else 1)
        )
    direct = (mp.cos(p["L"]*spin/2)-p["c"])**2 * mp.exp(-p["t"]*energy) if spin % 2 else 0
    return direct - crossed(4) + (-1)**spin*crossed(1)/2


def thermal(atoms, s, theta=0):
    return mp.fsum(weight*mp.exp(-s*energy)*mp.cos(theta*spin) for energy, spin, weight in atoms)


def trace_formula(atoms, p):
    def P(s, theta=0):
        return thermal(atoms, s, theta)
    def odd(s, theta):
        return (P(s, theta) - P(s, theta+mp.pi))/2
    return (
        p["w"]*odd(p["t"], 0) - 2*p["c"]*odd(p["t"], p["L"]/2) + odd(p["t"], p["L"])/2
        + p["w"]*p["R0"]*(-P(4*p["q"]) + P(p["q"], mp.pi)/2)
        + p["c"]*p["Rb"]*(2*P(4*p["m"], 4*p["beta"]) - P(p["m"], p["beta"]+mp.pi))
        + p["RL"]/4*(P(p["d"]) - 2*P(4*p["d"]))
    )


def lift_loop(base):
    start = mp.mpc(".2", "1")
    segment = [base + (start-base)*k/80 for k in range(81)]
    circle = [mp.j + mp.mpf(".2")*mp.exp(2*mp.pi*mp.j*k/360) for k in range(1, 361)]
    back = [start + (base-start)*k/80 for k in range(1, 81)]
    root_l = mp.sqrt(1+base*base)
    root_b = mp.sqrt(mp.mpf(".25")+base*base)
    initial_l, initial_b = root_l, root_b
    for r in segment + circle + back:
        next_l = mp.sqrt(1+r*r)
        next_b = mp.sqrt(mp.mpf(".25")+r*r)
        root_l = min((next_l, -next_l), key=lambda z: abs(z-root_l))
        root_b = min((next_b, -next_b), key=lambda z: abs(z-root_b))
    assert abs(root_l + initial_l) < tol
    assert abs(root_b - initial_b) < tol
    return root_l, root_b


examples = [
    [(mp.mpf("3.5"), 3, mp.mpf(1))],
    [(mp.mpf(".5"), 0, mp.mpf(2)), (mp.mpf("3.5"), 3, mp.mpf(-1)), (mp.mpf(6), 4, mp.mpf(1)/3)],
    [(mp.mpf(4), 3, mp.mpf(1)), (mp.mpf(4), -3, mp.mpf(-1))],
]
assert all(energy >= abs(spin) for atoms in examples for energy, spin, _ in atoms)
record = []
for index, atoms in enumerate(examples):
    identity_error = mp.mpf(0)
    for r in [mp.mpf(".35"), mp.mpf("1.2"), mp.mpc(".7", ".2")]:
        p = parameters(r)
        original = mp.fsum(weight*original_kernel(p, energy, spin) for energy, spin, weight in atoms)
        expanded = trace_formula(atoms, p)
        identity_error = max(identity_error, abs(original-expanded)/max(1, abs(original)))
    assert identity_error < tol

    base = mp.mpf(".8")
    p0 = parameters(base)
    root_l, root_b = lift_loop(base)
    continued = trace_formula(atoms, parameters(base, root_l, root_b))
    initial = trace_formula(atoms, p0)
    expected = -p0["RL"]/2*(thermal(atoms, mp.pi*base) - 2*thermal(atoms, 4*mp.pi*base))
    monodromy_error = abs(continued-initial-expected)
    assert monodromy_error < tol

    s = mp.mpc("1.3", ".4")
    P = lambda z: thermal(atoms, z)
    Q = lambda z: P(z)-2*P(4*z)
    N = 160
    reconstructed = -mp.fsum(mp.mpf(2)**(-n)*Q(s/mp.mpf(4)**n) for n in range(1, N+1))
    remainder = mp.mpf(2)**(-N)*P(s/mp.mpf(4)**N)
    finite_inversion_error = abs(P(s)-reconstructed-remainder)
    assert finite_inversion_error < tol
    N = 320
    reconstructed = -mp.fsum(mp.mpf(2)**(-n)*Q(s/mp.mpf(4)**n) for n in range(1, N+1))
    infinite_approximation_error = abs(P(s)-reconstructed)
    assert infinite_approximation_error < mp.mpf("1e-90")
    record.append({
        "example": index, "atom_count": len(atoms),
        "trace_identity_relative_error": mp.nstr(identity_error, 12),
        "monodromy_absolute_error": mp.nstr(monodromy_error, 12),
        "finite_inversion_identity_error": mp.nstr(finite_inversion_error, 12),
        "320_term_reconstruction_error": mp.nstr(infinite_approximation_error, 12),
    })

print(json.dumps({
    "passed": True, "precision_digit": mp.mp.dps,
    "loop": "Based at r=.8, then .2+i, one circle of radius .2 around i, and return; RL flips, Rb does not.",
    "example": record,
    "scope": "Audits exact formula and branch tracking on atomic signed examples. The entire-transform nullspace theorem is proved analytically in REPORT.md."
}, indent=2))
