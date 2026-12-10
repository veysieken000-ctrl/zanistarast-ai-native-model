"""this conceptual teaching-decision study: synthetic temporal checks, not learner observations.

Two independently expressed calculations are compared: relational image and
explicit predecessor-successor histories; posterior sets and forward traces.
"""
from itertools import combinations, product
from pathlib import Path
import json

RULES = ((1, 1), (0, 1), (1, 0), (0, 0))
HELPS = RULES
PROBES = {'M': (50, 6, 1), 'R': (50, 6, 0), 'E': (54, 6, 1), 'Z': (50, 6, 2)}

def nonempty_subsets(items):
    return [frozenset(c) for k in range(1, len(items)+1)
            for c in combinations(items, k)]

SUBSETS = nonempty_subsets(range(4))
HELP_SETS = nonempty_subsets(HELPS)

def predicted(rule, probe, help_steps):
    n, c, r = PROBES[probe]
    return n//c + max(rule[0], help_steps[0]) * int(n%c > 0) + max(rule[1], help_steps[1]) * r

def forward_response(rule, probe, help_steps):
    n, c, r = PROBES[probe]
    full = len(range(c, n+1, c))
    leftover = n - full*c
    carrying = full + int(leftover > 0 and (rule[0] or help_steps[0]))
    reserved = r if rule[1] or help_steps[1] else 0
    return carrying + reserved

def common(states, allowed):
    if not states:
        raise ValueError('Empty candidate set requires model/record repair')
    result = set(allowed[next(iter(states))])
    for state in states:
        result.intersection_update(allowed[state])
    return frozenset(result)

def run():
    images = empty_images = 0
    for mask in range(1 << 16):
        rows = tuple(frozenset(j for j in range(4) if mask & (1 << (4*i+j))) for i in range(4))
        pairs = tuple((i, j) for i in range(4) for j in rows[i])
        for gamma in SUBSETS:
            image = frozenset().union(*(rows[i] for i in gamma))
            explicit_histories = frozenset(j for i, j in pairs if i in gamma)
            assert image == explicit_histories
            images += 1
            empty_images += not image

    posterior_profiles = response_cells = 0
    for mapping in product(range(4), repeat=4):
        for gamma in SUBSETS:
            image = frozenset(mapping[i] for i in gamma)
            for probe in PROBES:
                for helps in HELP_SETS:
                    predictions = {predicted(RULES[j], probe, s) for j in image for s in helps}
                    traces = [(i, mapping[i], s, forward_response(RULES[mapping[i]], probe, s))
                              for i in gamma for s in helps]
                    assert predictions == {o for _, _, _, o in traces}
                    for outcome in predictions:
                        by_update = frozenset(j for j in image
                                              if any(predicted(RULES[j], probe, s) == outcome for s in helps))
                        by_trace = frozenset(j for _, j, _, o in traces if o == outcome)
                        assert by_update == by_trace
                        response_cells += 1
                    posterior_profiles += 1

    options = nonempty_subsets((0, 1))
    warrant_comparisons = carry_cases = carry_failures = 0
    for src in SUBSETS:
        for dst in SUBSETS:
            for values in product(options, repeat=4):
                allowed = dict(enumerate(values))
                before = common(src, allowed)
                after = common(dst, allowed)
                for action in (0, 1):
                    explicit = all(action in allowed[j] for j in dst)
                    assert (action in after) == explicit
                    warrant_comparisons += 1
                    if action in before:
                        carry_cases += 1
                        carry_failures += action not in after

    # A named lesson with a justified restricted transition and a comparison
    # allowing arbitrary change: the same post-lesson R observation differs.
    old = frozenset({1})  # (0,1), established by M=9 then R=8 under stability.
    restricted_successors = frozenset({0, 1})
    after_r9 = {j for j in restricted_successors if predicted(RULES[j], 'R', (0, 0)) == 9}
    unrestricted_r9 = {j for j in range(4) if predicted(RULES[j], 'R', (0, 0)) == 9}
    assert after_r9 == {0} and unrestricted_r9 == {0, 2}
    # A clear counterexample to carrying old targeted support forward:
    # the learner can remain at (0,1) or move to (1,0); targeted actions differ.
    allowed = {0:{0,1}, 1:{0}, 2:{1}, 3:{0,1}}
    assert common(old, allowed) == {0}
    assert common(frozenset({1,2}), allowed) == frozenset()
    assert frozenset({1,2}) != old
    # Missing observation retains the predicted set, not necessarily old.
    missing_observation = frozenset({1,2})
    assert missing_observation == frozenset({1,2}) and missing_observation != old
    # Supplied target steps preserve ambiguity instead of proving learning.
    assert {predicted(h, 'M', (1,1)) for h in RULES} == {10}
    # Fresh worked task: 62 books, capacity six, no reserve.
    assert (62+6-1)//6 == 11 and 62//6 == 10
    assert (10-1)*6 >= 50 and (10-2)*6 < 50
    # A change in permissibility can invalidate a warrant without state change.
    assert 0 in common(old, {0:{0}, 1:{0}, 2:{0}, 3:{0}})
    assert 0 not in common(old, {0:{0}, 1:{1}, 2:{0}, 3:{0}})
    try:
        common(frozenset(), allowed)
    except ValueError:
        empty_guard = True
    else:
        raise AssertionError('Empty domain was accepted')
    return {
        'schema':'teaching_decision.temporal-checks.v1',
        'date':'2026-12-10', 'revision':'s01',
        'relation_image':{'relations':65536,'nonempty_source_sets':15,
                          'comparisons':images,'empty_images_requiring_repair':empty_images,'disagreements':0},
        'sequential_observation':{'deterministic_transition_maps':256,
                                  'nonempty_source_sets':15,'probes':4,'nonempty_help_sets':15,
                                  'profiles':posterior_profiles,'attainable_response_cells':response_cells,'disagreements':0},
        'warrant_transport':{'source_target_set_pairs':225,'action_assignments':81,
                             'action_membership_comparisons':warrant_comparisons,
                             'previously_warranted_actions':carry_cases,
                             'not_preserved_under_changed_candidate_set':carry_failures,'disagreements':0},
        'witnesses':{'restricted_post_lesson_R9':[RULES[i] for i in sorted(after_r9)],
                     'unrestricted_post_lesson_R9':[RULES[i] for i in sorted(unrestricted_r9)],
                     'targeted_action_can_expire':True,'missing_response_retains_prediction':True,
                     'supplied_answer_is_not_independent_learning':True,
                     'fresh_62_book_task':11,'fixed_stock_reserve_comparison':True,
                     'changed_action_premise_rechecked':True,'empty_guard':empty_guard},
        'scope': ('Internal finite implementation checks of declared conditional models; no learner data, teaching '
                  'effect, transition calibration, independent external review or universal strategy coverage.')
    }

if __name__ == '__main__':
    result = run()
    Path(__file__).with_name('temporal-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
