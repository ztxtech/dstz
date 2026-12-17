# 16　Hint Models, Epistemic Logic, and Audit

!!! abstract "Chapter Highlights"
    - **Question**: The mapping from a reading to a set of answers depends on device state. How can this conditional mapping be recorded as mass?
    - **Guiding questions**: Under a given device hypothesis, which set of answers does a reading correspond to? Does knowing the system is in the north sector imply knowing the specific station? When a credential from the same origin is treated as two independent pieces of evidence, is audit risk overestimated or underestimated?
    - **Approach**: Record (hypothesis, probability, compatible answer set) triples and sum probabilities for the same answer set; write the epistemic logic as $\operatorname{Bel}(E)=P(K(E))$.
    - **Limits**: State probabilities and compatibility relations must both be recorded separately. Sources are deduplicated by name, so a renamed copy from the same origin is not detected.

**Chapter structure**

```mermaid
mindmap
  root((Hint Models, Epistemic Logic, and Audit))
    16.1 Hint models
      Hypotheses with compatibility relations
      Sum probabilities by answer set
    16.2 Epistemic logic
      Know A or B
      Know which one
    16.3 Audit risk
      Multiply independent full-set masses
      Count a copy only once
    Boundaries and costs
      Registration is an additional assumption
      Deduplicate only when names match
```

### Review of Previous Material

Unit 1 mapped each record to a candidate set through a multivalued mapping $\Gamma$, summed the probabilities of records mapping to the same set to obtain mass $m(B)=P\{s:\Gamma(s)=B\}$, added masses lying wholly inside an event for the lower bound, and added masses intersecting the event for the upper bound. The rain record was thus read as 0.42 and 0.82. Unit 4 multiplied two reports pairwise and grouped them by intersection, dividing non-empty terms by $1-K$. Unit 15 wrote observations from two machines as four equally likely values of the same latent random number $U\in\{1,2,3,4\}$; after observing A it retained only compatible values 1, 2, and 3 and normalized them equally, giving $\operatorname{Bel}(\{new\})=2/3$ and $\operatorname{Pl}(\{new\})=1$.

These calculations all treated readings directly as labels: whichever set was read received the mass, and the mapping from readings to answer sets was given in advance. Unit 15 assumed the reading directly identified the true destination. When a reading passes through a device, the same reading may correspond to different answer sets depending on whether the device is working or stuck, and the probability of the stuck case had nowhere to sit in the table. Previous Bel and Pl merely accumulated mass without asking how many credentials supplied it. This chapter first records device states and compatibility relations in a hint model, then addresses source duplication in audit.

### Limitations of Previous Material

- **Readings treated as evidence**: In Units 1 through 15, mass was recorded on whichever set a label pointed to (the multivalued mapping of Unit 1 and pairwise intersection of Unit 4), and the correspondence between readings and states was taken as known.
- **The 0.2 has nowhere to go**: When “north sector” is read, the probabilities of working and stuck states are 0.8 and 0.2. Recording the reading directly as mass 1 on $\{A,B\}$ raises $\operatorname{Bel}(\text{north sector})$ from 0.8 to 1, leaving no separate place for the 0.2 stuck mass.
- **Two kinds of knowing are conflated**: When 0.8 is recorded on $\{A,B\}$, $\operatorname{Bel}(\{A,B\})=0.8$ while $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$. If 0.8 is subdivided into 0.4 for A and 0.4 for B, then $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$ while $\operatorname{Bel}(\{A,B\})$ remains 0.8. Looking only at $\operatorname{Bel}(\{A,B\})$ cannot distinguish these two registrations; $K(E)$ is needed to separate “can determine it is within $\{A,B\}$” from “can determine which one it is.”
- **Origin is not queried**: Bel and Pl merely accumulate mass. If two credentials share an origin, multiplying the same 0.2 twice lowers risk from 0.2 to 0.04 without justification.

### Insights from This Unit

- **Registration**: A hint model (16.1) writes a piece of evidence as a set of hypotheses with probabilities, each paired with a compatibility relation $\Gamma$ mapping to allowed answer sets.
- **Mass comes from summing**: Mass is no longer the primitive registered quantity but the sum of hypothesis probabilities corresponding to the same answer set. Working state 0.8 maps to $\{A,B\}$ and stuck state 0.2 maps to $\{A,B,C\}$. The reading first determines which states are registered; after registration, mass is aggregated by compatible answer set rather than treating the set corresponding to the reading directly as the focal element.
- **Reading**: $K(E)=\{s:\Gamma(s)\subseteq E\}$ is the set of hypotheses under which $E$ can be determined, so $\operatorname{Bel}(E)=P(K(E))$. Since $\Gamma(\text{working})=\{A,B\}$ is contained in the north sector, $\operatorname{Bel}(\text{north sector})=0.8$; because it is contained in neither $\{A\}$ nor $\{B\}$, $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$.
- **Subdividing during registration**: Section 16.2 assigns all 0.8 of the north sector to A, raising `bel(a)` from 0 to 0.8; the entire increase comes from the extra assumption introduced during registration.
- **Audit**: Look only at mass origin, not at $\Gamma$. Two independent credentials each leave 0.2 to the full set, so the part still compatible after intersection is $0.2\times0.2=0.04$. A copy overlaps in origin and is counted only once, leaving the indicator at 0.2 (16.3).

