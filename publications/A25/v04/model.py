"""A25 v04: deterministic, partial-equilibrium service allocation experiments.

Run with Python and SciPy: python model.py
Inputs are synthetic constant-purchasing-power accounting units.
No people, observed institutions, calibrated returns, or market equilibrium.
"""
from __future__ import annotations

import csv
import itertools
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
NAMES = ("education", "health", "planning", "food")
BASE_D = np.array([120.0, 90.0, 70.0, 110.0])
FIXED = np.array([60.0, 45.0, 35.0, 50.0])
NEEDS = np.full(4, 20.0)
SHARE = np.full(4, 0.1)
EPS = 2e-7


def ownership_authorized(sector, operator, morality=True, judgment=True):
    """Founder-supplied design rules, not a classifier of real legal rights.

    operator describes ultimate ownership/control, not the source of a grant.
    Moral and legal assessments are external records, not inferred by code.
    Unknown sectors require an explicit determination rather than permission.
    """
    strategic = {'energy', 'agriculture', 'space', 'industry', 'arms'}
    creative = {'art', 'music', 'craft'}
    if sector in strategic:
        ownership_ok = operator == 'social_purpose_institution'
    elif sector in creative:
        ownership_ok = operator in {'individual_creator', 'creative_partnership'}
    else:
        raise ValueError('Sector boundary needs a reasoned determination')
    return bool(ownership_ok and morality and judgment)


def spacetime_case(case):
    """A finite location-and-date assignment case with nonbinding budgets.

    One source unit at A in each of dates 1 and 2, and one need unit at B
    in each date. Arrival must equal the due date. Resource units cannot
    be reused. All unit costs are identical and grants are zero, so stages
    three and four of the general objective are constant after stage two.
    """
    supplies = [('A', 1, 1.0), ('A', 2, 1.0)]
    if case.get('local_bridge'):
        supplies.append(('B', 1, 1.0))
    demands = [('B', 1, 1.0), ('B', 2, 1.0)]
    allowed = ownership_authorized(case.get('sector', 'agriculture'),
                                   case.get('operator', 'social_purpose_institution'),
                                   case.get('morality', True),
                                   case.get('judgment', True))
    edges, upper = [], []
    for s, (origin, ready, quantity) in enumerate(supplies):
        for i, (destination, due, need) in enumerate(demands):
            lead = 0 if origin == destination else case.get('lead')
            eligible = allowed and lead is not None and ready+lead == due
            edges.append((s, i))
            upper.append(min(quantity, need) if eligible else 0.0)
    nv = len(edges)+1
    rows, rhs = [], []
    for s, (_, _, quantity) in enumerate(supplies):
        row = np.zeros(nv)
        for k, (ss, _) in enumerate(edges):
            row[k] = float(s == ss)
        rows.append(row)
        rhs.append(quantity)
    for i, (_, _, need) in enumerate(demands):
        row = np.zeros(nv)
        for k, (_, ii) in enumerate(edges):
            row[k] = float(i == ii)
        rows.append(row.copy())
        rhs.append(need)
        row *= -1
        row[-1] = need
        rows.append(row)
        rhs.append(0.0)
    objective = np.zeros(nv)
    objective[-1] = -1
    first = linprog(objective, A_ub=np.asarray(rows), b_ub=np.asarray(rhs),
                    bounds=[(0,u) for u in upper]+[(0,1)], method='highs')
    if not first.success:
        raise RuntimeError(first.message)
    second_objective = np.full(nv, -1.0)
    second_objective[-1] = 0.0
    second = linprog(second_objective, A_ub=np.asarray(rows), b_ub=np.asarray(rhs),
                     A_eq=objective.reshape(1,-1), b_eq=[first.fun],
                     bounds=[(0,u) for u in upper]+[(0,1)], method='highs')
    if not second.success:
        raise RuntimeError(second.message)
    delivered = [sum(second.x[k] for k,(_,ii) in enumerate(edges) if ii==i)
                 for i in range(2)]
    # Independent enumeration of all integer matchings verifies the LP's
    # maximum timely total for this unit-capacity bipartite instance.
    enumerated_best = 0
    for choice in itertools.product((0,1), repeat=len(edges)):
        if any(choice[k] > upper[k] for k in range(len(edges))):
            continue
        if any(sum(choice[k] for k,(ss,_) in enumerate(edges) if ss==s) > cap
               for s,(_,_,cap) in enumerate(supplies)):
            continue
        if any(sum(choice[k] for k,(_,ii) in enumerate(edges) if ii==i) > cap
               for i,(_,_,cap) in enumerate(demands)):
            continue
        enumerated_best = max(enumerated_best, sum(choice))
    assert abs(sum(delivered)-enumerated_best) < EPS
    return dict(**case, authorization=allowed, supplies=supplies,
                demand_records=demands, eligible_edges=upper,
                delivered_by_due_date=delivered,
                timely_total=float(sum(delivered)), total_need=2.0,
                min_coverage=float(second.x[-1]),
                independent_enumeration_total=enumerated_best)


