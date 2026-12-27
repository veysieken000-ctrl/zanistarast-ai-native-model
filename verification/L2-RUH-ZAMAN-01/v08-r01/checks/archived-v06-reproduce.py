#!/usr/bin/env python3
"""Reproduce the analytic examples in §§5–7 with Python's standard library.

Run python3 reproduce.py to write the result to stdout. The calculation uses
synthetic inputs and normalized units. It reads no observational datasets and
does not fit a cosmology or calibrate biological, mental or fıtrat processes.
"""

import cmath
import json
import math
from fractions import Fraction


NUMERIC_TOLERANCE = 1e-12


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def derivative(function, x):
    step = x * 1e-5
    return (function(x + step) - function(x - step)) / (2 * step)


def dust_flrw():
    """Check a=t^(2/3) against both evolution equations, with G=c=1."""
    def scale(t):
        return t ** (2 / 3)

    def density(t):
        return scale(t) ** -3 / (6 * math.pi)

    times = (0.25, 0.5, 1, 2, 5)
    residual_tolerance = 1e-8
    maximum_relative_friedmann_residual = 0
    maximum_relative_continuity_residual = 0
    acceleration_signs = []
    for t in times:
        step = t * 1e-4
        hubble = derivative(scale, t) / scale(t)
        friedmann_rhs = 8 * math.pi * density(t) / 3
        continuity_term = 3 * hubble * density(t)
        acceleration = (scale(t + step) - 2 * scale(t) + scale(t - step)) / step**2
        maximum_relative_friedmann_residual = max(
            maximum_relative_friedmann_residual,
            abs(hubble**2 - friedmann_rhs) / friedmann_rhs,
        )
        maximum_relative_continuity_residual = max(
            maximum_relative_continuity_residual,
            abs(derivative(density, t) + continuity_term) / continuity_term,
        )
        acceleration_signs.append(acceleration < 0)
    require(maximum_relative_friedmann_residual < residual_tolerance, "Friedmann relation")
    require(maximum_relative_continuity_residual < residual_tolerance, "Matter continuity")
    require(all(acceleration_signs), "Decelerating dust expansion")
    # Along a comoving path, dx^i=0 and the FLRW metric has g_tt=-1.
    proper_time = math.sqrt(-(-1)) * (times[-1] - times[0])
    return {
        "display_equation": 1,
        "sections": ["5.2", "6.1"],
        "normalized_times": list(times),
        "relative_derivative_residual_limit": residual_tolerance,
        "friedmann_and_continuity_within_limit": True,
        "deceleration_at_every_sample": True,
        "comoving_proper_time_over_sample_span": proper_time,
    }


def check_dark_sector():
    """Compare total background density, pressure and H across decompositions."""
    matter_today, constant = 0.3, 0.7
    scale_factors = (0.2, 0.5, 1, 2, 5)
    allocations = (0, 0.25, 0.5, 0.75, 1)
    for alpha in allocations:
        w_values = []
        for a in scale_factors:
            matter = matter_today * a**-3
            pressureless_density = (1 - alpha) * matter
            other_density = constant + alpha * matter
            total = pressureless_density + other_density
            reference_total = constant + matter
            require(abs(total / reference_total - 1) < NUMERIC_TOLERANCE, "Total density")
            require(
                abs(math.sqrt(total / reference_total) - 1) < NUMERIC_TOLERANCE,
                "Common flat FLRW H(a)",
            )
            w = -constant / other_density
            total_pressure = 0 * pressureless_density + w * other_density
            require(abs(total_pressure + constant) < NUMERIC_TOLERANCE, "Common total pressure")
            w_values.append(w)
        if alpha == 0:
            require(all(w == -1 for w in w_values), "Constant reference equation of state")
        else:
            pairs = zip(w_values, w_values[1:])
            require(all(first > second for first, second in pairs), "Varying equation of state")
    return {
        "section": "5.2",
        "matter_density_at_a_equal_one": matter_today,
        "constant_density": constant,
        "scale_factors": list(scale_factors),
        "alpha_values": list(allocations),
        "decompositions_checked": len(allocations) * len(scale_factors),
        "shared_density_pressure_and_hubble": True,
        "varying_w_for_positive_alpha": True,
        "tolerance": NUMERIC_TOLERANCE,
    }


def check_relative_progression():
    """Check unit invariance and show how reference choice changes the ranking."""
    counts = (20, 30)
    duration = 10

    def rates(interval, baselines):
        require(interval > 0 and all(b > 0 for b in baselines), "Positive interval and baselines")
        return [(n / interval) / b for n, b in zip(counts, baselines)]

    calibrated = rates(duration, (1, 1))
    alternate = rates(duration, (0.5, 3))
    in_minutes = rates(duration / 60, (60, 60))
    require(calibrated == in_minutes, "Invariance when changing time units")
    require(calibrated[0] < calibrated[1] and alternate[0] > alternate[1], "Baseline-sensitive order")
    return {
        "display_equation": 2,
        "section": "6.2",
        "synthetic_event_counts": list(counts),
        "common_interval_seconds": duration,
        "relative_rates_with_baselines_1_and_1": calibrated,
        "relative_rates_with_baselines_0p5_and_3": alternate,
        "same_result_in_minutes": True,
        "h4_measurement_or_rank_inferred": False,
    }