!!! important "Core Formula"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### Boundaries and Costs

- **Registration burden**: Computing 0.8 requires both the proportion of each state and which answers each state allows; state probabilities alone are insufficient (16.1).
- **Every registration is an assumption**: If the north sector's 0.8 is instead forced onto individual stations, $\operatorname{Bel}(\text{north sector})$ remains 0.8 under both registrations, but $\operatorname{Bel}(A)$ changes from 0 to 0.8 (16.2).
- **Origin**: Deduplication in 16.3 is by source name; identical names are treated as one source. Credentials from the same origin under different names—for example, an inventory sheet copied from a receipt—still require manual tracing.
- **Scale**: As devices are added one by one, states and answer sets combine, and focal elements grow rapidly with the number of variables. The next chapter compresses this growth with hierarchical hypotheses.

!!! warning "Common Pitfall"
    Treating the reading “north sector” directly as station evidence amounts to assuming the device is working first; $\operatorname{Bel}(\text{north sector})$ rises from 0.8 to 1. The 0.2 stuck mass must have a place in the table.
## 16.1　Deriving Station-Set Mass from Device States {#_1}

The two device states each yield an answer set. Next, decide how much mass each compatibility relation occupies and which set finally receives the mass. Kohlas and Monney's hint model describes evidence using a set of hypotheses with probabilities and compatibility relations. Here, the working state leaves only A and B, while the stuck state allows all three stations. Summing state probabilities corresponding to the same answer set gives the basic belief assignment. [Anthology Chapter 26](https://doi.org/10.1007/978-3-540-44792-4_26)

[![A working scanner permits A or B. A stuck scanner also permits C.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　Knowing A or B: Does It Imply Knowing Which One {#knowledge}

The 0.8 mass on $\{A,B\}$ cannot by itself show whether A or B is determined; we must convert mass back into states to see. Let $\Gamma(s)$ be the set of answers allowed by state $s$. In this finite model, $K(E)=\{s:\Gamma(s)\subseteq E\}$ is the set of all states under which event $E$ can be determined to hold, and thus $\operatorname{Bel}(E)=P(K(E))$. In the working state, $\{A,B\}$ lies wholly in the north sector, yet it is contained neither in the singleton $\{A\}$ nor in $\{B\}$. The stuck state also allows C, so neither state can determine a specific station. [Anthology Chapter 17](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

Thus the probability of states that determine “in the north sector” is 0.8, while the probability of states that determine “at A” or “at B” is 0 under either registration. If registration merely forces “north sector” to be subdivided onto a single station—for example, assigning all 0.8 of the north sector to A while retaining 0.2 on the full set—then recomputing `bel(a, report)` raises it from 0 to 0.8. Alternatively, splitting 0.8 into 0.4 each for A and B raises both `bel(a)` and `bel(b)` to 0.4; this change likewise comes from the extra subdivision assumption introduced during registration. [Anthology Chapter 6](https://doi.org/10.1007/978-3-540-44792-4_6) · [Chapter 13](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　Audit Risk with Two Credentials {#audit}

Bel and Pl accumulate only mass and do not ask how many documents supplied it. If two credentials share an origin, merging multiplies the same 0.2 twice and actually lowers risk. To check “goods have been received into storage,” this example uses $\operatorname{Pl}(\text{not received})$ to measure audit risk, that is, the total mass still compatible with not received. A receipt assigns 0.8 to “received” and leaves the remaining 0.2 to the full set. The second credential may be a copy of the receipt or an independently obtained physical inventory sheet that gives the same mass allocation. The code deduplicates by source name.

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

For any credential whose focal elements include “received,” intersection excludes “not received.” For two independent credentials, both take the full-set mass to $0.2\times0.2=0.04$, giving the post-merge risk indicator. A copy counts only once, so the risk indicator remains 0.2. In neither case does any focal element individually support “not received,” so its Bel is 0 in both. If an inventory clerk copied the receipt, even with a different form number, it should still be traced to the same source. This example examines one assertion; for control procedures shared across multiple accounts, continue with [Chapter 16 on reasoning systems](https://doi.org/10.1007/978-3-540-44792-4_16), [Chapter 23 on audit risk](https://doi.org/10.1007/978-3-540-44792-4_23), and the [delivery experiment with uncertain sources](lab.md#uncertain-source).

The remaining issue is scale: two states and three stations yield only two focal elements in this example. As devices are added one by one, states and answer sets combine, and focal elements grow rapidly with the number of variables. The next chapter compresses that growth with hierarchical hypotheses.

## 16.4　Related Resources {#resources}

[BFTA 2025 Lecture 1](https://www.bfasociety.org/BFTA2025/index.html#programme) introduces belief functions. List the possible answers for each device state as a set, then use the definitions in the lecture notes to compute support.

## 16.5　References {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[Next unit　Hierarchical Hypotheses and Sparse Combination](hierarchy.md) · [Learning Path](index.md)
