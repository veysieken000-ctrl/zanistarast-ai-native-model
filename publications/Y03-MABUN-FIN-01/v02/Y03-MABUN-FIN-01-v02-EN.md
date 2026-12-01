# Multiperiod Obligations and Resilience in Tax-Free Service Financing

**Veysi yê MALA SAF**

Independent researcher

ORCID: https://orcid.org/0009-0000-8560-6826

Author preprint | Original English | v02 | 1 December 2026

DOI: https://doi.org/10.5281/zenodo.24729959

Submitted manuscript. This version has not been accepted or independently peer reviewed.

CC BY 4.0 | © 2026 Veysi yê MALA SAF

## Abstract

Owning income-producing assets is different from meeting future service obligations when they fall due. This article examines the Mabûn Economic Model’s objective of tax-free services and gradual institutional financial autonomy in a finite system where maintenance decisions change subsequent income and service capacity. Cash, operable capacity and obligations with specified deadlines are kept distinct. For finite decision and disturbance sets, backward feasibility is shown to be necessary and sufficient for a feedback policy that meets the represented obligations. Constructed comparisons with the same initial money and total demand show that maintenance effectiveness, or changing deadlines alone, can change feasibility. Two separate computational implementations agree on 326,592 initial states across 3,888 finite parameter configurations. These results are neither institutional data, a probabilistic success forecast nor proof that a tax-free society has been achieved. The constructed comparisons show that common opening money and total demand do not specify the problem adequately. No new general control theorem is claimed.

**Keywords:** Mabûn; service obligation; maintenance; cash timing; feedback; robust feasibility.

## 1. Question, method and distinct contribution

An educational institution's holding may earn a profit while a teacher's salary falls due before the revenue is collected. Even if money is available in time, deferred maintenance may make the service building unusable. In either case, the recorded need and the responsibility to provide the service remain. The research question is: when income-producing assets, maintenance and dated services affect one another, which decisions can meet the obligations under specified disturbances?

Merely adding periods is insufficient. If income and expenditure sequences are fixed externally, the largest cumulative deficit determines the required cash reserve. That familiar accounting result is not presented as a new discovery. Here, maintenance changes subsequent physical capacity and the revenue generated from it. Future income therefore cannot be fixed independently of the decisions producing it. The deadline of a future service can also change whether today's maintenance may be deferred.

The method combines conceptual distinctions, bounded comparison with selected primary literature, derivation in a finite system and constructed comparisons. No new general control theorem is claimed. The contribution is an explicit application of established backward feasibility reasoning to service rights, usable assets, payment order and maintenance. It supplies an inspectable boundary against inferring lasting financial autonomy from a single profitable period.

## 2. Mabûn, institutional purposes and kinds of justification

Mabûn concerns the economic relations of need, labour, production, sharing and resource circulation. Hebûn provides the ontological foundation of existence and relations; Zanabûn examines justification of knowledge claims; Rasterast carries reading, monitoring, criticism, assessment and correction. Rabûn concerns the institutional governance of shared life. Their integration preserves differentiated functions: knowing a need, authorising expenditure and a person receiving the service are distinct relations.

The foundational principle is that ethics proceeds from judgement and returns to judgement. Ehad is uncreated; human volitional judgement is corrigible within knowledge, intention and responsibility. Natural order and the person's decision through the unity of essence, emotion and reason cannot be reduced to a single kind of evidence. This ontological and theological framework directs the purpose of economic accounting; a cash inequality is not its empirical proof. Cosmic dimensions, the person's integrated layers and research production layers likewise remain distinct axes.

Rabûn has three main councils: Ethics, Judgement and Economy. Ethics retains its higher role in common direction and integration; Judgement carries organisation, law and implementation; Economy carries circulation between needs and material realisation. The developed objective is for specialist institutions to sustain staff, services, maintenance and infrastructure through their own foundations and holdings. A common start-up budget or solidarity support remains possible. Responsibility for necessary health or education services does not disappear because they do not yet generate income.

