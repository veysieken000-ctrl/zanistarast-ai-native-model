#!/usr/bin/env python3
"""Finite, independent witnesses for L2-K04 v18-r01. No observed data."""
from itertools import product, combinations_with_replacement
from pathlib import Path
import json, math, hashlib

ROOT = Path(__file__).resolve().parents[1]

def latest_demand(t, D, qmax, qmin, W, H):
    s = H-W
    return max(0.0, D-qmax*(s-t)) if t <= s else D+qmin*(t-s)

def legal_profiles(H, W, D, qmin, qmax, amin=0, bmax=None):
    bmax=H if bmax is None else min(H,bmax)
    profiles = set()
    for qs in product(range(qmax+1), repeat=H):
        v=[0]
        for q in qs: v.append(v[-1]+q)
        for s in range(amin,bmax-W+1):
            if v[s] >= D and all(q>=qmin for q in qs[s:s+W]):
                # Stop upon completion; later consumption is unnecessary.
                vv=tuple(v[min(k,s+W)] for k in range(1,H+1))
                profiles.add(vv)
    return profiles

def main():
    counts={'thermodynamic_cases':0,'finite_access_comparisons':0,
            'finite_access_mismatches':0,'envelope_dominance_checks':0,
            'need_window_comparisons':0,'need_window_mismatches':0}
    for M, TH, TC, w, q, T in product([5.,10.,20.],[320.,330.],[280.,290.],[.25,.5,.75],[.1,.2],[285.,300.,340.]):
        Ts=w*TH+(1-w)*TC
        f=lambda x:x-1-math.log(x)
        sig=1000*q*(w*f(TH/T)+(1-w)*f(TC/T))
        dotT=q*(Ts-T)/M
        energy_storage=M*1000*dotT
        energy_in_minus_out=1000*q*(w*TH+(1-w)*TC-T)
        assert abs(energy_storage-energy_in_minus_out)<1e-8
        entropy_storage=M*1000*dotT/T
        transport=1000*q*(w*math.log(TH/T)+(1-w)*math.log(TC/T))
        assert sig >= -1e-10 and abs(entropy_storage-transport-sig)<1e-9
        geometric=TH**w*TC**(1-w)
        assert sig+1e-10 >=1000*q*math.log(Ts/geometric)
        counts['thermodynamic_cases']+=1
    for H in range(1,5):
      budgets=list(combinations_with_replacement(range(8), H))
      for qmax in range(1,4):
       for qmin in range(1,qmax+1):
        for W in range(1,H+1):
         for D in range(5):
          profiles=legal_profiles(H,W,D,qmin,qmax)
          envelope=tuple(latest_demand(t,D,qmax,qmin,W,H) for t in range(1,H+1))
          possible_time=D<=qmax*(H-W)
          if possible_time:
           for v in profiles:
            assert all(a>=b for a,b in zip(v,envelope))
            counts['envelope_dominance_checks']+=1
          for b in budgets:
           actual=any(all(vk<=bk for vk,bk in zip(v,b)) for v in profiles)
           analytic=possible_time and all(vk<=bk for vk,bk in zip(envelope,b))
           counts['finite_access_comparisons']+=1
           if actual!=analytic:counts['finite_access_mismatches']+=1
          for a in range(H+1):
           for end in range(a,H+1):
            need_profiles=legal_profiles(H,W,D,qmin,qmax,a,end)
            time_ok=end>=a+W and D<=qmax*(end-W)
            ev=tuple(latest_demand(t,D,qmax,qmin,W,end) for t in range(1,end+1)) if time_ok else ()
            for b in budgets:
             actual=any(all(vk<=bk for vk,bk in zip(v,b)) for v in need_profiles)
             analytic=time_ok and all(vk<=bk for vk,bk in zip(ev,b[:end]))
             counts['need_window_comparisons']+=1
             if actual!=analytic:counts['need_window_mismatches']+=1
    assert counts['finite_access_mismatches']==0
    assert counts['need_window_mismatches']==0
    D=10*math.log(20)
    stationary=1000*.2*math.log(310/math.sqrt(330*290))
    table_2={}
    for name,budget,end in [('A',(3,3,3,4),4),('B',(3,3,3,4),3),('C',(4,4,4,4),3)]:
        profiles=legal_profiles(4,2,2,1,2,0,end)
        table_2[name]=any(all(vk<=bk for vk,bk in zip(v,budget)) for v in profiles)
    assert table_2=={'A':True,'B':False,'C':True}
    examples={
      'preparation_mass_kg':D,'earliest_completion_s':D/.2+30,
      'minimum_total_mass_kg':D+.1*30,
      'stationary_entropy_production_W_per_K':stationary,
      'equal_total_entropy_J_per_K':stationary*120,
      'remaining_original_material_fraction':math.exp(-24/10),
      'robust_preparation_mass_kg':10.5*math.log(21),
      'table_2_independent_enumeration':table_2,
      'same_stock_access':{'D':2,'qmax':2,'qmin':1,'W':2,'H':4,'release_at':3,
        'required_before_release':latest_demand(3,2,2,1,2,4),
        'initial_two_feasible':False,'initial_three_feasible':True},
      'need_window':{'service_restored_at':4,'eligible_window':[0,3],
        'late_restoration_counted_as_timely':False},
      'repair_paths':{'correct_path_days':2,'avoidable_detour_days':5,'external_delay_days':5,
        'equal_duration_does_not_fix_culpability':True}}
    assert round(stationary,6)==.417102
    assert round(examples['equal_total_entropy_J_per_K'],6)==50.052210
    result={'article_id':'L2-K04','scientific_version':'v18-r01',
      'method':'Analytical proofs plus finite enumeration of integer constant-per-slot flows and nondecreasing stock profiles.',
      'scope':'H=1..4, qmax=1..3, qmin=1..qmax, W=1..H, D=0..4, available stock 0..7; no experiment or inference to all organisms.',
      'budget_convention':'Budget b[k] is available at the start of slot k; stock arriving at its end cannot pay for earlier consumption.',
      'counts':counts,'examples':examples,'all_checks_passed':True,
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'checks'/'MODEL-CHECK-RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'counts':counts,'examples':examples},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
