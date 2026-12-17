# 15 Inferring parameters from samples

!!! abstract "Key points of this chapter"
    - **Question**: When parameters are unknown and only one observation is available, how can support be expressed without introducing a separate prior?
    - **Motivation**: Under which random draws does a machine produce the observed outcome? Which machines are compatible with the same observation? Without a prior, how should weights be assigned among these compatible possibilities?
    - **Approach**: Represent the mechanism as a map from a latent random variable $U$ to observations, retain only the values of $U$ compatible with the observation, renormalize them equally, and aggregate into sets of parameters.
    - **Limits**: Equal likelihood is still a modeling input; the output is a mass over parameter sets and becomes an interval when read for a single parameter; another layer still separates readings from states.

**Structure of this chapter**

```mermaid
mindmap
  root((Inferring Parameters from Samples))
    15.1 Compatible parameter sets
      Filter rows by compatibility
      Difference between Bel and Pl
    15.2 Change the generative mechanism
      Mutually exclusive versus independent random draws
      Three different sets of masses
    15.3 Add a prior
      The prior determines the posterior
    Boundaries and costs
      Uniformity is an assumption
      The mechanism is also an input
      The readout is idealized
```

### Review of earlier chapters

Unit 1 sums the masses of focal elements contained entirely in an event to obtain the lower bound $\operatorname{Bel}(A)$, and sums the masses of focal elements intersecting the event to obtain the upper bound $\operatorname{Pl}(A)$, so the rainfall record reads as 0.42 and 0.82. Unit 4 combines two mass tables by intersection, where $K$ is the mass whose intersection is empty and nonempty terms are divided by $1-K$. Unit 7 constructs a table from conditional observation probabilities $p_x$ alone using the product $m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x)$; inputs 1, 0.6, and 0.2 give a likelihood of 0.68 for $\{b,c\}$. Unit 10 computes support $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ from prototype positions $v_i$, maximum support $\alpha_i$, and decay strength $\gamma_i$ by distance, leaving the difference to the full set. Unit 14 solves the combined table for the weight each simple support factor leaves on the full set, obtaining only a point value.

These steps all begin from a definite mass table: the table is either written in advance or computed from a given mechanism, rule, or parameters, and the sample determines only the numbers in the table. When only a likelihood is available, the likelihood gives the probability of observing the data under each candidate parameter; it does not say which parameters could produce that observation from the same random draw, nor does it give a rule for distributing weight over parameter sets after the observation. The product model in Unit 7 is only one such generative convention. This chapter asks how, without introducing a separate prior, to construct a mass over parameter sets from one observation and read off lower and upper bounds.

### Limitations before this unit

- **Only operations within a table**: The operations in Units 1–14 all begin from a determined mass table; the table is computed from reports, rules, samples, or given parameters (Unit 7 constructs it from likelihoods and counts, and Unit 10 from distances). Unknown parameters are the new problem in this chapter.
- **Unknown parameters**: In parameter inference, even whether the machine operating today is old or new is unknown. The old machine sends a parcel to A with probability 0.25 and the new machine with probability 0.75; only one machine operates today, and the observation is that the first parcel went to A.
- **The prior determines the answer**: With priors 0.8 for the old machine and 0.2 for the new machine, the new machine’s posterior is $3/7$; with equal priors for the two machines, the same observation gives $3/4$. The extra information is not in the observation.
- **Missing mapping**: A likelihood alone does not determine a unique mass table. Section 15.2 passes the same likelihood through three generative mechanisms to obtain three distinct sets of masses; the choice of mechanism is not contained in the likelihood.

### Insight of this unit