A holding, foundation, group ownership and private enterprise can involve different rights and responsibilities. This model does not convert them into one ownership form. A tax-free society is a design objective, not an assumed accomplishment. A basic-needs right is not payment for a production score or holding profit. An accounting shortfall identifies an obligation that the represented resources cannot meet; it does not establish that the right is absent.

## 3. Comparison with primary literature

Kalaitzidakis and Kalyvitis (2004, §2.1, especially (5)-(7)) model maintenance affecting the depreciation of public capital. Maintenance effectiveness is thus an established economic modelling question. Their tax-financed growth objective does not validate tax-free service provision. The comparison taken here is that maintenance decisions alter subsequent production conditions.

Bertsekas and Rhodes (1971, §§2-3) examine keeping an uncertain dynamic system within target sets through backward reachability. The present finite feasibility derivation belongs to that methodological family. Its contribution is the explicit conjunction of cash and service constraints, rather than rediscovery of the general backward method.

Ben-Tal et al. (2004, §1, Example 1.1) distinguish decisions taken before uncertainty is realised from decisions adjusted to later information. Two service-model branches sharing the same observed history cannot be assigned different earlier decisions. This information restriction explains why finding a separate plan after seeing each scenario is insufficient.

IMF (2018, Chapter 1, printed pp. 2-3) discusses asset liquidity and restrictions on use in fiscal assessment. The inference here is that a service building's value must not be entered as today's unrestricted cash. Selected passages provide the comparison; the report's country data are not reanalysed.

These four comparisons are neither a systematic literature review nor evidence of Mabûn's superiority. Existing maintenance and robust-control research also calls for caution about the separate publication novelty of this application. The priority is to state a claim's conditions and the precise inference challenged by a counterexample.

## 4. System boundary, units and sequence within a period

The unit of analysis is an institution with defined rights and obligations, or an explicitly consolidated group. The horizon consists of service periods t = 0, ..., T-1. Write the opening state as:

**(1)**

$$
s_t=(B_t,K_t,Q_t).
$$

B_t is unrestricted usable cash, K_t a vector of operable capacities, and Q_t outstanding commitments classified by service and deadline. Cash is recorded in monetary units and each capacity in its own physical unit. A teacher-hour cannot be added to a monetary unit. Shared staff or equipment used simultaneously by multiple services requires an additional constraint.

**Table 1. Records that must remain distinct**

| Record | Unit or meaning | Additional requirement for the conclusion |
|---|---|---|
| Unrestricted cash B | Money on a common price basis | Payment time and permitted use |
| Operable capacity K | Hours, suitable places, vehicles or a distinct vector | Location, quality and complementary inputs |
| Obligation Q | Type, quantity, person/group and deadline | Justified need and service conditions |
| Revenue R | Money actually collectible | Source, collection time and disturbance |
| Maintenance decision m | Operation and monetary cost | Evidenced effect on subsequent capacity |
| External support E | Usable transfer from a stated source | Duration, conditions and the donor's account |

At each period's beginning, the current state and previous observations are known. The institution chooses maintenance and service, makes the payment and supplies service using current capacity. The period's uncertain revenue and disturbance then occur; income is collected and the next capacity observed. End-of-period receipts cannot fund the same period's opening payment. An institution collecting revenue first requires a different sequence; results do not automatically carry over to that timing.

Fixed prices, a specified horizon and observed states are explicit simplifications. Unknown records cannot be replaced by zeros. Applications involving exchange rates, inflation, changing demand, staff loss or multiple payment dates must add the relevant states and transitions.

## 5. Service, maintenance and obligation transitions

Let u_t = (m_t, y_t) combine maintenance and service quantities. C_t(s_t,u_t) is the sum of represented service, maintenance, personnel and other payments. Revenue R_t is defined so that operating costs are not deducted twice. Let E_t be external support with its collection time specified in the same way:

**(2)**

$$
B_{t+1}=B_t-C_t(s_t,u_t)+R_t(K_t,u_t,w_{t+1})+E_t(w_{t+1}).
$$

Prepayment and capacity constraints are additionally required:

**(3)**