def outer(vector):
    return [[u * v.conjugate() for v in vector] for u in vector]


def close_matrix(actual, expected):
    return all(
        abs(a - b) < NUMERIC_TOLERANCE
        for row_a, row_b in zip(actual, expected)
        for a, b in zip(row_a, row_b)
    )


def check_quantum_clock():
    """Use 4x4 density matrices in the basis |00>, |01>, |10>, |11>."""
    root_two = math.sqrt(2)
    bell = (0, 1 / root_two, 1 / root_two, 0)
    omega = 2
    energy = (omega, 0, 0, -omega)  # hbar=1.
    half_identity = [[0.5, 0], [0, 0.5]]

    def clock_ket(t):
        return (cmath.exp(-0.5j * omega * t) / root_two, cmath.exp(0.5j * omega * t) / root_two)

    def selected_state(density, clock):
        # Direct contraction on C, before dividing by the outcome probability.
        return [
            [
                sum(
                    clock[c].conjugate() * density[2 * c + i][2 * d + j] * clock[d]
                    for c in range(2) for d in range(2)
                )
                for j in range(2)
            ]
            for i in range(2)
        ]

    def system_trace(density):
        return [[sum(density[2*c+i][2*c+j] for c in range(2)) for j in range(2)] for i in range(2)]

    def trace(matrix):
        return sum(row[i] for i, row in enumerate(matrix))

    require(abs(sum(abs(x)**2 for x in bell) - 1) < NUMERIC_TOLERANCE, "Bell state normalization")
    require(all(e * x == 0 for e, x in zip(energy, bell)), "Bell state is stationary")
    phases = [math.pi * n / 16 for n in range(33)]
    coherences = (0, 0.25, 0.5, 0.75, 1)
    period = 2 * math.pi / omega
    outcome_probabilities = []
    for nu in coherences:
        # This real-coherence interpolation supplements the two manuscript
        # endpoints. Its nonzero block has eigenvalues (1+nu)/2 and (1-nu)/2.
        density = [[0.0] * 4 for _ in range(4)]
        density[1][1] = density[2][2] = 0.5
        density[1][2] = density[2][1] = nu / 2
        require(min((1 + nu) / 2, (1 - nu) / 2) >= 0, "Positive density operator")
        require(abs(trace(density) - 1) < NUMERIC_TOLERANCE, "Unit trace")
        require(
            all((e - f) * density[i][j] == 0 for i, e in enumerate(energy) for j, f in enumerate(energy)),
            "Stationary density operator",
        )
        require(close_matrix(system_trace(density), half_identity), "Maximally mixed system marginal")
        if nu == 1:
            require(close_matrix(density, outer(bell)), "Coherent state matches Bell projector")
        for phase in phases:
            t = phase / omega
            selected = clock_ket(t)
            complement = (-selected[1].conjugate(), selected[0].conjugate())
            reduced = selected_state(density, selected)
            other = selected_state(density, complement)
            prob = trace(reduced).real
            require(abs(prob - 0.5) < NUMERIC_TOLERANCE, "Selected binary outcome probability")
            require(abs(trace(reduced) + trace(other) - 1) < NUMERIC_TOLERANCE, "Binary outcomes sum to one")
            recovered = [[reduced[i][j] + other[i][j] for j in range(2)] for i in range(2)]
            require(close_matrix(recovered, half_identity), "Forget outcome and recover marginal")
            conditional = [[entry / prob for entry in row] for row in reduced]
            plus_x = sum(sum(row) for row in conditional).real / 2
            require(abs(plus_x - (1 + nu * math.cos(phase)) / 2) < NUMERIC_TOLERANCE, "Conditional +x law")
            require(close_matrix(outer(selected), outer(clock_ket(t + period))), "Projector period")
            if nu == 0:
                require(close_matrix(conditional, half_identity), "Incoherent system is conditionally mixed")
            if nu == 1:
                selected_vector = tuple(
                    sum(selected[c].conjugate() * bell[2*c+i] for c in range(2)) / math.sqrt(prob)
                    for i in range(2)
                )
                require(
                    all(abs(a - b) < NUMERIC_TOLERANCE for a, b in zip(selected_vector, clock_ket(t))),
                    "Normalized conditional ket",
                )
                if abs(phase / (math.pi / 2) - round(phase / (math.pi / 2))) < NUMERIC_TOLERANCE:
                    outcome_probabilities.append(round(plus_x, 12))
    overlap = sum(a.conjugate() * b for a, b in zip(clock_ket(0), clock_ket(period / 4)))
    require(abs(abs(overlap) ** 2 - 0.5) < NUMERIC_TOLERANCE, "Nonorthogonal phase settings")
    return {
        "display_equations": [3, 4],
        "section": "6.7",
        "dimensionless_omega": omega,
        "clock_projector_period": round(period, 12),
        "phase_samples_per_coherence": len(phases),
        "coherence_samples": list(coherences),
        "conditional_checks": len(phases) * len(coherences),
        "binary_selected_probability": 0.5,
        "conditional_plus_x_at_quarter_cycles_for_bell_state": outcome_probabilities,
        "quarter_cycle_overlap_squared": 0.5,
        "stationarity_marginal_period_and_conditioning_within_tolerance": True,
        "coherence_interpolation_is_an_analytic_companion_example": True,
        "tolerance": NUMERIC_TOLERANCE,
    }


