"""Numerical illustration of finite-jet-barrier.md, not a proof certificate.

Run: uv run --with mpmath python <this-file>
"""

import json

import mpmath as mp


def run(a_text, order=2, kappa_text="0.5"):
    mp.mp.dps = max(300, int(6 * float(a_text)) + 100)
    a, kappa = mp.mpf(a_text), mp.mpf(kappa_text)
    beta = 2 * mp.pi
    root_a = mp.sqrt(a)
    mass = mp.exp(beta * a) * (1 - mp.exp(-beta)) ** 2

    def chiral(u):
        return mp.sqrt(beta / u) * mp.exp(2 * mp.pi**2 * a / u) * (
            1 - mp.exp(-4 * mp.pi**2 / u)
        )

    def mgf(t):
        return mp.exp(-t * root_a / 2) * chiral(beta - t / root_a) / chiral(beta)

    moments = [mp.diff(mgf, 0, n) for n in range(order + 1)]
    basis = [(m, n) for m in range(order + 1) for n in range(order + 1 - m)]

    def polynomial(z):
        return mp.matrix([z[0] ** m * z[1] ** n for m, n in basis])

    roots, weights = mp.gauss_quadrature(order + 1, "hermite")
    roots = [r / mp.sqrt(mp.pi) for r in roots]
    weights = [w / mp.sqrt(mp.pi) for w in weights]
    nodes, spins, probabilities, selected = [], [], [], []
    for i in range(order + 1):
        for j in range(order + 1):
            x, y = a / 2 + root_a * roots[i], a / 2 + root_a * roots[j]
            spin = int(mp.nint(x - y))
            x = y + spin
            if i + j <= order:
                selected.append(len(nodes))
            nodes.append((x, y))
            spins.append(spin)
            probabilities.append(weights[i] * weights[j])

    normalized = [((x - a / 2) / root_a, (y - a / 2) / root_a) for x, y in nodes]
    gap_point = ((kappa - 1) * root_a / 2,) * 2
    target = mp.matrix([moments[m] * moments[n] for m, n in basis])
    target -= mp.exp(-beta * kappa * a) / mass * polynomial(gap_point)
    matrix = mp.matrix(len(basis), len(nodes))
    for i in range(len(nodes)):
        matrix[:, i] = polynomial(normalized[i])
    gaussian_weights = mp.matrix(probabilities)
    diagonal = mp.diag(probabilities)
    gram = matrix * diagonal * matrix.T
    correction = diagonal * matrix.T * mp.lu_solve(gram, target - matrix * gaussian_weights)
    probabilities = list(gaussian_weights + correction)
    assert min(probabilities) > 0

    multiplicities = [
        int(mp.nint(mass * weight * mp.exp(beta * (x + y))))
        for weight, (x, y) in zip(probabilities, nodes)
    ]

    def residual(shifts):
        value = -target.copy()
        for i, ((x, y), d) in enumerate(zip(nodes, multiplicities)):
            t = shifts[selected.index(i)] if i in selected else mp.mpf(0)
            point = ((x + t / 2 - a / 2) / root_a, (y + t / 2 - a / 2) / root_a)
            value += d * mp.exp(-beta * (x + y + t)) / mass * polynomial(point)
        return value

    shifts = mp.matrix(len(selected), 1)
    before = mp.norm(residual(shifts), p=mp.inf)
    for _ in range(3):
        jacobian = mp.matrix(len(basis), len(selected))
        for col, i in enumerate(selected):
            x, y = nodes[i]
            t = shifts[col]
            zx, zy = (x + t / 2 - a / 2) / root_a, (y + t / 2 - a / 2) / root_a
            amplitude = multiplicities[i] * mp.exp(-beta * (x + y + t)) / mass
            for row, (m, n) in enumerate(basis):
                derivative = -beta * zx**m * zy**n
                if m:
                    derivative += m * zx ** (m - 1) * zy**n / (2 * root_a)
                if n:
                    derivative += n * zx**m * zy ** (n - 1) / (2 * root_a)
                jacobian[row, col] = amplitude * derivative
        shifts -= mp.lu_solve(jacobian, residual(shifts))
    after = mp.norm(residual(shifts), p=mp.inf)
    actual_energies = [x + y + (shifts[selected.index(i)] if i in selected else 0) for i, (x, y) in enumerate(nodes)]
    assert min(actual_energies) > kappa * a
    assert all(d >= 1 for d in multiplicities)
    spin_error = max(abs(x - y - spin) for (x, y), spin in zip(nodes, spins))
    assert spin_error < 100 * mp.eps * a
    actual_nodes = [
        (x + (shifts[selected.index(i)] / 2 if i in selected else 0),
         y + (shifts[selected.index(i)] / 2 if i in selected else 0))
        for i, (x, y) in enumerate(nodes)
    ]

    def reduced(u, v):
        value = mp.exp(a * (u + v) / 2) * (1 - mp.exp(-u)) * (1 - mp.exp(-v))
        value += mp.exp(-(u + v) * kappa * a / 2)
        value += sum(d * mp.exp(-u * x - v * y) for d, (x, y) in zip(multiplicities, actual_nodes))
        return value / mass

    def crossing(u, v):
        return reduced(u, v) - beta / mp.sqrt(u * v) * reduced(beta**2 / u, beta**2 / v)

    crossing_error = max(abs(mp.diff(crossing, (beta, beta), (m, n))) for m, n in basis)
    result = {
        "a": a_text,
        "N": order,
        "kappa": kappa_text,
        "bulk_node_count": len(nodes),
        "constraint_count": len(basis),
        "minimum_real_probability": mp.nstr(min(probabilities), 12),
        "minimum_bulk_energy": mp.nstr(min(actual_energies), 12),
        "gap_energy": mp.nstr(kappa * a, 12),
        "rounding_error_log10": mp.nstr(mp.log10(before), 12),
        "corrected_error_log10": mp.nstr(mp.log10(after), 12),
        "maximum_normalized_crossing_derivative_log10": mp.nstr(mp.log10(crossing_error), 12),
        "maximum_shift_log10": mp.nstr(mp.log10(mp.norm(shifts, p=mp.inf)), 12),
        "minimum_multiplicity_digit_count": min(len(str(d)) for d in multiplicities),
        "precision_digits": mp.mp.dps,
        "spin_definition": "x = y + J with stored integer J; energy repair shifts both by t/2",
    }
    return result


if __name__ == "__main__":
    print(json.dumps([run("30"), run("30.125"), run("30.125", order=3)], ensure_ascii=False, indent=2))