$$
B_t\geq C_t(s_t,u_t),\quad A_t y_t\leq K_t,\quad y_t\geq 0.
$$

A_t contains physical input requirements for the specified services. Unless all necessary inputs are represented, this inequality is not sufficient for actual service. Payment or a service opportunity is also different from a person's actual use and benefit.

Maintenance affects the next operable state:

**(4)**

$$
K_{t+1}=F_t(K_t,m_t,y_t,w_{t+1}).
$$

F must specify maintenance effects, use-related wear and disturbances. No general law of equal maintenance benefits under all conditions is asserted. A real asset's maintenance delays, repair time or irreversible damage must be represented in F. In the numerical example, current maintenance does not increase current capacity.

Each commitment in Q_t retains its service type and deadline. All obligations falling due must be met through suitable service; future obligations can be reduced early only if early delivery is meaningful for that service. Newly notified obligations are added to commitments remaining for the next period:

**(5)**

$$
Q_{t+1}=\operatorname{Shift}(Q_t-y_t)+\operatorname{New}_{t+1}.
$$

Here y_t has the same units as the commitment cells, and subtraction cannot produce a negative remainder. Shift advances the deadline index only. An amount unmet at its deadline cannot simply be deleted within a successful transition. Later compensation may be recorded separately; it does not make the earlier service timely. The numerical examples have no new commitments and no storable service, so y_t = d_t is mandatory in every period.

## 6. Observed information and robust feasibility

w_(t+1) is a disturbance not yet known when the decision is made and belonging to an explicit set W_t. A policy π selects decisions from observed state and history. Robustness here means satisfying the conditions on every path within the declared disturbance set. No probabilities are assigned. Neither a success percentage nor protection against events outside the set follows.

The initial model uses a product of period-specific disturbance sets. If a loss changes which later losses remain permitted, the remaining disturbance budget or relevant history must enter the state. Otherwise repeatedly selecting independent adverse shocks can be unduly conservative, while forgetting relevant histories can produce mistaken optimism.

The terminal target G_T specifies final cash, operable capacity and remaining-obligation requirements. Commitments extending beyond the horizon must enter G_T or an extended horizon rather than being treated as zero. Starting with V_T = G_T, define:

**(6)**

$$
V_t=\{s:\text{some admissible }u\text{ makes the transition admissible and }H_t(s,u,w)\in V_{t+1}\text{ for every }w\in W_t\}.
$$

**Proposition 1.** With finite state, decision and disturbance sets, a state representing the necessary observed history, and correctly represented period constraints and terminal target, s_t ∈ V_t is necessary and sufficient for a policy meeting the obligations over the remaining horizon under every represented disturbance.

**Reasoning.** At the terminal date, V_T is the target condition by definition. One step earlier, a single admissible decision is selected from each included state, requiring every disturbance successor to remain in V_T. Repeating the argument backwards proves sufficiency. Outside the set, either no admissible first decision exists or each decision has at least one permitted disturbance leading outside the next feasible set. This establishes necessity by induction. Finiteness permits selection of the decisions; continuous spaces require separate existence and regularity conditions.

Quantifier order matters: one decision first, then every disturbance. Suppose a budget of one unit permits preparation for only one service type, A or B, before learning which type will be needed. Each separate disturbance has an appropriate preparation, but no single preparation meets both. Two plans chosen as though future need were already known do not constitute an implementable policy. Branching decisions taken after the relevant disturbance is observed is legitimate.

## 7. An exact reserve threshold in the coupled submodel

For computation, choose a single-service submodel with integer capacity k ∈ {0,1,2,3}. Known demand d_t must be met fully at its deadline; early service cannot be stored. Maintenance m ∈ {0,1} costs a m, and the unit service cost is c. Capacity and receipts are:

**(7)**

$$
f(k,m)=\min(3,\max(0,k-1+\eta m));\quad r(k,w)=\max(0,\rho k-\ell w).
$$

