"""Synthetic event histories, horizon bounds, and nonpreemptive opportunity checks."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def horizon_status(completion, reliable_end, horizon):
    if completion is not None and completion <= reliable_end and completion <= horizon:
        return 'POSITIVE'
    if reliable_end >= horizon:
        return 'NEGATIVE' if completion is None or completion > horizon else 'POSITIVE'
    return 'UNKNOWN'


def longest_common_run(authority_mask, means_mask, first=2, deadline=8):
    usable = authority_mask & means_mask
    best = run = 0
    for t in range(first, deadline):
        run = run + 1 if usable & (1 << t) else 0
        best = max(best, run)
    return best


def independent_start_search(authority_mask, means_mask, duration=2, first=2, deadline=8):
    for start in range(first, deadline - duration + 1):
        permitted = all((authority_mask >> t) & 1 for t in range(start, start + duration))
        equipped = all((means_mask >> t) & 1 for t in range(start, start + duration))
        if permitted and equipped:
            return True
    return False


def interval_mask(start, end):
    return sum(1 << t for t in range(start, end))


def run():
    inherited = [
        {'id':'A','warning':0,'confirmation':2,'verified_completion':6,'reliable_end':10},
        {'id':'B','warning':0,'confirmation':1,'verified_completion':9,'reliable_end':10},
        {'id':'C','warning':0,'confirmation':4,'verified_completion':None,'reliable_end':10},
    ]
    for c in inherited:
        c['onset'] = None
        c['warning_to_confirmation'] = c['confirmation'] - c['warning']
        c['horizon8_status'] = horizon_status(c['verified_completion'],c['reliable_end'],8)
        if c['verified_completion'] is not None:
            c['confirmation_to_verified'] = c['verified_completion']-c['confirmation']
            c['warning_to_verified'] = c['verified_completion']-c['warning']
            assert c['warning_to_verified'] == c['warning_to_confirmation']+c['confirmation_to_verified']
        else:
            c['confirmation_to_verified_lower_bound'] = c['reliable_end']-c['confirmation']
            c['warning_to_verified_lower_bound'] = c['reliable_end']-c['warning']
    assert [c['horizon8_status'] for c in inherited] == ['POSITIVE','NEGATIVE','NEGATIVE']
    assert inherited[0]['warning_to_verified']==6 and inherited[1]['warning_to_verified']==9
    assert inherited[2]['confirmation_to_verified_lower_bound']==6
    extra = {'warning':0,'verified_completion':None,'reliable_end':5,
             'horizon8_status':horizon_status(None,5,8)}
    assert extra['horizon8_status']=='UNKNOWN'
    assert horizon_status(4,5,8)=='POSITIVE'
    assert horizon_status(8,8,8)=='POSITIVE'
    assert horizon_status(None,8,8)=='NEGATIVE'
    assert horizon_status(9,10,8)=='NEGATIVE'

    fixed_sets = 0
    for s,f,u in product(range(7),repeat=3):
        n=s+f+u
        if not n:continue
        possibilities=[Fraction(s+sum(bits),n) for bits in product([0,1],repeat=u)]
        assert min(possibilities)==Fraction(s,n) and max(possibilities)==Fraction(s+u,n)
        fixed_sets+=1
    assert fixed_sets==342
    proportion = Fraction(1,3)
    assert (Fraction(1,4),Fraction(2,4))==(Fraction(1,4),Fraction(1,2))

    dj=[]
    for label,h,e,pub,check,end in [
        ('D',7,3,None,None,9),('E',4,7,None,None,9),('F',4,6,None,None,9),
        ('G',4,6,8,None,9),('H',4,None,None,None,9),('I',4,5,None,None,5),('J',4,5,7,9,9)]:
        starts=[max(2,h,x) for x in ([5,6,7] if label=='H' else [e])]
        opportunities=[start+2<=8 for start in starts]
        dj.append({'id':label,'effective_authority':h,'usable_means':([5,6,7] if label=='H' else e),
                   'earliest_starts':starts,'timely_feasibility_possibilities':opportunities,
                   'publication_time':pub,'verification_time':check,'reliable_end':end,
                   'publication_horizon8':horizon_status(pub,end,8),
                   'verification_horizon9':horizon_status(check,end,9)})
    assert [x['timely_feasibility_possibilities'] for x in dj]==[[False],[False],[True],[True],[True,True,False],[True],[True]]
    assert [(x['publication_horizon8'],x['verification_horizon9']) for x in dj]==[
        ('NEGATIVE','NEGATIVE'),('NEGATIVE','NEGATIVE'),('NEGATIVE','NEGATIVE'),
        ('POSITIVE','NEGATIVE'),('NEGATIVE','NEGATIVE'),('UNKNOWN','UNKNOWN'),('POSITIVE','POSITIVE')]

    grid_checked=0;feasible=0
    for a in range(256):
        for e in range(256):
            by_run=longest_common_run(a,e)>=2
            by_search=independent_start_search(a,e)
            assert by_run==by_search
            grid_checked+=1;feasible+=by_run
    assert grid_checked==65536
    ap,ep=interval_mask(2,6),interval_mask(6,8)
    aq,eq=interval_mask(6,8),interval_mask(2,6)
    k_actual=independent_start_search(ap,ep) or independent_start_search(aq,eq)
    k_naive=independent_start_search(ap|aq,ep|eq)
    assert not k_actual and k_naive
    a=interval_mask(2,8);e=interval_mask(2,3)|interval_mask(5,6)
    l_actual=independent_start_search(a,e)
    l_total=sum(bool((a&e)&(1<<t)) for t in range(2,8))
    assert l_total==2 and not l_actual
    return {'schema':'zanistarast.l2k01.synthetic-checks.v1',
      'kind':'STIPULATED_EVENTS_AND_FINITE_GRID_NOT_FIELD_DATA','new_empirical_observations':0,
      'inherited_A_C':inherited,'inherited_additional_missing_followup':extra,
      'fixed_horizon_example':{'known_outcome_proportion':str(proportion),'full_four_case_bounds':['1/4','1/2'],
                             'not_confidence_interval_or_forecast':True},
      'bounds_binary_completion_enumeration':{'nonempty_S_F_U_triples_checked':fixed_sets,'each_count_range':[0,6],
                                            'all_endpoints_attainable_without_constraints_between_unknown_statuses':True},
      'inherited_D_J':dj,
      'opportunity_grid':{'slot_count':8,'confirmation_time':2,'deadline':8,'duration':2,
                          'authority_means_mask_pairs_checked':grid_checked,'feasible_pairs':feasible,
                          'two_independent_algorithms_match':True,'continuous_universal_empirical_proof':False},
      'new_K':{'actual_same_actor_feasible':k_actual,'naive_cross_actor_union_feasible':k_naive},
      'new_L':{'actual_uninterrupted_feasible':l_actual,'total_separated_available_time':l_total},
      'full_fault_or_system_superiority_established':False}


if __name__=='__main__':
    result=run()
    Path(__file__).with_name('MODEL-SONUCLARI.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'mask_pairs':result['opportunity_grid']['authority_means_mask_pairs_checked'],
                     'fixed_set_triples':result['bounds_binary_completion_enumeration']['nonempty_S_F_U_triples_checked'],
                     'all_checks_passed':True}))