- **Record the mechanism**: Let the latent random variable $U$ take four equally likely values, and let the mechanism specify which site each of the two machines sends the parcel to under each $U$. After observing A, list for each $U$ the set of parameters that can produce A under that $U$. The set in each row is that $U$’s compatibility set, and nonempty rows are aggregated by weight into masses.
- **Assign mass by compatibility set**: When $U=4$, both machines send to B, so that row is excluded. The other three values were originally equally likely; conditioned on the compatibility set being nonempty, each value has weight $(1/4)/(3/4)=1/3$.
- **Two inputs**: The equal-likelihood assumption built into the mechanism and the filtering provided by the observation. Filtering only removes incompatible rows; the remaining weights are renormalized by the equal-likelihood assumption.
- **Readout**: Draws 2 and 3 allow only the new machine, so $\operatorname{Bel}(\{新\})=2/3$; all three draws allow the new machine, so $\operatorname{Pl}(\{新\})=1$. Their difference is the mass of the parameter set that remains undetermined, here equal to $m(\{旧,新\})=1/3$.
- **Change the mechanism**: The shared-$U$ model in 15.1, the mutually exclusive model in 15.2, and the independent-random-numbers model all preserve the per-machine likelihoods 0.25 and 0.75, yet produce three different sets of masses. In the independent model, among 16 equally likely pairs, the 3 pairs in which both machines send to B are excluded, and the masses of the three nonempty sets $\{旧\}$, $\{新\}$, and $\{旧,新\}$ are $1/13$, $9/13$, and $3/13$, respectively.

!!! important "Key conclusion"
    Retain only the latent random values compatible with the observation, renormalize them equally, and aggregate into parameter sets: $\operatorname{Bel}(\{新\})=2/3$, $\operatorname{Pl}(\{新\})=1$; changing the mechanism gives three different sets of masses for the same likelihood.

### Limits and costs

- **Uniformity is an assumption**: That $U$ takes four equally likely values is an input outside the observation, just like a prior. Changing the relative weights among the remaining compatible rows leaves compatibility sets unchanged; for example, $\operatorname{Bel}(\{新\})$ and $\operatorname{Pl}(\{旧\})$ change, while $\operatorname{Bel}(\{旧\})=0$ and $\operatorname{Pl}(\{新\})=1$ do not.
- **The mechanism is also an input**: The three mechanisms in 15.1–15.2 all use equally likely atoms and differ only in their joint structure, yet give three sets of masses. What is omitted is the prior step, not the mechanism step.
- **Inside and outside the interval**: With a prior added in 15.3, the new machine’s posterior $3/7$ falls outside $[\operatorname{Bel}(\{新\}),\operatorname{Pl}(\{新\})]=[2/3,1]$ from 15.1, whereas $3/4$ under equal priors falls inside the interval. Multiplying the prior by the observation is only for comparison; the construction in this chapter itself contains no prior.
- **Idealized readings**: This chapter assumes that the reading is the true destination. Actual readings pass through instruments; a display may freeze or repeat only the previous value. That leads into Unit 16.

!!! warning "Common pitfalls"
    The same likelihood gives three sets of masses under the three mechanisms in 15.1–15.2; if the mechanism cannot be specified, there is no unique answer. Equally likely atoms are likewise an input that has not been omitted.
## 15.1	Inferring compatible machines from an observation {#_1}

To answer this question, replace “how much support” with a form that can be checked line by line: which parameter values can produce the observation already seen from the same random draw? Use one uniform random number $U\in\{1,2,3,4\}$ to describe the possible outputs of the two machines. The old machine sends to A only when $U=1$, while the new machine sends to A when $U=1,2,3$. After observing A, list, for each value of $U$, which machines can produce that observation.

| Draw | Old machine | New machine | Parameters compatible with the observation |
| --- | --- | --- | --- |
| 1 | A | A | old, new |
| 2, 3 | B | A | new |
| 4 | B | B | empty set |

