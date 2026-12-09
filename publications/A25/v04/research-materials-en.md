# Research materials
## Reproducing the conditional Mabûn allocation cases

**Veysi yê MALA SAF — A25 v04-p01. CC BY 4.0.** Original preprint DOI: [10.5281/zenodo.25025838](https://doi.org/10.5281/zenodo.25025838).

All examples are synthetic. They examine conditional accounting, allocation, physical suitability, timing, and authorization relationships. They are not observations from a population or a prediction of institutional success.

## 1. Source and execution

The accompanying model.py is the executable Python implementation. Save it in an empty working directory and run python3 model.py. The recorded environment is Python 3.12.16, NumPy 2.3.5, and SciPy 1.17.0. Optimization uses scipy.optimize.linprog with HiGHS.

The source writes synthetic-results.json, synthetic-ledger.csv, income-sensitivity.json, space-time-results.json, and table fragments to that directory. All four supplied numerical files were reproduced byte for byte in the recorded environment.

The allocation procedure uses four sequential linear programs: maximize the lowest fulfillment ratio; maximize total proportional fulfillment at that ratio; minimize service cost at that coverage; and minimize common-fund grants. Council and common-fund balances carry forward between periods. Fixed-payment infeasibility stops the scenario and is not treated as successful zero-service provision.

## 2. Baseline inputs

**Table S1. Four synthetic service accounts**

| Input | Education | Health | Planning | Food |
|---|---:|---:|---:|---:|
| Need units | 20 | 20 | 20 | 20 |
| Distributable income | 120 | 90 | 70 | 110 |
| Fixed service cost | 60 | 45 | 35 | 50 |
| Unit variable cost | 2 | 2 | 1.5 | 2 |
| Initial council reserve | 10 | 10 | 10 | 10 |
| Common-fund share | 10% | 10% | 10% | 10% |

Six periods are planned. The initial common-fund reserve is 20. Full provision costs 340 per period, against baseline income of 390. Monetary amounts are fictional constant-purchasing-power accounting units; services are divisible units. These four accounts are service fields, not four additional principal councils.

## 3. Scenario and output records

Seven budget cases examine the baseline; an 80% loss of education income in period 3; persistent 50% and 60% losses in all incomes; an unsuitable local education package; suitable mobile teaching at unit cost 3; and a suitable package with no teaching capacity.

Synthetic-ledger.csv contains a council row for each feasible period and an explicit failure record when a scenario stops. Synthetic-results.json retains inputs, solver outputs, balances, and the internal checks. Income-sensitivity.json contains 17 income multipliers from 0.4 to 1.2 inclusive. Space-time-results.json contains nine two-location/two-date or authorization cases checked by separate enumeration.

The four main location comparisons keep budgets nonbinding. They distinguish same-period transport, a one-period journey, a missing connecting route, and the addition of one local unit at the first date. Authorization cases examine the supplied ownership, Morality, and Judgment conditions as model inputs.

## 4. What the checks establish

The source checks 1,024 small two-council cash-feasibility cases, 60 constant-deficit reserve cases, scenario accounting and capacity constraints, and nine separately enumerated allocation cases.

These are internal mathematical and software checks. They are not external peer review or empirical validation of the proposed ownership or council rules. Separate enumeration by the same research process does not establish an independent second knower.

## 5. Limits and responsible reuse

Enterprise distributions are exogenous synthetic inputs. Productive income, prices, ecological stocks, and human behaviour are not estimated. Institutional guarantees remain bounded by income, physical capacity, timing, and available free reserves.

The code solves specified special cases of the article's framework. It does not solve a complete economy, a general-equilibrium model, an ecological dynamic system, or an inevitable future.

Reuse should retain the author attribution, CC BY 4.0 licence, source version, synthetic-data status, and the distinction between conditional mathematics and observed performance. This v04 release does not claim a newly registered DOI.