η ∈ {0,1} represents capacity preservation through maintenance. η = 1 preserves one capacity unit otherwise lost; it does not expand the asset beyond its opening capacity. With η = 0, the same maintenance payment provides no such preservation. w ∈ {0,1}, and ℓ is the maximum size of the period's revenue loss. This disturbance affects receipts only, not physical capacity. Taxes, borrowing, asset sales and within-horizon external support are zero. Opening cash is a stipulated exogenous endowment, not spontaneously generated revenue. The calculation does not verify that endowment's actual historical origin.

K is a fictional state jointly determining the asset group's service ceiling and receipts. This special technology assumes no additional scarce capacity use for revenue that must be subtracted from service capacity. If actual revenue activities share staff or assets with services, a joint-use constraint must be added to (3). Additional production costs absent from the example are assumed zero; no claim is made that they are zero in a real holding.

Let b* and k* be terminal cash and capacity floors. v_t(k) is the least opening cash needed to meet remaining demand from capacity k. Write v_t(k) = ∞ for physical infeasibility; this symbol does not mean missing data. At the terminal date, v_T(k) = b* if k ≥ k*, and ∞ otherwise. If d_t > k, set v_t(k) = ∞. In other cases:

**(8)**

$$
v_t(k)=\min_{m\in\{0,1\}}\left[c d_t+a m+\max\left(0,\max_{w\in\{0,1\}}\{v_{t+1}(f(k,m))-r(k,w)\}\right)\right].
$$

**Proposition 2.** Under this submodel's payment sequence and finite decisions, the opening state is robustly feasible if and only if B_t ≥ v_t(k).

**Reasoning.** For fixed m, C = c d_t + a m must first be paid, requiring B_t ≥ C. After each disturbance, at least v_(t+1)(f(k,m)) cash must remain. Combining B_t - C + r(k,w) ≥ v_(t+1)(f(k,m)) over all disturbances with prepayment gives the bracketed requirement. The lesser of the two maintenance requirements is selected. Backward induction preserves the threshold property. Cash above a sufficient level remains sufficient because surplus cash can be retained without cost. Cash-holding penalties, balance-dependent constraints or different rights require re-examination of this special threshold form.

Checking the final balance alone is insufficient when payments precede receipts. If a service unit must be paid for now and revenue is collected in the evening, zero opening cash cannot pay for it even if the closing receipt is large. The max(0, ...) term and the current cost outside it in (8) preserve this intermediate payment constraint.

## 8. Two comparisons with the same opening cash and total demand

Take T = 3, K_0 = 2, d = (1,2,2), a = 2, c = 1, ρ = 2, η = 1 and ℓ = 0. Require K_3 ≥ 1 and B_3 ≥ 0 at the end. Equation (8) gives a minimum opening cash of 3. A feasible maintenance sequence is (1,1,0).

**Table 2. Constructed path with opening cash 3; receipts arrive at period end**

| Period | Opening B | K | Due d | Maintenance m | Prepayment | Receipt | Closing B | Next K |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 3 | 2 | 1 | 1 | 3 | 4 | 4 | 2 |
| 1 | 4 | 2 | 2 | 1 | 4 | 4 | 4 | 2 |
| 2 | 4 | 2 | 2 | 0 | 2 | 4 | 6 | 1 |

In the first comparison only η changes, to zero; opening cash remains 3 and total demand remains 5. With or without maintenance, K_1 = 1, so the second period's two service units cannot be supplied. Because extra money cannot create capacity in this submodel, no opening cash amount repairs that physical gap. The result does not assert that maintenance is generally ineffective. It exposes the logical mistake of equating a maintenance payment with its capacity effect.

In the second comparison only deadlines change, to d = (2,1,2); total demand is still 5 and opening cash still 3. Since the last period requires two capacity units, maintenance is necessary in both preceding periods. Yet the first service payment and maintenance together cost 4. Skipping maintenance irreversibly reduces subsequent capacity. Thus 3 is insufficient and the minimum reserve is 4. Neither total demand nor an undisclosed initial endowment explains the difference between the calendars.

These comparisons do more than append a period to an externally specified revenue sequence. Capacity simultaneously determines service and future receipts, separating a cash gap from physical infeasibility. They do not measure a real holding's income technology. An asset with repair or purchasable expansion options could produce a different result.

