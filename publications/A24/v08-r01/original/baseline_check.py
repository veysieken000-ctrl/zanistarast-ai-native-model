"""Finite checks for this study. Constructed histories only; no learner data or probabilities."""
from itertools import product, combinations
from pathlib import Path
import json

RULES = ((1, 1), (0, 1), (1, 0), (0, 0))
PROBES = {'M': (50, 6, 1), 'R': (50, 6, 0), 'E': (54, 6, 1), 'Z': (50, 6, 2)}
HELPS = ((0, 0), (0, 1), (1, 0), (1, 1))
ACTIONS = (0, 1)


def subsets(items):
    items = tuple(items)
    return [frozenset(c) for k in range(1, len(items) + 1) for c in combinations(items, k)]


def prediction(rule, probe, help_steps=(0, 0)):
    n, c, r = PROBES[probe]
    x, y = rule
    a, b = help_steps
    return n // c + max(x, a) * int(n % c > 0) + max(y, b) * r


def direct_supported_response(rule, probe, help_steps):
    """Forward process independent of the inverse-set and max formula."""
    books, capacity, reserves = PROBES[probe]
    remaining, boxes = books, 0
    while remaining >= capacity:
        boxes += 1
        remaining -= capacity
    if remaining and (rule[0] == 1 or help_steps[0] == 1):
        boxes += 1
    if rule[1] == 1 or help_steps[1] == 1:
        boxes += reserves
    return boxes


def compatible(gamma, probe, observed, helps=((0, 0),)):
    if not gamma:
        return {'state': 'INCONSISTENT_INITIAL_RECORD', 'rules': frozenset()}
    if observed is None:
        return {'state': 'NO_OBSERVATION', 'rules': frozenset(gamma)}
    kept = frozenset(h for h in gamma if any(prediction(h, probe, a) == observed for a in helps))
    return {'state': 'COMPATIBLE' if kept else 'MODEL_OR_RECORD_REPAIR_REQUIRED', 'rules': kept}


def common_actions(gamma, allowed):
    if not gamma:
        raise ValueError('An empty history set authorises no universal-action conclusion')
    return frozenset.intersection(*(allowed[h] for h in gamma))


def direct_policy_exists(gamma, probe, allowed):
    outcomes = sorted({prediction(h, probe) for h in gamma})
    for chosen in product(ACTIONS, repeat=len(outcomes)):
        policy = dict(zip(outcomes, chosen))
        if all(policy[prediction(h, probe)] in allowed[h] for h in gamma):
            return True, policy
    return False, None


def intersection_condition(gamma, probe, allowed):
    if not gamma:
        raise ValueError('Empty initial record')
    outcomes = {prediction(h, probe) for h in gamma}
    cells = [frozenset(h for h in gamma if prediction(h, probe) == o) for o in outcomes]
    return all(bool(common_actions(cell, allowed)) for cell in cells)


