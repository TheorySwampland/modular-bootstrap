#!/usr/bin/env -S uv run --with python-flint
"""Continuous finite-moment obstacle profiles for the certified physical model.

Contact root isolation and interval moments certify the finite candidate's
residual. They do not, by themselves, identify the actual physical minimizer.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import time
from pathlib import Path

from flint import arb, arb_mat, ctx

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("contact", HERE / "physical-obstacle-contact.py")
CONTACT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CONTACT)


def vector(values):
    return arb_mat([[arb(value)] for value in values])


def entries(v):
    return [v[i, 0] for i in range(v.nrows())]


def midpoint(m):
    return arb_mat([[m[i, j].mid() for j in range(m.ncols())] for i in range(m.nrows())])


def dot(u, v):
    return (u.transpose() * v)[0, 0]


def encode(value, digits=70):
    if isinstance(value, arb):
        return value.str(digits)
    if isinstance(value, arb_mat):
        return [encode(value[i, 0], digits) for i in range(value.nrows())]
    if isinstance(value, dict):
        return {str(k): encode(v, digits) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v, digits) for v in value]
    return value


def abs_upper(x):
    return abs(x).upper()


class Solver:
    def __init__(self, model):
        self.model = model
        self.geometry = CONTACT.ContactGeometry(K=model["order"])
        self.n = self.geometry.size
        self.I = arb_mat(self.n, self.n)
        for i in range(self.n):
            self.I[i, i] = 1
        matrix = arb_mat([[arb(x) for x in row] for row in model["matrix_H"]])
        self.H = midpoint((matrix + matrix.transpose()) / 2)
        self.S = midpoint(arb_mat([[arb(x) for x in row] for row in model["matrix_S_correction"]]))
        self.f = midpoint(vector(model["source_f"]))
        self.t = midpoint(vector(model["price_D"]))
        self.h = midpoint(vector(model["price_C"]))
        self.Gamma = arb(model["capacity_Gamma"]).mid()
        self.ones = arb_mat(self.n, 1)
        for offset in self.geometry.offset.values():
            self.ones[offset, 0] = 1
        self.source_error = []
        self.kernel_error = []
        for row in range(3):
            start, width = self.geometry.offset[row], self.geometry.width[row]
            self.source_error.append(
                arb(model["actual_error"]["source_row"][row])
                + sum(abs_upper(arb(model["source_f"][i]) - self.f[i, 0]) for i in range(start, start + width))
            )
            kernel_row = []
            for column in range(3):
                other, count = self.geometry.offset[column], self.geometry.width[column]
                kernel_row.append(
                    arb(model["actual_error"]["kernel_row"][row][column])
                    + sum(abs_upper(matrix[i, j] - self.H[i, j])
                          for i in range(start, start + width) for j in range(other, other + count))
                )
            self.kernel_error.append(kernel_row)

    def state(self, g, B, operator, f_eff, certify=False):
        contact = self.geometry.contacts(entries(g), B, certify=certify)
        gram, linear = self.geometry.moments(contact)
        moments = -gram * g
        residual = g - f_eff - operator * moments
        return contact, gram, linear, moments, residual

    def probe(self, B):
        values = []
        for spin, bands in self.geometry.domain(B).items():
            for lower, upper in bands:
                for k in range(65):
                    t = arb(k) / 64
                    if spin:
                        lo, hi = (lower / spin).acosh(), (upper / spin).acosh()
                        energy = spin * (lo + (hi - lo) * t).cosh()
                    else:
                        energy = (lower.log() + (upper.log() - lower.log()) * t).exp()
                    values.append((energy, spin))
        return values

    def sampled_norm(self, coeff, probe):
        values = entries(coeff)
        return max(float(abs_upper(self.geometry.evaluate(values, E, j))) for E, j in probe)

    def solve(self, B, *, operator=None, f_eff=None, initial=None, max_iter=40):
        operator = self.H if operator is None else operator
        f_eff = self.f if f_eff is None else f_eff
        g = midpoint(f_eff if initial is None else initial)
        probe = self.probe(B)
        source_scale = max(1.0, self.sampled_norm(f_eff, probe))
        history = []
        for iteration in range(max_iter):
            state = self.state(g, B, operator, f_eff)
            _, gram, _, _, residual = state
            error = self.sampled_norm(residual, probe)
            history.append({"iteration": iteration, "sampled_residual": error})
            print(json.dumps({"B": str(B), **history[-1]}), flush=True)
            if error <= 1e-25 * source_scale:
                break
            system = midpoint(self.I + operator * gram)
            proposal = midpoint(system.solve(f_eff, algorithm="approx"))
            accepted = False
            for backtrack in range(16):
                step = arb(1) / (2**backtrack)
                candidate = midpoint(g + step * (proposal - g))
                candidate_state = self.state(candidate, B, operator, f_eff)
                candidate_error = self.sampled_norm(candidate_state[-1], probe)
                if candidate_error < error or candidate_error <= 1e-25 * source_scale:
                    g = candidate
                    history[-1]["step"] = float(step)
                    accepted = True
                    break
            if not accepted:
                raise RuntimeError(f"Continuous Newton stalled at B={B}, residual={error}")
        else:
            raise RuntimeError(f"Continuous Newton iteration limit at B={B}")
        # This is the only root-completeness pass during each profile solve.
        contact, gram, linear, moments, residual = self.state(g, B, operator, f_eff, certify=True)
        full_gram, _ = self.geometry.moments(self.geometry.domain(B))
        residual_range = self.geometry.range_bounds(entries(residual), self.geometry.domain(B))
        residual_sup = max(max(abs_upper(lo), abs_upper(hi)) for lo, hi in residual_range.values())
        # range_bounds chooses exact midpoint coefficients; include discarded radii.
        residual_sup += sum(x.rad() for x in entries(residual))
        mass = -dot(linear, g)
        norm2 = dot(g, gram * g)
        energy = norm2 + dot(moments, operator * moments)
        shaped_contact = {
            spin: [tuple((E + (E**2 - spin**2).sqrt()) / 2 for E in interval)
                   for interval in intervals]
            for spin, intervals in contact.items()
        }
        return {
            "B": str(B), "switching_coefficients": g, "moment_vector": moments,
            "contact_interval": contact, "contact_shaped_radius": shaped_contact,
            "mass": mass, "density_L2_squared": norm2,
            "finite_energy": energy, "finite_objective": energy / 2 + dot(f_eff, moments),
            "complementarity_defect": energy + dot(f_eff, moments),
            "residual_sup": residual_sup,
            "residual_L2_squared": dot(residual, full_gram * residual),
            "history": history, "root_complete": True,
        }

    def profile(self, B):
        answer = self.solve(B)
        gram, _ = self.geometry.moments(self.geometry.domain(B))
        g_clear = (self.I + self.H * gram).solve(self.f)
        clearing_energy = dot(self.f, gram * g_clear)
        answer["full_clearing_energy"] = clearing_energy
        answer["energy_ratio"] = answer["finite_energy"] / clearing_energy
        m = answer["moment_vector"]
        exterior = self.f + self.H * m
        band = self.geometry.domain(B)
        outer = self.geometry.domain(self.geometry.C_exact)
        warm = {j: [(band[j][0][1], outer[j][0][1])] if band[j] else outer[j] for j in outer}
        answer["outer_range"] = self.geometry.range_bounds(entries(exterior), warm)
        boundary = {}
        cutoff = arb(B)
        flux = arb(0)
        for j in range(3):
            if not band[j]:
                continue
            value = self.geometry.evaluate(entries(exterior), band[j][-1][1], j)
            boundary[j] = value
            if value < 0:
                flux += (1 if j == 0 else 2) * value**2 / cutoff
        answer["incoming_boundary"] = boundary
        answer["finite_obstacle_flux"] = flux
        maximum_source_error = max(x.upper() for x in self.source_error)
        maximum_kernel_error = max(x.upper() for row in self.kernel_error for x in row)
        answer["actual_source_and_kernel_residual_bound"] = (
            maximum_source_error + maximum_kernel_error * abs_upper(answer["mass"])
        )
        answer["actual_energy_error_bound"] = maximum_kernel_error * answer["mass"]**2
        answer["actual_minimizer_certified"] = False
        return answer

    def buffered_certificate(self, B="0.65", buffer="1e-8"):
        buffer = arb(buffer)
        answer = self.solve(B, f_eff=self.f - buffer * self.ones)
        m = answer["moment_vector"]
        exterior = self.f + self.H * m
        band = self.geometry.domain(B)
        whole = self.geometry.domain(self.geometry.C_exact)
        warm = {j: [(band[j][0][1], whole[j][0][1])] if band[j] else whole[j] for j in whole}
        ranges = self.geometry.range_bounds(entries(exterior), warm)
        coefficient_radius = sum(x.rad() for x in entries(exterior))
        outer_lower = min(value[0] for value in ranges.values()) - coefficient_radius
        source_error = max(x.upper() for x in self.source_error)
        kernel_error = max(x.upper() for row in self.kernel_error for x in row)
        comparison_error = source_error + kernel_error * abs_upper(answer["mass"])
        inside_margin = buffer - answer["residual_sup"] - comparison_error
        outside_margin = outer_lower - comparison_error
        energy_upper = (answer["finite_energy"] + kernel_error * answer["mass"]**2).upper()
        if not inside_margin > 0 or not outside_margin > 0:
            raise RuntimeError("The actual full-annulus positivity margins did not certify")
        answer.update({
            "buffer": buffer, "source_error": source_error, "kernel_error": kernel_error,
            "actual_comparison_error": comparison_error,
            "outer_finite_range": ranges, "outer_coefficient_radius": coefficient_radius,
            "actual_inner_margin": inside_margin, "actual_outer_margin": outside_margin,
            "actual_repair_energy_upper": energy_upper,
            "actual_repair_root_energy_upper": energy_upper.sqrt().upper(),
            "switching_exact_dyadic": [str(x.fmpq()) for x in entries(answer["switching_coefficients"])],
            "certified": True,
            "meaning": "The exact ordinary compact lift of this nonnegative density preserves the old inner band, protected unit atom and threshold, and is strictly positive on the complete remaining annulus.",
        })
        return answer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=Path, default=HERE / "physical-obstacle-model.json")
    parser.add_argument("--output", type=Path, default=HERE / "physical-obstacle-profile.json")
    parser.add_argument("--cutoff", nargs="+", default=["0.65", "0.85", "1.05", "1.18"])
    parser.add_argument("--digits", type=int, default=300)
    parser.add_argument("--buffered-only", action="store_true", help="Append the new buffered certificate to an existing profile export")
    args = parser.parse_args()
    ctx.dps = args.digits
    started = time.monotonic()
    model = json.loads(args.model.read_text())
    solver = Solver(model)
    profiles = []
    output = json.loads(args.output.read_text()) if args.buffered_only else {
        "status": "certified positive ordinary repair and continuous finite-model contact diagnostic",
        "case": model["case"], "model": str(args.model), "digits": args.digits,
        "profile": profiles,
        "limitation": "The buffered candidate certifies a positive ordinary compact repair at this charge. The four zero-buffer profiles are finite-model diagnostics; no physical minimizer enclosure or charge-uniform conclusion.",
    }
    for B in ([] if args.buffered_only else args.cutoff):
        profiles.append(encode(solver.profile(B)))
        output["elapsed_seconds"] = time.monotonic() - started
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    witnesses = {}
    for j in (0, 1):
        energy = solver.geometry.D if j == 0 else solver.geometry.D + arb(1) / (4 * solver.geometry.D)
        finite = solver.geometry.evaluate(entries(solver.h), energy, j)
        start, width = solver.geometry.offset[j], solver.geometry.width[j]
        error = arb(model["actual_error"]["price_C_row"][j]) + sum(
            abs_upper(arb(model["price_C"][i]) - solver.h[i, 0]) for i in range(start, start + width)
        )
        witnesses[j] = {"energy": energy, "finite_price_C": finite, "actual_error": error,
                        "actual_interval": finite + arb(0, error.upper())}
    output["actual_price_C_sign_witness"] = encode(witnesses)
    output["buffered_full_annulus_certificate"] = encode(solver.buffered_certificate())
    output["elapsed_seconds"] = time.monotonic() - started
    args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
