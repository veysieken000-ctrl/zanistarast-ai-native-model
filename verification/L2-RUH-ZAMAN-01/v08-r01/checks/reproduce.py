#!/usr/bin/env python3
"""Post-reset reconstruction of the v08 checks; analytic and synthetic only.

The three manuscripts were recovered byte-identically. This script is a
regenerated equivalent verification, not claimed byte-identical to its lost
pre-reset predecessor. It also reruns pinned archived v06 source checks.
"""
import json,math,pathlib,runpy
from fractions import Fraction as F
ROOT=pathlib.Path(__file__).resolve().parent
def require(c,m):
 if not c:raise AssertionError(m)
old=runpy.run_path(str(ROOT/'archived-v06-reproduce.py'))
baseline={k:old[k]() for k in ('dust_flrw','check_dark_sector','check_relative_progression','check_quantum_clock','check_joint_laws','check_joint_constraints')}
background=[]
for a in [F(1,5),F(1,2),F(1),F(2),F(5)]:
 M=F(3,10)/a**3;L=F(7,10)
 for alpha in [F(0),F(1,4),F(1,2),F(3,4),F(1)]:
  dust=(1-alpha)*M;X=L+alpha*M;p=-L
  require(dust+X==M+L,'Exact total background density')
  require(-3*alpha*M+3*(X+p)==0,'Each X conserves energy')
  require(-1<=p/X<0,'Effective equation of state domain')
  background.append({'a':str(a),'alpha':str(alpha),'rho_total':str(M+L),'w_X':str(p/X)})
ratios=[]
for x in (F(-1,100),F(0),F(1,1000),F(1,100)):
 for da,db in ((F(2),F(1)),(F(1),F(1)),(F(0),F(0))):
  require(1+db*x>0 and 1+da*x>0,'Positive frequencies')
  exact=(1+da*x)/(1+db*x);linear=1+(da-db)*x;error=-(da-db)*db*x*x/(1+db*x)
  require(exact-linear==error,'Exact ratio remainder')
  for K in (F(1),F(11,10),F(9,10)):require(K*(1+da*x)/(K*(1+db*x))==exact,'Common transfer cancels')
  if da==db:require(exact==1,'Equal sensitivities hide a nonzero field in this ratio')
  ratios.append({'chi':str(x),'d_A':str(da),'d_B':str(db),'R':str(exact),'linear_remainder':str(error)})
epsilon=F(1,1000000);eta=F(1,10);bound=epsilon*(1+eta)
require(bound==F(11,10000000),'Conditional ratio bound')
pa=[F(1,2),F(1,2)];qa=[F(0),F(1)];pb=[F(1,4),F(3,4)];qb=[F(1,5),F(3,5)]
require(sum(p*q for p,q in zip(pa,qa))==sum(p*q for p,q in zip(pb,qb))==F(1,2),'Same single-Bernoulli predictive probability')
result={'article_id':'L2-RUH-ZAMAN-01','scientific_version':'v08-r01',
 'verification_provenance':'Equivalent verification regenerated after runtime reset; fresh actual execution, no measurement or fit.',
 'archived_v06_checks':baseline,'exact_background_cases':len(background),'background_rows':background,
 'quantum_conditional_cases':baseline['check_quantum_clock']['conditional_checks'],
 'differential_clock_ratio':{'exact_rational_cases':len(ratios),'common_factor_checks':3*len(ratios),'rows':ratios,
 'example_epsilon':str(epsilon),'assumed_eta':str(eta),'conditional_bound':str(bound),'all_inputs_synthetic':True},
 'different_parameter_priors_can_have_same_single_Bernoulli_trial_prediction':True,
 'no_arbitrary_repeated_dataset_equivalence_claim':True,'archived_v03_scalar_constraints_rerun':False}
print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