[![Draw 1 allows both machines, draws 2 and 3 allow only the new machine, and draw 4 is incompatible with A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

When $U=4$, both machines send to B, so this row is excluded. The remaining three values were originally equally likely; conditioned on the compatibility set being nonempty, each value has weight $(1/4)/(3/4)=1/3$. Draws 2 and 3 allow only the new machine, so $\operatorname{Bel}(\{新\})=2/3$. All three draws allow the new machine, so $\operatorname{Pl}(\{新\})=1$. [Chapter 2](https://doi.org/10.1007/978-3-540-44792-4_2), [Chapter 10](https://doi.org/10.1007/978-3-540-44792-4_10), and [Chapter 30](https://doi.org/10.1007/978-3-540-44792-4_30) of the selected readings discuss inferring parameters from samples.

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2	The same likelihood with a different generative mechanism {#coupling}

The values of Bel and Pl above both follow from the convention that a single random number governs both machines. Sharing $U$ is only a coupling that places the two per-machine likelihoods under the same sampling scheme. Because only one machine operates today, this joint structure itself has no observational meaning, and changing it changes the masses. If the old machine instead sends to A only when draw 4 occurs, then after observing A each draw corresponds to only one machine. Now consider a model in which the two machines use independent random numbers. Among the 16 equally likely pairs, the number in which only the old machine sends to A is $1\times1=1$ (the 1 value for which the old machine sends to A times the 1 value for which the new machine does not send to A); the number in which only the new machine sends to A is $3\times3=9$ (the 3 values for which the old machine does not send to A times the 3 values for which the new machine sends to A); and the number in which both machines send to A is $1\times3=3$. After excluding the 3 pairs in which both machines send to B, the masses of the three nonempty sets are $1/13$, $9/13$, and $3/13$, respectively. `generalized_bayes` uses this independent-selection model.

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

Across the three models, the probabilities that the old and new machines send to A remain 0.25 and 0.75. The probability that both machines satisfy the observation, however, changes with the joint distribution of the latent outputs: it is $1/4$ when $U$ is shared (nested events), 0 when the machines are mutually exclusive, and $3/16$ when they are independent. The third number in each row above is the probability that both machines satisfy the observation divided by the probability that at least one does. [Generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3	Adding a prior and examining a second parcel {#_2}

The construction above deliberately avoids a prior, so it can express only the range permitted by the observation itself. To compare it with a posterior, first add the prior. The startup log gives prior probabilities of 0.8 for the old machine and 0.2 for the new machine. Every focal element of the prior is a singleton. Intersecting such a singleton with an observation focal element retains the singleton only when the observation focal element contains that machine, so before normalization each singleton’s mass equals its prior probability multiplied by its Pl. In the shared-$U$ model of 15.1, the Pl values of the old and new machines are $1/3$ and 1, exactly their respective likelihoods divided by the common compatibility probability $3/4$. This common factor cancels during normalization, giving the new machine the posterior probability

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

If the prior assigns half to each machine, replacing the likelihoods in the formula with Pl (the common factor cancels), the same expression gives $0.5\times1/(0.5\times1+0.5\times1/3)=3/4$.

If both parcels are handled by the same machine and, given the machine, the two draws are independent, then the second parcel also going to A changes the posterior odds of the new machine versus the old machine from $3:4$ to $9:4$. The new machine’s posterior probability rises to $9/13$.

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**Exercise.** If the second parcel went to B, which draws in the first table are compatible with that observation? Draws 2 and 3 allow only the old machine, and draw 4 allows both machines, so the second piece of evidence assigns $2/3$ to the old machine and $1/3$ to the full set. Both machines have probability $3/16$ of producing A first and then B, so the posterior should return to the prior.

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

If the question changes to “where will the next parcel go?”, the candidate answers become sites. Compare [count prediction](possibility.md) with [the implementation from samples to masses](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes), and check which kind of object forms the keys of the output.

What remains unanswered is the observation side. Here the default assumption is that the reading is the true destination; actual readings pass through instruments, and a display may freeze or repeat only the previous value. Another layer lies between readings and states, which leads into the next chapter.

## 15.4	Related resources {#resources}

[BFTA 2025 Lecture 5 · Statistical inference and belief functions](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Using the two-machine example from this chapter, write down the set of parameters that may still be possible after conditioning on the observation.

## 15.5	References {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Next unit — Hint models, epistemic logic, and auditing](hints.md) · [Learning path](index.md)