## 9. Disturbances, terminal targets and computational checking

Retain demand (1,2,2) and allow w ∈ {0,1} in every period. A decision cannot depend on its period's still-unobserved w. Changing the permitted revenue-loss magnitude gives:

**Table 3. Exact opening cash for the declared disturbance paths only**

| Loss magnitude ℓ | Lowest period receipt at K = 2 | Required B_0 | Scope |
|---:|---:|---:|---|
| 0 | 4 | 3 | Base construction |
| 1 | 3 | 4 | Every binary disturbance path |
| 2 | 2 | 5 | Every binary disturbance path |
| 3 | 1 | 7 | Every binary disturbance path |

For ℓ = 2 and B_0 = 5, adverse revenue in every period produces cash 5 → 4 → 2 → 2 and capacity 2 → 2 → 2 → 1. All eight binary disturbance paths across the three periods are checked. Expanding a disturbance set cannot enlarge the set of feasible decisions; with other conditions fixed, extending the robustness requirement cannot reduce the necessary reserve. This qualitative implication does not establish a real-world distribution of losses.

The terminal target also matters. With base revenue, jointly strengthening the target to K_3 ≥ 2 and B_3 ≥ 6 raises the threshold to 5. The first example's K_3 = 1 does not meet that stronger target. Ending maintenance in the final period can satisfy a finite target; it does not establish indefinite continuity. An indefinite obligation requires additional invariance or extended-horizon and renewal conditions.

Two separate implementations use exact integer calculations. The first computes (8) backwards. The second uses no threshold formula: at every observation node it directly examines whether one decision works under every subsequent disturbance. Twenty-seven three-period demand calendars, two maintenance effects, three losses, two revenue coefficients, three maintenance costs, two service costs and two terminal capacity floors produce 3,888 configurations. Four opening capacities and 21 cash values, including 0 and 20, are checked for each: 326,592 comparisons with no discrepancy. This grid exhausts neither all mathematical cases nor independent external review. The propositions provide the general reasoning; the grid checks the implementations for errors.

## 10. The tax-free objective, solidarity and consolidation

An institution collecting no taxes and covering every cost from its own revenue are separate conditions. A fictional institution with own revenue 3, costs 5 and external support 2 has a balanced account, but not without that support. Whether the support comes from taxation, gifts or another institution's revenue must be disclosed at the system boundary. The analysis does not determine any country's legal definition of a tax; it examines whether resources and burdens are concealed.

Internal transfers create no aggregate cash when consistently consolidated. For net transfers E_i received by institution i within a closed group:

**(9)**

$$
\sum_i E_i=0.
$$

This does not make solidarity unnecessary. Timely movement of money and service capacity can meet a local gap. But when an income disturbance affects all institutions, an aggregate deficit cannot be eliminated by internal transfers alone. The authority, delay and conditions of transfer, and access to physical service capacity, remain additional requirements.

Opening assets, free public land, conditional donations, compulsory user payments, deferred wages or undisclosed borrowing cannot be hidden outside the account. Each has a source, opportunity cost and bearer of the burden. A positive result in a model without taxation does not show that every compulsory burden or distributional problem has disappeared from society.

Financial feasibility also supplies neither ethical appropriateness nor legitimate spending authority. Changing a service obligation is not merely a technical reduction of a person's right. The set V concerns the satisfiability of specified conditions. Choosing the right, identifying the decision maker or defending priorities under scarcity requires separate reasons. Rasterast preserves a trace of correction; it does not automatically become an office with budgetary powers.

## 11. Data and alternative explanations for an actual test

No real institution's income, asset and service data are available in this study, so η, ρ and ℓ are not estimated. Absent evidence is different from a new measurement equal to zero. Applied investigation should first collect payment dates, unrestricted and restricted cash, functional asset condition, maintenance operations and dated service obligations within the same institutional boundary. The person, location, time and quality of delivered service require verification separately from financial totals.

