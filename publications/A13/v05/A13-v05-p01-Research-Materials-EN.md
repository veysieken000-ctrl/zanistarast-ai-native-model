# Research Materials: Source Boundaries, Tables and Finite Verification

**Veysi yê MALA SAF. A13 v05-p01 author-preprint supplement, 2026-12-06. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Source DOI: https://doi.org/10.5281/zenodo.24886025.**

Source text follows unchanged. The separately supplied Python/JSON/README files replace any need to unpack the original submission archive. The selected Turkish passages in Source Cj are original source material, not a Kurmancî translation.

Supplement to “Self, Feeling, Reason and Ethics in an Integrated Human Being”

Anonymized supplement, 6 December 2026

## 1. What these materials provide

The article is a conceptual investigation. Source Cj is a separate anonymized primary-source supplement containing selected original Turkish passages, English translations and dated clarifications. The present document supplies linear text versions of the six manuscript tables, the finite model's inputs and reproduction instructions. The tables and constructed cases are analytical devices, not observations of participants. Published empirical comparisons are identified by their original articles in the manuscript's reference list.

## 2. Code, inputs and reproduction

Unpack A13_v05_RPP_s02_Finite_Check.zip and run python3 FINITE_CHECK.py in the extracted directory. Python 3 and its standard library are sufficient; no third-party package, network access or participant data are required. The script writes FINITE_CHECK_RESULTS.json next to itself and prints the same record. The archive includes a recorded output and an English README. The Python version and run date in a fresh output can differ from the recorded output.

The general check uses four possible worlds, the 15 nonempty subsets of those worlds, and the 16 Boolean target assignments. Two implementations of the assessment function are compared in 240 cases. The 65 ordered nonempty inclusion pairs include equality; across 16 assignments these give 1,040 preservation comparisons. An already determined assessment is preserved when a nonempty compatibility set is restricted while the target proposition and its interpretation remain fixed.

For the specified-omission illustration, the ordered tuples (knowledge, control, intention, normative condition) are (1,1,1,1), (0,1,0,1), (1,0,0,1), and (1,1,1,0). Their conjunction is [1,0,0,0]. The five recorded assessment stages are visible-only = 0; knowledge-established = 0; all-four-premises = +1; no-control = −1; and control-evidence-retracted = 0. Zero means unresolved across compatible situations, not a person's lack of moral value. The empty set raises an error and produces no verdict. Three additional constructed assignments show that experience does not entail external truth, external truth does not entail that experience, and neither together entails permissibility.

The code checks this finite implementation. It does not establish a universal psychological mechanism, confirm the founder ontology, measure öz or calculate final divine judgment. An internal calculation check is not independent external peer review.

## 3. Linear descriptions of the manuscript tables

The numbered entries below reproduce the header and cell content of each native Word table in reading order. They add no observations or numerical results.

### 3.1. Table 1. Research questions concerning layers of the same person

Columns: Layer; Function and scope; Question in this article.

Entry 1. Layer: H1 Physical; Function and scope: Material embodiment and physical carriers; Question in this article: What means and physical access support the action?.

Entry 2. Layer: H2 Biological; Function and scope: Living organization and vital functioning; Question in this article: What conditions arise from need, fatigue and care?.

Entry 3. Layer: H3 Mental; Function and scope: Perception, memory, intelligence and reason; Question in this article: What was perceived, learned and developed as an option?.

Entry 4. Layer: H4 Spirit; Function and scope: Individual integration in the founder ontology; Question in this article: How are personal integrity, meaning and religious orientation considered?.

Entry 5. Layer: H5 Natural-order ahlak; Function and scope: Functioning of the given constitution and relational order; Question in this article: What possibilities, limits and interdependencies exist?.

Entry 6. Layer: H6 Volitional ahlak; Function and scope: The person's judgment through knowledge, intention and choice; Question in this article: Which decision was made on which grounds and enacted?.

### 3.2. Table 2. Conceptual role and limit of warrant

Columns: Concept; Role in this article; What it does not establish by itself.

Entry 1. Concept: Self, öz; Role in this article: Ontological focus of the same person's identity and orientation; What it does not establish by itself: An independently measurable neural part.

Entry 2. Concept: Feeling; Role in this article: Experience, significance, care, protection and orientation toward value; What it does not establish by itself: Truth of an external interpretation or permissibility of action.

Entry 3. Concept: Intelligence, zekâ; Role in this article: Perception, memory, learning, processing and working with possibilities; What it does not establish by itself: Complete knowledge or good moral conduct.

