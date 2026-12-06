from pathlib import Path
import json,sys
OUT=Path(__file__).resolve().parent

def j_direct(bits, indices):
    if not indices: raise ValueError('empty compatibility set')
    vals={bits[i] for i in indices}
    return 1 if vals=={1} else -1 if vals=={0} else 0

def j_mask(target, mask):
    if mask==0: raise ValueError('empty compatibility set')
    positive=target & mask
    return -1 if positive==0 else 1 if positive==mask else 0

masks=list(range(1,16)); targets=list(range(16))
assessment_count=0; preservation_count=0
pairs=[(small,large) for large in masks for small in masks if (small&large)==small]
for t in targets:
    bits=[(t>>i)&1 for i in range(4)]
    for m in masks:
        idx=[i for i in range(4) if (m>>i)&1]
        assert j_direct(bits,idx)==j_mask(t,m)
        assessment_count+=1
    for small,large in pairs:
        before=j_mask(t,large);after=j_mask(t,small)
        if before!=0:assert after==before
        preservation_count+=1

worlds=[(1,1,1,1),(0,1,0,1),(1,0,0,1),(1,1,1,0)]
q=[int(all(w)) for w in worlds]
assert q==[1,0,0,0]
trace={'visible_only':j_direct(q,[0,1,2,3]),'knowledge_established':j_direct(q,[0,2,3]),'all_four_premises':j_direct(q,[0]),'no_control':j_direct(q,[2]),'control_evidence_retracted':j_direct(q,[0,2])}
assert trace=={'visible_only':0,'knowledge_established':0,'all_four_premises':1,'no_control':-1,'control_evidence_retracted':0}
for fn,args in [(j_direct,(q,[])),(j_mask,(1,0))]:
    try:fn(*args)
    except ValueError:pass
    else:raise AssertionError('empty set must not produce a verdict')
assert assessment_count==240 and len(pairs)==65 and preservation_count==1040
countermodels=[{'I':1,'E':1,'T':0,'P':0},{'I':1,'E':0,'T':1,'P':0},{'I':1,'E':1,'T':1,'P':0}]
assert countermodels[0]['I'] and countermodels[0]['E'] and not countermodels[0]['T']
assert countermodels[1]['I'] and countermodels[1]['T'] and not countermodels[1]['E']
assert all(countermodels[2][x] for x in ['I','E','T']) and not countermodels[2]['P']

report={'date':'2026-12-06','kind':'finite logical implementation check; no empirical participants','assessment_comparisons':assessment_count,'ordered_nonempty_inclusion_pairs_including_equality':len(pairs),'preservation_comparisons':preservation_count,'worlds_k_c_i_n':worlds,'q':q,'trace':trace,'countermodels':countermodels,'empty_set':'raises ValueError; no verdict','result':'PASS','independent_peer_review':False,'python_version':sys.version}
(OUT/'FINITE_CHECK_RESULTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))

print(json.dumps(report,ensure_ascii=False,indent=2))