Testing maintenance effects requires definitions of the operation, delay, cost, initial damage and actual intensity of use. Well-managed institutions might both maintain assets more and earn more revenue; that association alone does not identify η. Demand composition, management quality, staff loss, price changes and external support are alternative explanations. Without a suitable comparison design and visible missing records, a fictional threshold must not be transferred to a real institution.

Alternative financing arrangements should be compared on the same scope, opening endowment, service obligation, price basis and disturbance scenarios. Superiority of a common budget, foundation income, cooperative production or another income structure cannot be inferred from its name. Outcomes include timely service, unmet amounts, capacity loss, outside support and who carries the risk, alongside closing cash. These records can investigate whether financial autonomy, solidarity and service rights are jointly preserved.

The strongest objection is that the system represents only a small part of a real economy. This is correct: price formation, general equilibrium, employment, scale and environmental effects are not modelled. A second objection is that robust analysis may demand large reserves because of extremely adverse paths. Justifying the disturbance set is therefore essential. A probabilistic alternative must specify the distribution and acceptable service risk; selecting favourable disturbances after seeing the result is not a solution.

## 12. Conclusion

Investigating tax-free services requires more than asset size or a single period's profit. Maintenance effects on later capacity and receipts, service deadlines, collection order, decision information and the terminal target must be specified together. Backward feasibility identifies policies satisfying these conditions in the finite model; the special submodel yields an exact opening reserve.

The constructed comparisons show that common opening money and total demand do not specify the problem adequately. Money can remedy some gaps; no amount of money can remedy certain physical gaps within this model. The distinction locates the missing condition while preserving the institution's service responsibility. The result is an explicit, falsifiable and correctable set of conditions for investigating a claim, rather than a judgement that an actual tax-free economy has succeeded or failed.

## Research and contribution statement

The conceptual and normative framework is the author's work. Formalisation, computation and bilingual writing were developed with AI assistance; the detailed model and record procedure are not presented as implemented founder legislation. No human-participant data, new field observations, revenue forecasts or real parameter fits are used. Calculations are synthetic; agreement between two internal implementations is not independent external evaluation.

## Statements and Declarations

### Funding

This research received no external funding or support.

### Competing interests

The author is the originator of the conceptual framework discussed in this article and declares no other competing interests.

### Data availability

This study uses constructed examples and synthetic finite-model calculations, not institutional or human-participant data. The model equations, parameter grid and summary comparison counts are described in the manuscript. No separate dataset or code supplement accompanies this submission.

## References

1. Ben-Tal, A., Goryashko, A., Guslitzer, E., & Nemirovski, A. (2004). Adjustable robust solutions of uncertain linear programs. *Mathematical Programming*, 99, 351-376. https://doi.org/10.1007/s10107-003-0454-y. Compared: §1, Example 1.1 and the information basis of decisions. Author's university copy: https://www2.isye.gatech.edu/~nemirovs/MP_Elana_2004.pdf.
2. Bertsekas, D. P., & Rhodes, I. B. (1971). On the minimax reachability of target sets and target tubes. *Automatica*, 7(2), 233-247. https://doi.org/10.1016/0005-1098(71)90066-5. Compared: §§2-3, printed pp. 234-237. Full-text copy: https://tahashafa.com/assets/PDFs/On_the_Minimax_Reachability_of_Target_Sets_and_Target_Tubes.pdf.
3. International Monetary Fund (2018). *Fiscal Monitor: Managing Public Wealth*. Washington, DC, October. Compared: Chapter 1, printed pp. 2-3, liquidity and restrictions on use. https://www.imf.org/-/media/files/publications/fiscal-monitor/2018/october/pdf/fm1802.pdf.
4. Kalaitzidakis, P., & Kalyvitis, S. (2004). On the macroeconomic implications of maintenance in public capital. *Journal of Public Economics*, 88(3-4), 695-712. https://doi.org/10.1016/S0047-2727(02)00221-9. Compared: §2.1, (5)-(7). Author's university copy: https://www2.aueb.gr/users/kalyvitis/page/JPubEc2004.pdf.