Entry 4. Concept: Reason, akıl; Role in this article: Producing knowledge from knowledge and reconsidering purposes and options; What it does not establish by itself: Truth and warrant of every new explanation.

Entry 5. Concept: Fıtrat; Role in this article: Constitution, possibilities, limits and relational order; What it does not establish by itself: Invariance of every behavior.

Entry 6. Concept: Natural-order ahlak; Role in this article: Given order manifested in formation, functioning and relations; What it does not establish by itself: Human culpability attributed to every natural process.

Entry 7. Concept: Volitional ahlak; Role in this article: Human judgment directed through knowledge, intention and choice; What it does not establish by itself: Goodness of every choice.

### 3.3. Table 3. Different evidential burdens within one episode

Columns: Claim; Appropriate question; Connection that must be examined.

Entry 1. Claim: The person reported fear; Appropriate question: What was said, when and under which expressive conditions?; Connection that must be examined: Report and interpretation of experience.

Entry 2. Claim: The person experienced fear; Appropriate question: What supports this interpretation of experience?; Connection that must be examined: Experience and reality of an external object.

Entry 3. Claim: A threat exists; Appropriate question: What evidence concerns the external event?; Connection that must be examined: Event evidence rather than feeling intensity.

Entry 4. Claim: The person knew; Appropriate question: Which information was accessible or reasonably discoverable?; Connection that must be examined: Existence of a fact and the person's knowledge.

Entry 5. Claim: The action was permissible; Appropriate question: Which norm, options and application conditions apply?; Connection that must be examined: Success and normative appropriateness.

Entry 6. Claim: A specified omission is attributable; Appropriate question: How are knowledge, intention, control and duty established?; Connection that must be examined: Visible movement and responsibility conditions.

### 3.4. Table 4. Varying conditions within the episode

Columns: Variation; Additional condition; Bounded warranted result.

Entry 1. Variation: False alarm; Additional condition: The sound comes from a harmless recording; Bounded warranted result: Fear may be real while the external-threat interpretation is corrected.

Entry 2. Variation: Unnoticed danger; Additional condition: A threat exists without current fear; Bounded warranted result: Threat alone proves neither fear nor indifference.

Entry 3. Variation: Appropriate warning; Additional condition: A safe, proportionate warning and a protective norm are available; Bounded warranted result: Permissibility requires a norm and application facts together.

Entry 4. Variation: Disproportionate response; Additional condition: A real threat is met with unnecessary harm to an unrelated person; Bounded warranted result: Correct recognition does not automatically justify the selected response.

Entry 5. Variation: Inaccessible reporting; Additional condition: The warning route cannot be used by this person; Bounded warranted result: Moving toward the exit is not by itself avoidance of warning.

Entry 6. Variation: Deliberate concealment; Additional condition: An available warning is knowingly withheld despite information and duty; Bounded warranted result: Additional premises can change assessment of the specified omission.

### 3.5. Table 5. Assessment premises with the same visible movement

Columns: Case; k: knowledge; c: control; i: deliberate withholding; n: specified duty; q.

Entry 1. Case: w1; k: knowledge: 1; c: control: 1; i: deliberate withholding: 1; n: specified duty: 1; q: 1.

Entry 2. Case: w2; k: knowledge: 0; c: control: 1; i: deliberate withholding: 0; n: specified duty: 1; q: 0.

Entry 3. Case: w3; k: knowledge: 1; c: control: 0; i: deliberate withholding: 0; n: specified duty: 1; q: 0.

Entry 4. Case: w4; k: knowledge: 1; c: control: 1; i: deliberate withholding: 1; n: specified duty: 0; q: 0.

### 3.6. Table 6. From an outward effect to an ethical assessment

Columns: Question; Required ground; Limit of the conclusion.

Entry 1. Question: What happened to the shared conditions?; Required ground: Relevant evidence about place, period, beings and effects; Limit of the conclusion: A loss alone does not identify every responsible agent.

Entry 2. Question: What conduct is justified now?; Required ground: A defended norm, actual needs, options and proportionality; Limit of the conclusion: A protective decision is not a final verdict on past fault.

Entry 3. Question: What is attributable to this person?; Required ground: Their role, accessible knowledge, intention, control and duty; Limit of the conclusion: The result concerns specified conduct, not total human worth.

Entry 4. Question: Has repair occurred?; Required ground: Evidence of restored access, functioning or living conditions over time; Limit of the conclusion: A promise or administrative mark does not establish restoration.