def spacetime_checks():
    cases = [
        dict(id='same_period', lead=0, tr='Aynı dönemde ulaşım', en='Same-period route'),
        dict(id='one_period', lead=1, tr='Bir dönem süren ulaşım', en='One-period route'),
        dict(id='no_route', lead=None, tr='Yerler arasında rota yok', en='No connecting route'),
        dict(id='local_bridge', lead=1, local_bridge=True,
             tr='İlk tarihte bir yerel destek birimi', en='One local unit at the first date'),
        dict(id='private_strategic', lead=0, operator='individual_creator'),
        dict(id='private_art', lead=0, sector='art', operator='individual_creator'),
        dict(id='endowment_art', lead=0, sector='art'),
        dict(id='no_morality', lead=0, morality=False),
        dict(id='no_judgment', lead=0, judgment=False),
    ]
    results = [spacetime_case(c) for c in cases]
    totals = {r['id']:r['timely_total'] for r in results}
    assert totals == dict(same_period=2, one_period=1, no_route=0, local_bridge=2,
                          private_strategic=0, private_art=2, endowment_art=0,
                          no_morality=0, no_judgment=0)
    (HERE/'space-time-results.json').write_text(json.dumps(
        dict(data_kind='SYNTHETIC_NOT_CALIBRATED',
             founder_design_not_existing_law=True,
             normative_rules='Supplied design inputs; no empirical moral or legal validation.',
             allocation_cases_independently_enumerated=len(results), results=results),
        ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    for lang in ('TR','EN'):
        lines = [('**Tablo 5. Aynı toplamın farklı zaman ve yerde kullanılabilirliği**' if lang=='TR'
                  else '**Table 5. Availability across places and dates**'), '',
                 ('| Durum | Zamanında sunulan / ihtiyaç | En düşük kapsama |' if lang=='TR'
                  else '| Case | Timely provision / need | Lowest coverage |'),
                 '|---|---:|---:|']
        for r in results[:4]:
            lines.append(f"| {r[lang.lower()]} | {r['timely_total']:.0f} / 2 | {r['min_coverage']*100:.0f}% |")
        lines += ['', ('İlk üç durumda iki kaynak ve iki ihtiyaç birimi aynıdır. Son durumda ilk tarihe bir yerel kaynak birimi eklenir. Sonuçlar sentetiktir.' if lang=='TR'
                       else 'The first three cases have the same two resource units and two need units. The last adds one local source unit at the first date. Results are synthetic.'), '']
        (HERE/f'space-time-table-{lang}.md').write_text('\n'.join(lines), encoding='utf-8')
    return dict(independently_enumerated_allocation_cases=len(results),
                normative_rules_empirically_validated=False)


def solve_period(dividends, balances, fund, *, rural=False, adapted=False,
                 staff_available=True, fixed=FIXED, needs=NEEDS):
    """Four lexicographic LPs, with objective values fixed by equalities.

    Variables: package quantities, four nonrepayable fund grants, lambda.
    Salaries in fixed are committed payments, not avoidable by reducing x.
    Ordinary education is unsuitable in the rural scenario. A mobile option
    exists only when adapted=True. Physical capacity is a separate limit.
    """
    dividends, balances = np.asarray(dividends), np.asarray(balances)
    fixed, needs = np.asarray(fixed), np.asarray(needs)
    own = balances + (1.0 - SHARE) * dividends
    fund_available = float(fund + SHARE @ dividends)
    packages = [dict(need=j, council=j, resource=j, cost=c,
                     eligible=(j != 0 or not rural))
                for j, c in enumerate((2.0, 2.0, 1.5, 2.0))]
    if adapted:
        packages.append(dict(need=0, council=0, resource=0,
                             cost=3.0, eligible=True))
    pcount = len(packages)
    vcount = pcount + 4 + 1
    lambda_index = vcount - 1
    capacities = np.full(4, 20.0)
    if not staff_available:
        capacities[0] = 0.0
    rows, rhs = [], []

    def constraint(row, bound):
        rows.append(row)
        rhs.append(float(bound))

    for i in range(4):
        r = np.zeros(vcount)
        for p, package in enumerate(packages):
            if package['need'] == i:
                r[p] = 1.0
        constraint(r.copy(), needs[i])
        r *= -1.0
        r[lambda_index] = needs[i]
        constraint(r, 0.0)
    for resource in range(4):
        r = np.zeros(vcount)
        for p, package in enumerate(packages):
            if package['resource'] == resource:
                r[p] = 1.0
        constraint(r, capacities[resource])
    for j in range(4):
        r = np.zeros(vcount)
        for p, package in enumerate(packages):
            if package['council'] == j:
                r[p] = package['cost']
        r[pcount+j] = -1.0
        constraint(r, own[j] - fixed[j])
    r = np.zeros(vcount)
    r[pcount:pcount+4] = 1.0
    constraint(r, fund_available)
    bounds = [(0.0, float(needs[p['need']]) if p['eligible'] else 0.0)
              for p in packages] + [(0.0, None)] * 4 + [(0.0, 1.0)]
    objectives = []
    objective = np.zeros(vcount)
    objective[lambda_index] = -1.0
    objectives.append(objective)
    objective = np.zeros(vcount)
    for p, package in enumerate(packages):
        objective[p] = -1.0 / needs[package['need']]
    objectives.append(objective)
    objective = np.zeros(vcount)
    for p, package in enumerate(packages):
        objective[p] = package['cost']
    objectives.append(objective)
    objective = np.zeros(vcount)
    objective[pcount:pcount+4] = 1.0
    objectives.append(objective)
    eq_rows, eq_rhs, stages = [], [], []
    for objective in objectives:
        result = linprog(objective, A_ub=np.asarray(rows), b_ub=np.asarray(rhs),
                         A_eq=np.asarray(eq_rows) if eq_rows else None,
                         b_eq=np.asarray(eq_rhs) if eq_rows else None,
                         bounds=bounds, method='highs',
                         options={'primal_feasibility_tolerance': 1e-9,
                                  'dual_feasibility_tolerance': 1e-9})
        if not result.success:
            # x=0 pays the fewest possible costs: fixed-payment feasibility
            # can be checked independently without relying on the LP status.
            fixed_gap = float(np.maximum(0, fixed - own).sum())
            if fixed_gap > fund_available + EPS:
                return dict(status='FIXED_PAYMENTS_INFEASIBLE',
                            fixed_gap=fixed_gap,
                            fund_available=fund_available,
                            remaining_fixed_gap=fixed_gap-fund_available)
            raise RuntimeError(f'Unexpected solver failure: {result.message}')
        stages.append(float(result.fun))
        eq_rows.append(objective.copy())
        eq_rhs.append(float(result.fun))
    z = result.x
    delivered = np.zeros(4)
    variable_cost = np.zeros(4)
    used = np.zeros(4)
    for p, package in enumerate(packages):
        delivered[package['need']] += z[p]
        variable_cost[package['council']] += package['cost'] * z[p]
        used[package['resource']] += z[p]
    grants = z[pcount:pcount+4]
    costs = fixed + variable_cost
    end_balances = own + grants - costs
    end_fund = fund_available - grants.sum()
    assert np.min(end_balances) >= -EPS and end_fund >= -EPS
    assert np.max(delivered-needs) <= EPS and np.min(delivered) >= -EPS
    assert np.max(used-capacities) <= EPS
    assert abs((end_balances.sum()+end_fund)
               - (balances.sum()+fund+dividends.sum()-costs.sum())) < EPS
    assert abs(z[lambda_index] - min(delivered/needs)) < EPS
    return dict(status='FEASIBLE', dividends=dividends.tolist(),
                own_available=own.tolist(), fund_available=fund_available,
                delivered=delivered.tolist(), unmet=(needs-delivered).tolist(),
                coverage=(delivered/needs).tolist(), lambda_value=float(z[-1]),
                fixed_costs=fixed.tolist(), variable_costs=variable_cost.tolist(),
                costs=costs.tolist(), grants=grants.tolist(),
                balances=np.maximum(0, end_balances).tolist(),
                fund=max(0.0, float(end_fund)),
                total_free_reserve=max(0.0, float(end_balances.sum()+end_fund)),
                stage_objectives=stages)


SCENARIOS = [
    dict(id='baseline', tr='Temel gelir ve uygun hizmet', en='Baseline', kind='base'),
    dict(id='isolated', tr='Üçüncü dönemde eğitim gelirinde %80 kayıp',
         en='80% education income loss in period 3', kind='isolated'),
    dict(id='common_half', tr='Bütün gelirlerde sürekli %50 kayıp',
         en='Persistent 50% loss of all income', multiplier=0.5),
    dict(id='common_deep', tr='Bütün gelirlerde sürekli %60 kayıp',
         en='Persistent 60% loss of all income', multiplier=0.4),
    dict(id='uniform', tr='Yerel ihtiyaca uygun olmayan eğitim paketi',
         en='Locally unsuitable education package', rural=True),
    dict(id='adapted', tr='Uygun gezici öğretim; birim maliyet 3',
         en='Suitable mobile teaching; unit cost 3', rural=True, adapted=True),
    dict(id='no_staff', tr='Uygun paket var; öğretim kapasitesi sıfır',
         en='Suitable package; no teaching capacity', rural=True,
         adapted=True, staff_available=False),
]


def run_scenario(spec, periods=6):
    balances, fund = np.full(4, 10.0), 20.0
    ledger = []
    failure_period = None
    for t in range(1, periods+1):
        dividends = BASE_D.copy() * spec.get('multiplier', 1.0)
        if spec.get('kind') == 'isolated' and t == 3:
            dividends[0] *= 0.2
        entry = solve_period(dividends, balances, fund,
                             rural=spec.get('rural', False),
                             adapted=spec.get('adapted', False),
                             staff_available=spec.get('staff_available', True))
        entry['period'] = t
        ledger.append(entry)
        if entry['status'] != 'FEASIBLE':
            failure_period = t
            break
        balances = np.array(entry['balances'])
        fund = entry['fund']
    feasible = [e for e in ledger if e['status'] == 'FEASIBLE']
    return dict(**spec, planned_periods=periods, ledger=ledger,
                feasible_periods=len(feasible), failure_period=failure_period,
                min_coverage=min(e['lambda_value'] for e in feasible) if feasible else None,
                mean_coverage_evaluated=float(np.mean([e['coverage'] for e in feasible])) if feasible else None,
                last_free_reserve=feasible[-1]['total_free_reserve'] if feasible else 60.0,
                later_periods_after_failure='NOT_MODELED')


def independent_checks(results):
    count = 0
    # Exhaustive integer enumeration verifies Proposition 1 independently:
    # all small two-council budgets and every possible nonnegative grant.
    for a1, a2, h1, h2, c in itertools.product(range(4), repeat=5):
        expected = max(0, h1-a1) + max(0, h2-a2) <= c
        found = any(a1+g1 >= h1 and a2+g2 >= h2 and g1+g2 <= c
                    for g1 in range(c+1) for g2 in range(c+1))
        assert expected == found
        count += 1
    by_id = {r['id']: r for r in results}
    assert all(abs(e['lambda_value']-1) < EPS for e in by_id['baseline']['ledger'])
    assert abs(by_id['baseline']['last_free_reserve']-360) < EPS
    assert abs(by_id['isolated']['last_free_reserve']-264) < EPS
    assert abs(by_id['common_half']['mean_coverage_evaluated']-0.1) < EPS
    assert abs(by_id['common_half']['min_coverage']-1/30) < EPS
    assert by_id['common_deep']['failure_period'] == 2
    assert abs(by_id['uniform']['mean_coverage_evaluated']-0.75) < EPS
    assert abs(by_id['adapted']['min_coverage']-1) < EPS
    assert abs(by_id['adapted']['last_free_reserve']-240) < EPS
    assert abs(by_id['no_staff']['min_coverage']) < EPS
    # Symmetric, fully fundable cash allocations admit an independent bound.
    # The first-period 50% shock leaves 255-190=65 for service costing 150.
    assert abs(by_id['common_half']['ledger'][0]['lambda_value']-65/150) < EPS
    # Both identical-rate and zero-rate cases of the constant deficit bound.
    reserve_checks = 0
    for reserve in range(12):
        for deficit in range(1, 6):
            affordable = sum(reserve-k*deficit >= 0 for k in range(1, 13))
            assert affordable == min(12, reserve//deficit)
            reserve_checks += 1
    return dict(two_council_exhaustive_cases=count,
                constant_deficit_cases=reserve_checks,
                scenario_balances_capacities_and_consolidation='PASS',
                independent_synthetic_examples='PASS',
                independent_external_review=False)


def make_tables(results):
    headers = {
        'TR': ['Senaryo', 'Dönem', 'En düşük kapsama', 'Son serbest rezerv', 'Sabit ödeme açığı'],
        'EN': ['Scenario', 'Periods', 'Lowest coverage', 'Last free reserve', 'Fixed-payment failure'],
    }
    for lang in ('TR', 'EN'):
        lines = [('**Tablo 4. Sentetik altı dönemlik karşılaştırma**' if lang == 'TR'
                  else '**Table 4. Synthetic six-period comparison**'), '',
                 '| ' + ' | '.join(headers[lang]) + ' |',
                 '|---|---:|---:|---:|---|']
        for r in results:
            failure = ('Yok' if lang=='TR' else 'None') if r['failure_period'] is None else (
                f"{r['failure_period']}. dönem; sonrası hesaplanmadı" if lang=='TR'
                else f"Period {r['failure_period']}; later periods not modeled")
            lines.append('| ' + ' | '.join([r[lang.lower()], str(r['feasible_periods']),
                          f"{100*r['min_coverage']:.1f}%", f"{r['last_free_reserve']:.1f}", failure]) + ' |')
        lines += ['', ('Kapsama, hesaplanan dönemlerde herhangi bir ihtiyaç kaydının en düşük karşılanma oranıdır. Rezerv birikimi hizmete erişimin kanıtı değildir. %60 kayıp senaryosunda ilk dönemden sonraki hizmetler modellenmemiştir.' if lang=='TR'
                       else 'Coverage is the lowest fulfillment ratio of any need record in evaluated periods. Accumulating reserves does not establish service access. In the 60% loss scenario, service after the first period is not modeled.'), '']
        (HERE / f'results-table-{lang}.md').write_text('\n'.join(lines), encoding='utf-8')


def main():
    results = [run_scenario(spec) for spec in SCENARIOS]
    checks = independent_checks(results)
    checks['space_time_and_authority'] = spacetime_checks()
    payload = dict(schema='mabun.v04.synthetic-allocations.v1',
                   data_kind='SYNTHETIC_NOT_CALIBRATED',
                   python=platform.python_version(), scipy=scipy.__version__,
                   numpy=np.__version__, solver='scipy.optimize.linprog / HiGHS',
                   units='constant-purchasing-power accounting units and divisible service units',
                   budget_case_authority='All illustrated council enterprises are authorized social-purpose institutions; creative private income is not assigned to endowments.',
                   demand_labels=list(NAMES), periods=6,
                   initial_balances=[10]*4, initial_fund=20,
                   fixed_payments=FIXED.tolist(), base_distributions=BASE_D.tolist(),
                   need_quantities=NEEDS.tolist(), share_rates=SHARE.tolist(),
                   checks=checks, results=results)
    (HERE / 'synthetic-results.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    with (HERE / 'synthetic-ledger.csv').open('w', newline='', encoding='utf-8') as f:
        fields = ['scenario', 'period', 'status', 'council', 'distribution',
                  'delivered', 'unmet', 'coverage', 'fixed_cost', 'variable_cost',
                  'grant', 'end_balance', 'end_fund']
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for s in results:
            for e in s['ledger']:
                if e['status'] != 'FEASIBLE':
                    writer.writerow(dict(scenario=s['id'], period=e['period'], status=e['status']))
                    continue
                for j, label in enumerate(NAMES):
                    writer.writerow(dict(scenario=s['id'], period=e['period'], status=e['status'],
                                         council=label, distribution=e['dividends'][j],
                                         delivered=e['delivered'][j], unmet=e['unmet'][j],
                                         coverage=e['coverage'][j], fixed_cost=e['fixed_costs'][j],
                                         variable_cost=e['variable_costs'][j], grant=e['grants'][j],
                                         end_balance=e['balances'][j], end_fund=e['fund']))
    sensitivity = [run_scenario(dict(id=f'common_{m:.2f}', multiplier=float(m)))
                   for m in np.linspace(0.4, 1.2, 17)]
    (HERE / 'income-sensitivity.json').write_text(json.dumps(sensitivity, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    make_tables(results)
    print(json.dumps(dict(checks=checks, summary=[{k:r[k] for k in
          ('id','feasible_periods','failure_period','min_coverage','last_free_reserve')}
          for r in results]), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