def check_joint_laws():
    half = Fraction(1, 2)
    states = [(0, 0), (0, 1), (1, 0), (1, 1)]
    correlated = {(x, y): half if x == y else 0 for x, y in states}
    anticorrelated = {(x, y): half if x != y else 0 for x, y in states}

    def marginals(joint):
        return [[sum(joint[s] for s in states if s[axis] == v) for v in (0, 1)] for axis in (0, 1)]

    def bayes_factor(numerator, denominator):
        return numerator / denominator if denominator else None

    def bernoulli_predictive(prior):
        return sum(weight * theta for theta, weight in prior)

    require(marginals(correlated) == marginals(anticorrelated) == [[half, half]] * 2, "Equal marginals")
    agree = [sum(law[s] for s in states if s[0] == s[1]) for law in (correlated, anticorrelated)]
    require(agree == [1, 0], "Distinct joint distributions")
    equal_law_factors = [bayes_factor(correlated[s], correlated[s]) for s in states]
    require(equal_law_factors == [1, None, None, 1], "Bayes factor on common support")
    require(
        bernoulli_predictive([(half, 1)]) == bernoulli_predictive([(0, half), (1, half)]) == half,
        "Distinct priors can share a predictive probability",
    )
    return {
        "display_equation": 5,
        "section": "7.2",
        "binary_state_order": [list(s) for s in states],
        "marginal_distribution_for_each_variable_and_model": [0.5, 0.5],
        "equal_outcome_probability_correlated_then_anticorrelated": [int(x) for x in agree],
        "same_law_bayes_factors_null_denotes_zero_over_zero": [int(x) if x is not None else None for x in equal_law_factors],
        "distinct_bernoulli_priors_same_joint_predictive_example": {
            "point_mass_at_half": 0.5,
            "equal_mass_at_zero_and_one": 0.5,
        },
    }


def check_joint_constraints():
    def overlap(intervals):
        lower = max(pair[0] for pair in intervals)
        upper = min(pair[1] for pair in intervals)
        return (lower, upper) if lower <= upper else None

    zero, two_fifths, three_fifths, one = map(Fraction, ("0", "0.4", "0.6", "1"))
    structure = (zero, two_fifths)
    expansion = (three_fifths, one)
    early = (zero, one)
    empty_case = overlap((structure, expansion, early))
    require(all(lo <= hi for lo, hi in (structure, expansion, early)), "Nonempty separate intervals")
    require(empty_case is None, "Disjoint channels have no joint parameters")
    touching_case = overlap((structure, (two_fifths, one), early))
    require(touching_case == (two_fifths, two_fifths), "Closed intervals include shared endpoint")
    return {
        "display_equation": 6,
        "section": "7.3",
        "inequalities_treated_as_closed": True,
        "disjoint_case": {"structure": [0, 0.4], "expansion": [0.6, 1], "early": [0, 1], "joint": empty_case},
        "touching_case_joint": [float(value) for value in touching_case],
        "comparison_note": "The third channel uses the whole reference interval in these constructed examples.",
    }


def main():
    results = {
        "article_id": "L2-RUH-ZAMAN-01",
        "scientific_version": "v06-r02",
        "scope": "Analytic examples and synthetic exercises. No new data fit, observation, or measurement.",
        "display_equations_checked": 6,
        "dust_flrw": dust_flrw(),
        "dark_sector_background": check_dark_sector(),
        "relative_progression": check_relative_progression(),
        "quantum_clock": check_quantum_clock(),
        "joint_predictive_laws": check_joint_laws(),
        "joint_parameter_constraints": check_joint_constraints(),
        "archived_scalar_companion": {
            "doi": "10.5281/zenodo.25178829",
            "scope": "Previously published conditional scalar constraints and numerical checks, §5.3; not rerun here.",
        },
    }
    print(json.dumps(results, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
