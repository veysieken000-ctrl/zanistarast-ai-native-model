"""Finite, stipulated two-operation schedules. No observed people or legal verdicts."""
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

def direct(a, b, x, y, deadline, capacity):
    """Independent finite enumeration of integer starts, half-open work intervals."""
    out = []
    for s in range(a, deadline + 1):
        for t in range(b, deadline + 1):
            if s + x > deadline or t + y > deadline:
                continue
            overlap = s < t + y and t < s + x
            if capacity == 2 or not overlap:
                out.append((s, t))
    return out

def earliest_finish(a, b, x, y, capacity):
    if capacity == 2:
        return max(a + x, b + y)
    return min(max(a + x, b) + y, max(b + y, a) + x)

def classification(values):
    if not values:
        return "CONFLICT_OR_EMPTY_RECORD"
    if all(values):
        return "ESTABLISHED"
    if not any(values):
        return "BLOCKED"
    return "OPEN"

def duty_holder(ack_time, version):
    return "S" if ack_time <= 3 and version == "d1" else "T"

def run():
    checked = 0
    marginal_without_joint = 0
    capacity_gain = 0
    for a, b, x, y, d in product(range(8), range(8), range(1, 4), range(1, 4), range(10)):
        results = []
        for cap in (1, 2):
            schedules = direct(a, b, x, y, d, cap)
            actual = bool(schedules)
            expected = earliest_finish(a, b, x, y, cap) <= d
            assert actual == expected, (a, b, x, y, d, cap)
            individual = a + x <= d and b + y <= d
            assert not actual or individual
            if individual and not actual:
                marginal_without_joint += 1
            checked += 1
            results.append(actual)
        assert not results[0] or results[1]
        capacity_gain += int(not results[0] and results[1])
    histories = {
        "J1": (4, 4, 2, 2, 7, 1),
        "J2": (3, 3, 2, 2, 7, 1),
        "J3": (4, 4, 2, 2, 7, 2),
        "J4": (4, 6, 2, 2, 7, 2),
    }
    cases = {key: {"parameters": params, "individual": params[0]+params[2] <= params[4] and params[1]+params[3] <= params[4],
                   "joint": bool(direct(*params)), "witness": direct(*params)[:1]}
             for key, params in histories.items()}
    assert [cases[k]["joint"] for k in ("J1", "J2", "J3", "J4")] == [False, True, True, False]
    assert classification([cases["J1"]["joint"], cases["J3"]["joint"]]) == "OPEN"
    assert classification([]) == "CONFLICT_OR_EMPTY_RECORD"
    # Knowledge and assignment are inputs to attribution; they do not alter these physical schedules.
    uncertain = []
    for ack in (3, 4):
        for cap in (1, 2):
            uncertain.append({"ack": ack, "capacity": cap, "holder": duty_holder(ack, "d1"),
                              "joint": bool(direct(4, 4, 2, 2, 7, cap))})
    assert {x["holder"] for x in uncertain} == {"T", "S"}
    assert duty_holder(3, "d2") == "T"
    # Route: report transmission, review, implementation each take one time unit.
    # The second resource becomes available at t+3; P can use resource1 from 4.
    routes=[]
    for report_at in range(8):
        ready = report_at + 3
        witness = direct(4, max(4, ready), 2, 2, 7, 2)
        assert bool(witness) == (max(4, report_at + 3) + 2 <= 7)
        routes.append({"report_at": report_at, "new_resource_ready": ready,
                       "joint": bool(witness), "witness": witness[:1]})
    assert routes[2]["joint"] and not routes[3]["joint"]
    result = {"schema": "zanistarast.a22.finite-schedule-results.v1", "date": "2026-11-17",
              "scope": "Synthetic finite integer model; two non-preemptive tasks, common deadline, one or two identical resource units, all normative/authority premises separately stipulated.",
              "schedule_configurations": checked, "schedule_disagreements": 0,
              "individually_feasible_but_jointly_blocked": marginal_without_joint,
              "capacity_monotonicity_comparisons": checked//2,
              "additional_resource_changes_blocked_to_feasible": capacity_gain,
              "cases": cases, "J5_capacity_uncertainty": "OPEN", "J6_assignment_capacity_completions": uncertain,
              "review_route_probes": routes, "empty_evidence_is_not_universal_success": True,
              "no_culpability_or_sanction_computed": True,
              "new_empirical_observations": 0, "old_models_reexecuted": False}
    return result

if __name__ == "__main__":
    result = run()
    (ROOT / "MODEL-SONUCLARI.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({k:result[k] for k in ["schedule_configurations","schedule_disagreements","individually_feasible_but_jointly_blocked","capacity_monotonicity_comparisons"]}))
