"""Reproduce the conditional analytical checks for H03 v13-r01.

Run: python3 verification/H03/v13-r01/checks.py
These calculations are constructed models, not a performance experiment or a
truth certificate for empirical or metaphysical premises. No third-party packages.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
import argparse, json, re, hashlib

ROOT=Path(__file__).resolve().parents[3]
PUB=ROOT/'publications/H03/v13-r01'
checks=[]
def record(name,condition,detail):
    checks.append({'name':name,'passed':bool(condition),'detail':detail})
    if not condition:raise AssertionError(name)

S=set('ABCDE')
ground={
 'acquisition':(set('ABC'),set('ABC')),
 'calibration_before':(set('ABC'),set('ABC')),
 'calibration_after':(set('AB'),set('AB')),
 'extra_check':(set('BC'),set('BC')),
 'reference_C':(set('C'),set('C')),
 'reference_D':(set(),set('D')),
}
def route(*names):
    lo=S.copy();hi=S.copy()
    for name in names:
        a,b=ground[name];assert a<=b<=S
        lo&=a;hi&=b
    return lo,hi
before=[route('acquisition','calibration_before'),route('acquisition','calibration_before','extra_check'),route('reference_C'),route('reference_D')]
after=[route('acquisition','calibration_after'),route('acquisition','calibration_after','extra_check'),route('reference_C'),route('reference_D')]
expected_before=[set('ABC'),set('BC'),set('C'),set()]
expected_after=[set('AB'),set('B'),set('C'),set()]
record('Section 9.4: all four before/after routes',[r[0]for r in before]==expected_before and [r[0]for r in after]==expected_after,{'before':[sorted(r[0])for r in before],'after':[sorted(r[0])for r in after]})
L=set.union(*(r[0]for r in after));U=set.union(*(r[1]for r in after))
record('Section 9.4: supported/open/no-recorded-route partition',L==set('ABC') and U-L==set('D') and S-U==set('E'),{'supported':sorted(L),'open':sorted(U-L),'no_recorded_possible_route':sorted(S-U)})
record('Alternative route preserves C while two old uses lose C','C'not in after[0][0] and 'C'not in after[1][0] and 'C'in L,{'lost_uses':['R1 at C','R2 at C'],'surviving_reason':'R3 reference at C'})
dependent_R3=route('reference_C','calibration_after')
lost=set.union(after[0][0],after[1][0],dependent_R3[0],after[3][0])
record('C is lost when the supposed alternative also needs the defeated calibration','C'not in lost,sorted(lost))
subsets=[{i for i in range(3)if mask&(1<<i)}for mask in range(8)]
narrowings=0
for old,new,other in product(subsets,repeat=3):
    if new<=old:
        assert (new&other)<=(old&other);narrowings+=1
record('Exhaustive finite check: narrowing a required ground cannot enlarge its route',narrowings==216,{'three_case_combinations':narrowings})
duplicates=0
for a,b in product(subsets,repeat=2):
    assert a|a|b==a|b;duplicates+=1
record('Exhaustive finite check: repeated identical routes add no coverage',duplicates==64,{'three_case_combinations':duplicates})
record('Pointwise support does not imply one common adequate route',set('A')|set('C')==set('AC') and not any(set('AC')<=r for r in [set('A'),set('C')]),{'pointwise':True,'one_common_route':False})
record('Individually possible grounds can be jointly incompatible',all(any(h[i] for h in [(True,False),(False,True)])for i in [0,1])and not any(g and h for g,h in [(True,False),(False,True)]),{'history_1':{'g':True,'h':False},'history_2':{'g':False,'h':True},'each_ground_possible':True,'both_in_one_history':any(g and h for g,h in [(True,False),(False,True)]),'consequence':'The upper scope requires a joint compatibility model when open grounds conflict.'})
means={}
for n in range(1,9):
    av=[sum(Fraction(e)for e in errors)/n for errors in product([-1,1],repeat=n)]
    mean=sum(av)/len(av);var=sum(x*x for x in av)/len(av)
    biased=[x+5 for x in av]
    biasmean=sum(biased)/len(biased)
    assert mean==0 and var==Fraction(1,n) and biasmean==5
    means[str(n)]={'private_mean_variance':str(var),'remaining_common_bias':str(biasmean)}
record('R05–R06: shared bias remains while private mean variance decreases',True,means)
record('R05: exact unanimity can be inaccurate',len(set([5]*4))==1 and abs(Fraction(sum([5]*4),4)-0)==5,{'target':0,'reports':[5,5,5,5],'absolute_error':5})
if PUB.exists():
    texts={l:(PUB/f'H03-v13-r01-{l.upper()}.md').read_text()for l in ['en','tr','ku']}
    heads={l:re.findall(r'^#{2,3} (\d+(?:\.\d+)?)\.? ',t,re.M)for l,t in texts.items()}
    record('Three languages retain the same 68 numbered headings',heads['en']==heads['tr']==heads['ku']and len(heads['en'])==68,{'numbered_headings':len(heads['en'])})
    full=json.loads((PUB/'MACHINE-READABLE.json').read_text())
    for l,t in texts.items():
        record('Machine-readable text matches '+l,full['texts'][l]['text']==t and full['texts'][l]['sha256']==hashlib.sha256(t.encode()).hexdigest(),{'language':l})
    record('New revision does not reuse the predecessor DOI as its identifier',full['doi']is None and full['previous_version_doi']=='10.5281/zenodo.24687782',{'revision_doi':full['doi'],'predecessor_doi':full['previous_version_doi']})
report={'article_id':'H03','version':'v13-r01','scope':'Constructed analytical models and text alignment only. No empirical performance, independent peer review or metaphysical truth is established.','independent_peer_review':False,'all_passed':all(x['passed']for x in checks),'checks':checks,'count':len(checks)}
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args()
    text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    if args.output:args.output.write_text(text)
    else:print(text,end='')
