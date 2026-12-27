#!/usr/bin/env python3
"""Reproduce the declared finite models in ZAMAN-01 v20-r01.

Pure Python standard library; no data downloads, randomness or fitted inputs.
The general propositions are proved in the article. These computations check
finite examples and countermodels; they do not observe ruh or divine judgment.
Run: python check_models.py [--output PATH]
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


def graph_criterion(adj: list[set[int]], start: int, goal: int) -> bool:
    """No reachable pre-goal deadlock or directed cycle, using closure."""
    reachable: set[int] = set()
    pending = [start]
    while pending:
        u = pending.pop()
        if u == goal or u in reachable:
            continue
        reachable.add(u)
        pending.extend(adj[u])
    if any(not adj[u] for u in reachable):
        return False
    reach = {(u, v) for u in reachable for v in adj[u] if v in reachable}
    for k in sorted(reachable):
        reach |= {(i, j) for i in reachable for j in reachable
                  if (i, k) in reach and (k, j) in reach}
    return not any((u, u) in reach for u in reachable)


def all_maximal_paths_reach_goal(adj: list[set[int]], start: int, goal: int) -> bool:
    """Independent least-fixed-point semantics of universal eventual arrival.

    A non-goal enters the guaranteed set only if it has a successor and all
    successors are already guaranteed. A deadlock and a goal-avoiding cycle
    never enter. Goal is absorbing for the first-arrival question.
    """
    guaranteed = {goal}
    while True:
        added = {u for u in range(len(adj)) if adj[u] and adj[u] <= guaranteed}
        nxt = guaranteed | added
        if nxt == guaranteed:
            return start in guaranteed
        guaranteed = nxt


def run() -> dict:
    hierarchy = [(a, b) for a in range(1, 7) for b in range(a + 1, 7)]
    assert len(hierarchy) == 15
    base_clock = [0, 1, 2]
    doubled_clock = [0, 2, 4]
    assert all((base_clock[i] < base_clock[j]) ==
               (doubled_clock[i] < doubled_clock[j])
               for i in range(3) for j in range(3))
    assert base_clock[2] - base_clock[0] != doubled_clock[2] - doubled_clock[0]

    # All maps U,A,Z -> two-point sets; a,b must agree in the base X4.
    maps = list(itertools.product(range(2), repeat=2))
    compatible = 0
    no_common_realization = 0
    for phi in maps:
        for psi in maps:
            pullback = [(u, a) for u in range(2) for a in range(2)
                        if phi[u] == psi[a]]
            if not pullback:
                no_common_realization += 1
            for a_map in maps:
                for b_map in maps:
                    if all(phi[a_map[z]] == psi[b_map[z]] for z in range(2)):
                        compatible += 1
                        h = tuple((a_map[z], b_map[z]) for z in range(2))
                        candidates = [cand for cand in itertools.product(pullback, repeat=2)
                                      if tuple(pair[0] for pair in cand) == a_map
                                      and tuple(pair[1] for pair in cand) == b_map]
                        assert candidates == [h]

    # Equal elapsed time does not settle attribution; closed record != service.
    repairs = {
        "A": {"diagnosis_days": 1, "repair_days": 1, "target_days": 2},
        "B": {"avoidable_detour_days": 3, "work_days": 2, "target_days": 5},
        "C": {"external_delay_days": 3, "work_days": 2, "target_days": 5},
        "D": {"record_closed_days": 1, "target_days": None},
    }
    assert repairs["A"]["diagnosis_days"] + repairs["A"]["repair_days"] == 2
    assert repairs["B"]["avoidable_detour_days"] + repairs["B"]["work_days"] == 5
    assert repairs["C"]["external_delay_days"] + repairs["C"]["work_days"] == 5
    assert repairs["D"]["target_days"] is None

    # Signed cumulative loss examples use exact rational arithmetic.
    constant_margin_initial, epsilon = Fraction(3), Fraction(1, 2)
    bound = constant_margin_initial / epsilon
    assert bound == 6
    asymptotic_samples = []
    for t in [0, 1, 2, 10, 100, 1000]:
        residual = Fraction(1, 1 + t)
        cumulative = Fraction(t, 1 + t)
        assert residual > 0 and cumulative + residual == 1
        asymptotic_samples.append({"t": t, "R": str(residual), "N": str(cumulative)})

    graph_count = passing = 0
    by_size = []
    for n in range(1, 5):
        count_n = pass_n = 0
        for mask in range(1 << (n * n)):
            adj = [{v for v in range(n) if mask & (1 << (u * n + v))}
                   for u in range(n)]
            criterion = graph_criterion(adj, 0, n - 1)
            semantics = all_maximal_paths_reach_goal(adj, 0, n - 1)
            assert criterion == semantics, (n, mask, criterion, semantics)
            count_n += 1
            pass_n += int(criterion)
        graph_count += count_n
        passing += pass_n
        by_size.append({"states": n, "directed_graphs": count_n, "arrival_guaranteed": pass_n})
    examples = {
        "arrival": [{1}, {2}, set()],
        "deadlock_before_goal": [{1}, set(), set()],
        "self_loop_before_goal": [{0, 1}, {2}, set()],
    }
    example_results = {key: graph_criterion(adj, 0, 2) for key, adj in examples.items()}
    assert example_results == {"arrival": True, "deadlock_before_goal": False,
                               "self_loop_before_goal": False}
    partial_zeno = sum(Fraction(1, 2 ** (n + 1)) for n in range(32))
    assert partial_zeno == 1 - Fraction(1, 2 ** 32)

    # Finite representation with unchanged subject and fixed-past content.
    invariant = ("same-subject", "same-ruh", ("past-natural-content",),
                 ("past-voluntary-content",))
    states = [{"phase": phase, "invariant": invariant}
              for phase in ["W", "B", "R", "J", "E1", "E2"]]
    assert all(s["invariant"] == states[0]["invariant"] for s in states)
    assert states[-2]["phase"] != states[-1]["phase"]
    return {
        "schema": "zanistarast.zaman01.finite-model-checks.v1",
        "article": "ZAMAN-01", "version": "v20-r01", "status": "PASS",
        "inputs": "Declared finite mathematical objects; no empirical data",
        "randomness": False,
        "hierarchy": {"ontological_scopes": 6, "transitive_pairs": len(hierarchy),
                      "universal_times": 3, "individual_time": "Yek, not a fourth universal"},
        "clock_countermodel": {"base": base_clock, "other": doubled_clock,
                               "same_order": True, "different_span": True},
        "pullback": {"base_map_pairs": 16, "tested_a_b_map_combinations": 256,
                     "compatible_pairs_with_unique_factorization": compatible,
                     "empty_pullbacks": no_common_realization},
        "constructed_repair_histories": repairs,
        "margin_examples": {"constant_loss_bound": str(bound),
                            "asymptotic_exact_rational_samples": asymptotic_samples,
                            "analytic_result": "R(t)=1/(1+t)>0 for every finite t>=0; proved algebraically in manuscript"},
        "finite_graph_iff": {"graphs": graph_count, "arrival_guaranteed": passing,
                             "by_size": by_size, "mismatches": 0,
                             "scope": "All directed relations on labeled sets with1–4 states, start0 and goal n-1; loops allowed, first-arrival semantics"},
        "explicit_countermodels": example_results,
        "zeno": {"checked_partial_steps": 32, "partial_sum": str(partial_zeno),
                 "limit_sum": "1", "arrival_not_implied": True},
        "preservation": {"states_checked": len(states), "fixed_subject_and_past": True,
                         "eternal_phase_examples_distinct": True},
        "interpretation_limit": "Finite consistency checks are neither new observations nor proofs of spirit persistence or final divine judgment.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=str(Path(__file__).with_name("MODEL-RESULTS.json")))
    args = parser.parse_args()
    results = run()
    Path(args.output).write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": results["status"], "graphs": results["finite_graph_iff"]["graphs"],
                      "compatible_pullback_cases": results["pullback"]["compatible_pairs_with_unique_factorization"],
                      "result": args.output}, ensure_ascii=False))