def run():
    gammas = subsets(RULES)
    action_sets = subsets(ACTIONS)
    policy_configurations, policy_yes, policy_no = 0, 0, 0
    refinement_pairs, refinement_comparisons = 0, 0
    for gamma in gammas:
        refinements = [small for small in gammas if small <= gamma]
        refinement_pairs += len(refinements)
        for assignment in product(action_sets, repeat=4):
            allowed = dict(zip(RULES, assignment))
            for probe in PROBES:
                direct, witness = direct_policy_exists(gamma, probe, allowed)
                formula = intersection_condition(gamma, probe, allowed)
                assert direct == formula, (gamma, probe, allowed, witness)
                policy_configurations += 1
                policy_yes += int(direct)
                policy_no += int(not direct)
            for smaller in refinements:
                assert common_actions(gamma, allowed) <= common_actions(smaller, allowed)
                refinement_comparisons += 1

    help_profiles, response_cells = 0, 0
    for gamma in gammas:
        for probe in PROBES:
            for help_steps in HELPS:
                forward = {h: direct_supported_response(h, probe, help_steps) for h in gamma}
                assert all(forward[h] == prediction(h, probe, help_steps) for h in gamma)
                for outcome in set(forward.values()):
                    inverse = compatible(gamma, probe, outcome, (help_steps,))
                    assert inverse['rules'] == frozenset(h for h in gamma if forward[h] == outcome)
                    response_cells += 1
                help_profiles += 1

    all_rules = frozenset(RULES)
    correct_total_help_rows = []
    expected = ({(1, 1)}, {(1, 1), (1, 0)}, {(1, 1), (0, 1)}, set(RULES))
    for help_steps, expected_rules in zip(HELPS, expected):
        actual = compatible(all_rules, 'M', 10, (help_steps,))['rules']
        assert actual == frozenset(expected_rules)
        correct_total_help_rows.append({'help': list(help_steps), 'compatible_rules': sorted(actual)})

    naive = compatible(all_rules, 'M', 10, ((0, 0),))['rules']
    fully_supplied = compatible(all_rules, 'M', 10, ((1, 1),))['rules']
    assert naive == frozenset({(1, 1)}) and fully_supplied == all_rules
    unknown = compatible(all_rules, 'M', 10, HELPS)['rules']
    assert unknown == frozenset().union(*(compatible(all_rules, 'M', 10, (a,))['rules'] for a in HELPS))
    partial_unknown = compatible(all_rules, 'M', 10, ((0, 0), (0, 1)))['rules']
    assert partial_unknown == frozenset({(1, 1), (1, 0)})
    assert compatible(all_rules, 'M', None)['rules'] == all_rules
    assert compatible(all_rules, 'M', 999)['state'] == 'MODEL_OR_RECORD_REPAIR_REQUIRED'
    assert compatible(frozenset(), 'M', 10)['state'] == 'INCONSISTENT_INITIAL_RECORD'
    try:
        common_actions(frozenset(), {h: frozenset(ACTIONS) for h in RULES})
    except ValueError:
        empty_guard = True
    else:
        raise AssertionError('Empty set produced a success')

    stable = [h for h in RULES if prediction(h, 'R') == 9 and prediction(h, 'E') == 10]
    transitions = [(h0, h1) for h0, h1 in product(RULES, repeat=2)
                   if prediction(h0, 'R') == 9 and prediction(h1, 'E') == 10]
    assert stable == [(1, 1)] and ((1, 0), (0, 1)) in transitions and len(transitions) == 4

    joint = (((0, 1), (1, 0)), ((1, 0), (0, 1)))
    assert all(prediction(h, 'M') == 9 for row in joint for h in row)
    marginal_product = list(product({row[0] for row in joint}, {row[1] for row in joint}))
    assert len(joint) == 2 and len(marginal_product) == 4
    joint_cells = {str(o): [row for row in joint if prediction(row[0], 'R') == o] for o in (8, 9)}
    assert all(len(cell) == 1 for cell in joint_cells.values())

    # Nonidentification can still suffice for a decision under explicit action premises.
    common_allowed = {h: frozenset({0}) for h in RULES}
    direct, _ = direct_policy_exists(all_rules, 'R', common_allowed)
    assert direct and len({prediction(h, 'R') for h in RULES}) < len(RULES)
    collision = compatible(all_rules, 'M', 9)['rules']
    targeted = {(0, 1): frozenset({0}), (1, 0): frozenset({1})}
    assert not common_actions(collision, targeted)
    assert direct_policy_exists(collision, 'R', targeted)[0]
    assert not direct_policy_exists(collision, 'M', targeted)[0]

    return {
        'schema': 'teaching_decision.finite-decision-checks.v1',
        'date': '2026-11-18',
        'rules': RULES, 'probes': PROBES,
        'policy_comparison': {'nonempty_history_sets': len(gammas), 'action_assignments': 81,
                              'probes': 4, 'configurations': policy_configurations,
                              'policy_exists': policy_yes, 'policy_absent': policy_no, 'disagreements': 0},
        'help_inverse_comparison': {'profiles': help_profiles, 'attainable_response_cells': response_cells,
                                   'disagreements': 0},
        'refinement': {'nonempty_subset_pairs': refinement_pairs, 'action_comparisons': refinement_comparisons,
                       'disagreements': 0},
        'correct_total_on_M': correct_total_help_rows,
        'witnesses': {'supplied_answer_false_diagnosis_detected': True,
                      'unknown_help_is_union_not_product_or_guess': True,
                      'partly_unknown_help_preserves_remainder_feature': True,
                      'unobserved_response_preserves_candidates': True,
                      'out_of_model_response_flags_repair': True, 'empty_history_guard': empty_guard,
                      'stable_R9_E10_rules': stable, 'compatible_rule_transitions': transitions,
                      'joint_histories': joint, 'false_independent_product_size': len(marginal_product),
                      'joint_cells_after_R_first_pupil': joint_cells,
                      'action_sufficiency_without_full_rule_identification': True,
                      'repeated_M_does_not_resolve_targeted_action': True},
        'inherited_packing_and_old_probe_checks_reexecuted_as_new': False,
        'new_learner_data': False, 'empirical_prevalence': False,
        'independent_external_peer_review': False,
        'scope': 'Finite implementation checks and conditional witnesses;proof and substantive premises are in the manuscripts.'
    }


if __name__ == '__main__':
    result = run()
    path = Path(__file__).with_name('baseline-results.json')
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ('policy_comparison', 'help_inverse_comparison', 'refinement')}, ensure_ascii=False))
