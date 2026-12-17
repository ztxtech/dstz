# 8　Multi-Attribute Evaluation and Belief Rule Bases (BRB)

!!! abstract "Chapter Highlights"
    - **Question**: The same evaluation is given by several attributes, each with its own preference weight and data reliability; can both kinds of coefficients enter the same result table?
    - **Guiding questions**: In 8.1, the remainder after reliability discounting is transferred to the full set; if the ER rule of 8.2 is used instead, where do reliability and weight each appear?
    - **Approach**: Reliability discounts the proper subsets of a single source (8.1), while weights enter the ER rule only when aggregating across attributes (8.2).
    - **Limits**: Rule weights, attribute weights, and reliability coefficients are given externally in the worked examples, and 8.3.3 separately fits the consequents from order ratings (the original paper allows adjusting them from data under constraints); when attributes are chained, the focal-element combinations that the joint mass table must enumerate grow exponentially with the number of variables.

**Chapter structure**

```mermaid
mindmap
  root((Multi-Attribute Evaluation and Belief Rule Bases))
    8.1 Reliability discounting
      Proper subsets scaled by r
      Reduced part goes to the full set
      Conflict and full-set mass
    8.2 ER rule
      Weighted support v
      Fully reliable special case
    8.3 Belief rule base
      Activation weight
      Consequent and weight remainder
      Training and rule addition/deletion
    Limits
      Parameters given externally or learned
      Attribute chaining left to the next unit
```

The worked example of this chapter is shown in the table below:

| Source | Good | Fair | Weight $w$ | Reliability $r$ |
| --- | ---: | ---: | ---: | ---: |
| Speed | 0.8 | 0.2 | 0.6 | 0.8 |
| Service | 0.3 | 0.7 | 0.4 | 0.5 |

### Review of Previous Material

The operations of Units 1 through 7 all act on a focal-element table and do not yet have a row structure between attributes. When querying an event $A$, summing the masses of focal elements that fall entirely within $A$ gives $\operatorname{Bel}(A)$, while summing the masses of focal elements that intersect $A$ gives $\operatorname{Pl}(A)$ (Unit 1); Unit 4 pairs two tables by intersection and multiplies their masses, recording the empty-intersection part as $K$ and dividing the remaining terms by $1-K$; Unit 5 discounts a single source by reliability $r$, multiplying the masses of proper subsets by $r$ and transferring the reduced part to the full set—for example, 0.6 and 0.4 are discounted at $r=0.8$ to 0.48 and 0.52 (here 0.4 is already full-set mass, which becomes $0.4\times0.8+(1-0.8)=0.52$). Unit 7, in turn, traces where a table comes from: it builds a mass table from a singleton contour, likelihoods, fuzzy descriptions, or sample counts.

None of these operations creates structure between attributes; they only change the weights or mass distribution inside the focal-element table. The conjunction of Unit 4 is symmetric in the two reports, and the discounting of Unit 5 changes only the focal-element masses inside one source; neither produces weights between attributes, nor distinguishes data reliability from attribute importance. When attributes supply components of a preference and each attribute has its own reliability, it has not previously been defined whether to discount reliability into each row before combining, or to aggregate directly from raw support, weights, and reliability remainders in one pass.

### Limitations of Previous Material

- **Only a focal-element table**: The operations of Units 1 through 6 unfold on a focal-element table (Unit 4 merges two reports, Unit 5 handles sources), Unit 7 builds it from a contour, and this chapter expands it into several rows, one per attribute.
- **Neither operation produces weights**: Neither the conjunction of Unit 4 nor the discounting of Unit 5 produces weights, and neither distinguishes data trustworthiness from attribute importance.
- **The same numerical value**: The speed rating 0.8 and the reliability 0.8 share the same value; weight 0.6 times grade support 0.8 gives 0.48, and mass 0.6 times reliability 0.8 also gives 0.48, so the product alone cannot tell which was multiplied, yet the two have different meanings and act at different steps.
- **Conjunction is symmetric**: In the ER special case on this page, attribute weights cannot be written directly into conjunction; they enter only the linear coefficients and products of 8.2.

### Insights from This Unit

- **Two routes**: 8.1 is Shafer discounting followed by Dempster's combination and uses only reliability; the ER formulas of 8.2 use the raw $p$, weights $w$, and $(1-r)$ directly, do not use the output of 8.1, and place weight and reliability at different positions in the same step.
- **8.1 uses only reliability**: Multiply the masses of each proper subset by $r$ and transfer the reduced part to the full set; then apply Dempster's combination to the two discounted tables, so conflict and full-set mass are determined jointly by the two steps.
- **Weights enter in 8.2**: The weighted support is $v_{ji}=w_i p_{ji}$; the first two terms correspond to one side's reliability remainder times the other side's support for that grade, and the third term corresponds to both sides jointly pointing to the same grade.
- **Checking the ER special case**: When both reports are fully reliable, the first two terms vanish, and the “good” value $0.24/(0.24+0.14)\approx0.6316$ equals the normalized conjunction of the original singleton masses.
- **Consequents are stored separately**: A single rule can support several conclusions at once, and the undecided part need not be forced into a singleton.

!!! important "Key Formulas"
    $$t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2},\qquad p_j=\frac{t_j}{\sum_k t_k}$$

    The scope of application is given in 8.2: two independent pieces of evidence, each piece's focal elements contain only a single grade (no composite sets), the same piece may support several grades at once with row supports summing to 1, and $0\le w_i\le1$, $0\le r_i\le1$, $\sum_k t_k>0$.

### Boundaries and Costs

- **Parameters given externally**: Section 8.3.3 on this page fits only the consequents (the original paper also allows adjusting rule weights and attribute weights under constraints); when the “good” beliefs of the fast and slow rules are taken as 0.7 and 0.2 (consequent vectors $(0.3,0.7)$ and $(0.8,0.2)$, respectively), the mean squared error (MSE) is 0.006667 and the sum of squared errors is 0.02; weights and discount coefficients remain externally given in the worked example.
- **Hundreds or even thousands of rules**: It is difficult to determine each rule's consequent beliefs, rule weight, and attribute weights entirely by subjective judgment (Yang et al. 2007).
- **Scope of the special case**: The formulas of 8.2 require each piece of evidence's focal elements to contain only a single grade (no composite sets) and each row's supports to sum to 1; when a report gives only half, or composite focal elements appear, one must return to the general formulas and enumerate focal-element intersections.
- **Different output spaces**: The discounted combination of 8.1 includes a full-set entry, with three columns $(0.5931,0.2739,0.1330)$; the ER special case of 8.2 gives only $(0.6825,0.3175)$. Scaling the first two columns of 8.1 to sum to 1 gives $(0.6840,0.3160)$, which is not equal to the ER result, and forcing the scaling also erases the full-set entry. The difference is not only in the output space: ER normalizes weights and reliability separately and writes them into the same step, which is not the same formula as Shafer discounting in 8.1, so the two routes cannot be obtained from each other by scaling.
- **Adding and deleting rules**: After adding a copy of the fast order, “good” rises from 0.4370 to 0.5413; the difficulty of chaining attributes is left to Unit 9.

!!! warning "Common Pitfall"
    Mixing weight, grade support, and reliability into a single coefficient loses identifiability: weight 0.6 times grade support 0.8 and mass 0.6 times reliability 0.8 both give 0.48, so the product alone cannot tell whether 0.8 is the grade support or the reliability.

## 8.1　Discount Reliability First {#_1}

Settle the reliability column first, because discounting proceeds focal element by focal element, which acts on different objects from attribute weights. Reliability discounting multiplies the masses of the proper subsets by $r$ and transfers the reduced mass to the full set, expressing that this part of the support cannot distinguish grades. In the order “good, fair, full set,” the speed report after discounting is $(0.64,0.16,0.20)$ and the service report is $(0.15,0.35,0.50)$. Assume the two reports can serve as independent pieces of evidence on the same rating, and combine them with Dempster's rule.

[![Reliability discounting leaves 0.20 uncommitted for speed and 0.50 for service.](../../assets/discount.png){ .lesson-figure }](../../assets/discount.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import shafer_discounting
>>> good, fair, all_grades = (Element(s) for s in ({"好"}, {"一般"}, {"好", "一般"}))
>>> speed = Evidence({good: 0.8, fair: 0.2})
>>> service = Evidence({good: 0.3, fair: 0.7})
>>> first = shafer_discounting(speed, 0.8)
>>> second = shafer_discounting(service, 0.5)
>>> [round(first[key], 2) for key in (good, fair, all_grades)]
[0.64, 0.16, 0.2]
>>> round(ds_rule(first, second)[all_grades], 4)
0.133

```

Conflict arises when the two reports support opposite grades, with mass $K=0.64\times0.35+0.16\times0.15=0.248$. Only when both sides retain the full set is the intersection the full set. Hence, after normalization, the full-set mass is $0.20\times0.50/(1-K)\approx0.1330$. This step uses only reliability; the next section introduces attribute weights.

## 8.2　Hand-Calculating the ER Rule of Yang and Xu {#yang-xu-er}

The 0.133 computed in the previous section is independent of the two weights; the 0.6 and 0.4 in the table come into play only between attributes. The ER rule describes exactly this effect and writes the reliability remainder as coefficients $(1-r_i)$. Take the special case in the 2013 paper of two independent pieces of evidence where each piece's focal elements contain only a single grade (no composite sets) and each row's supports sum to 1. ER is short for evidential reasoning. Let $p_{ji}$ denote the support that report $i$ gives to grade $j$, and let the weighted support be $v_{ji}=w_i p_{ji}$. In this special case, the product of both sides pointing to the same grade and the two contributions when only one side is retained form the unnormalized score.

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

Take “good” as an example: the weighted supports given by speed and service are 0.48 and 0.12, respectively. Substitution yields $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$. For “fair,” the weighted supports are 0.12 and 0.28, giving a score of $0.5\times0.12+0.2\times0.28+0.12\times0.28=0.1496$. After obtaining these two scores by Equation (40) of Corollary 3 in the original paper, divide by the total score 0.4712 according to Equation (29). The common scale factor shared by the grades cancels in the division. [Yang and Xu 2013, two-source ER rule](https://doi.org/10.1016/j.artint.2013.09.003)

```pycon
>>> left = [0.6 * p for p in (0.8, 0.2)]
>>> right = [0.4 * p for p in (0.3, 0.7)]
>>> scores = [(1 - 0.5) * x + (1 - 0.8) * y + x * y for x, y in zip(left, right)]
>>> [round(score, 4) for score in scores]
[0.3216, 0.1496]
>>> [round(score / sum(scores), 4) for score in scores]
[0.6825, 0.3175]

```

This ER special case assigns final support only to the evaluation grades. The discounted combination in the previous step also outputs the full set, so the two have different output spaces. If a report itself has an entry “good or fair,” one must enumerate focal-element intersections in the general formulas and distinguish the part with no evaluation given from the reliability remainder. Forcing the first two columns to sum to 1 erases this information.

**Variant.** Make both reports fully reliable while keeping the weights positive. The first two terms in the formula become zero, and the common product of weights cancels in numerator and denominator. The result for “good” is $0.24/(0.24+0.14)\approx0.6316$. This happens to equal the normalized conjunction of the two original singleton masses. If the sum of the two sides' scores for every grade is zero (for example, both are fully reliable and their supported grades do not intersect), the denominator is also zero.

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

## 8.3　How a Belief Rule Base Produces an Evaluation {#brb}

The formulas of 8.2 require each piece of evidence's focal elements to contain only a single grade and each row's supports to sum to 1 (no composite sets); when a report gives only half, or composite focal elements appear, one must go back to the general formulas to enumerate focal-element intersections. A belief rule base (BRB) writes such aggregation as a rule table, stores the consequents separately, and allows a single rule to support several conclusions at once. For example, when an expert considers delivery fast, the belief that the evaluation is “good” is 0.8 and the belief that it is “fair” is 0.2. Putting such rules together, one can input a concrete speed record and use RIMER to infer the final evaluation. First look at these two rules.

| Rule antecedent | Rule weight | Consequent: good | Consequent: fair |
| --- | ---: | ---: | ---: |
| Fast | 1 | 0.8 | 0.2 |
| Slow | 0.5 | 0.1 | 0.9 |

Convert speed into a score from 0 to 100, where higher is faster. Take 0 and 100 as the reference values for slow and fast. A score of 60 falls between them, and linear interpolation gives slow 0.4 and fast 0.6. Note that the reference values are supplied in ascending order, while the rule table puts fast in the first row.

```pycon
>>> from dstz.evpiece import reference_matching, rule_activation, brb_inference
>>> slow, fast = reference_matching(60, [0, 100]).tolist()
>>> matches = [[fast], [slow]]
>>> matches
[[0.6], [0.4]]

```

### 8.3.1　How Two Rules Share the Activation Weights {#activation}

Fix a single antecedent “speed,” and let the two rules correspond to fast and slow. The input matching degrees are 0.6 and 0.4, and the rule weights are 1 and 0.5. With a single attribute and relative attribute weight 1, divide each product by the sum of the products to obtain the activation weights.

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

The strengths of the two rules are $1\times0.6=0.6$ and $0.5\times0.4=0.2$, respectively. The first rule's activation weight is $0.6/0.8=0.75$, so the mass it assigns to “good” is $0.75\times0.8=0.6$. If the matching degrees of both rules are zero at the same time, a rule covering this input must be added; direct division would encounter a zero denominator.

If each rule requires several conditions to hold simultaneously, raise each antecedent matching degree $\alpha_{ki}$ of rule $k$ to the normalized exponent $\delta_i/\max_j\delta_j$, then multiply by the rule weight $\theta_k$. First compute the relative strength $s_k$, then normalize by the sum of strengths over all rules. [Yang et al. 2006, RIMER](https://doi.org/10.1109/TSMCA.2005.851270) · [Yang et al. 2007, Equation (5)](https://doi.org/10.1109/TSMCA.2007.897606)

$$
s_k=\theta_k\prod_{i:\,\delta_i>0} \alpha_{ki}^{\delta_i/\max_j \delta_j},\qquad
w_k=\frac{s_k}{\sum_l s_l}.
$$

Here the range of $\delta_i/\max_j\delta_j$ is computed over the antecedent attributes used by that rule; DSTZ uses shared attribute weights, so all rules share the same set of $\delta_i$.

Attribute weights must be nonnegative, with at least one positive. Zero-weight attributes do not enter the product, so a rule may still activate even if that attribute's matching degree is zero. If any positive-weight attribute has a matching degree of zero, the entire rule's strength is zero. Normalization also requires at least one rule to have positive strength.

```pycon
>>> rule_activation(matches, rule_weights=weights).round(4).tolist()
[0.75, 0.25]
>>> beliefs = [[0.8, 0.2], [0.1, 0.9]]
>>> result = brb_inference(matches, beliefs, rule_weights=weights)
>>> result.round(4).tolist()
[0.6994, 0.3006, 0.0]

```

Why did “good” receive 0.6994? The masses that the two rules assign to “good,” “fair,” and weight remainder are $(0.6,0.15,0.25)$ and $(0.025,0.225,0.75)$, respectively. When both rules support “good,” or one supports “good” while the other retains only the weight remainder, the intersection is “good.” Adding these three terms gives 0.47125. Likewise, “fair” gets 0.2025. Both rules have complete consequents, so the uncommitted mass is zero. Normalization excludes conflict and the part retained by both sides because of weights, giving the denominator $0.47125+0.2025=0.67375$.

```pycon
>>> good_mass = 0.6 * 0.025 + 0.6 * 0.75 + 0.25 * 0.025
>>> fair_mass = 0.15 * 0.225 + 0.15 * 0.75 + 0.25 * 0.225
>>> round(good_mass / (good_mass + fair_mass), 4)
0.6994

```

### 8.3.2　The Consequent Is Only Half Written: Where Did the Rest of the Support Go? {#incomplete}

Change speed to 50 points and make the two rules equally weighted. The first rule gives only 0.5 to “good,” leaving half undecided. The second rule fully supports “fair.” Here one must distinguish two quantities that remain on the full set.

| Rule | Good | Fair | Consequent undecided | Retained by weight |
| --- | ---: | ---: | ---: | ---: |
| Fast | 0.25 | 0 | 0.25 | 0.5 |
| Slow | 0 | 0.5 | 0 | 0.5 |

The mass with empty intersection is $0.25\times0.5=0.125$, and the mass retained by both rules because of weights is $0.5^2=0.25$. After removing these two terms, the denominator is 0.625. The product of the first rule's undecided mass and the second rule's weight remainder leaves $0.25\times0.5=0.125$ still unable to determine a grade. Hence the last entry of the returned vector is $0.125/0.625=0.2$.

```pycon
>>> uncertain = brb_inference([[0.5], [0.5]], [[0.5, 0], [0, 1]])
>>> uncertain.round(4).tolist()
[0.2, 0.6, 0.2]

```

**Exercise.** Add another antecedent, “service responds promptly,” and require it to hold in both rules. Set its matching degree to 1 and its attribute weight to twice that of speed. Change the fast and slow matching degrees of speed to 0.2 and 0.8, and make the two rules equally weighted. The service matching degree is 1, contributing equally to the strengths of both rules. The exponent for speed is 0.5: without attribute weights the fast-to-slow ratio is 1 to 4, and after weighting it becomes 1 to 2 (the ratio is $\sqrt{0.2}/\sqrt{0.8}=1/2$). When computing the final evaluation, restore the complete consequents `beliefs` from 8.3.1.

```pycon
>>> two_inputs = [[0.2, 1.0], [0.8, 1.0]]
>>> rule_activation(two_inputs, attribute_weights=[1, 2]).round(4).tolist()
[0.3333, 0.6667]
>>> brb_inference(two_inputs, beliefs, attribute_weights=[1, 2]).round(4).tolist()
[0.2464, 0.7536, 0.0]

```

### 8.3.3　Recovering Consequents from Order Ratings {#training}

We have actual ratings for three orders. Two fast orders received 0.6 and 0.8, and one slow order received 0.2. Take the utilities of “fair” and “good” as 0 and 1, respectively, write the consequent as $[1-p,p]$, and the predicted rating is then $p$. When each order activates only one rule, the two rules can be fitted separately.

The sum of squared errors for the fast orders is $(p-0.6)^2+(p-0.8)^2=2(p-0.7)^2+0.02$, which is minimized at $p=0.7$. The slow order has only one observation, so its optimal value is 0.2. Verify these two consequents with forward inference; note that the grade order here is “fair, good.”

```pycon
>>> from statistics import mean
>>> scores = [0.6, 0.8, 0.2]
>>> fitted = [[1-p, p] for p in (mean(scores[:2]), scores[2])]
>>> inputs = [[[1], [0]], [[1], [0]], [[0], [1]]]
>>> predictions = brb_inference(inputs, fitted)[:, 1].tolist()
>>> predictions
[0.7, 0.7, 0.2]
>>> round(mean((y - p)**2 for y, p in zip(scores, predictions)), 6)
0.006667

```

This is a special case of the numerical training model of [Yang et al. 2007, §III-B](https://doi.org/10.1109/TSMCA.2007.897606). When both rules activate at once, an order's error is affected by both consequents. The original paper also allows adjusting rule weights and attribute weights under constraints.

### 8.3.4　Same Rating, Same Per-Grade Error? {#distribution-training}

Change the grades to poor, fair, and good, with utilities 0, 0.5, and 1, respectively. The first customer gives only a fair rating, while another group of customers gives half poor ratings and half good ratings. If the rule predicts a fair rating for both, what feedback do the average score and the per-grade error give?

```pycon
>>> utility = [0, 0.5, 1]
>>> predicted = [0, 1, 0]
>>> for observed in ([0, 1, 0], [0.5, 0, 0.5]):
...     score = sum(u*b for u, b in zip(utility, observed))
...     print(score, [(p-b)**2 for p, b in zip(predicted, observed)])
0.5 [0, 0, 0]
0.5 [0.25, 1, 0.25]

```

When only the rating is recorded, the errors of both predictions are zero. When the grade distribution is recorded, the squared error of the fair entry changes from 0 to 1. [Yang et al. 2007, §§III-C and D](https://doi.org/10.1109/TSMCA.2007.897606) discuss training with distribution outputs and mixed outputs, respectively. If the first observation has only a rating and the second has a distribution, one can compute the rating error of the first and the three grade errors of the second separately. This exercise yields the components of the optimization objective; for how to trade off different objectives, see Equations (13)–(22) of the original paper.

### 8.3.5　How Two Layers of Rules Pass Judgments {#hierarchical}

The first layer produces a distribution over “fair, good” from speed, and the second layer uses it to predict whether the customer will order again. Let the two rules of the second layer correspond to “fair” and “good,” giving repeat-purchase beliefs of 0.1 and 0.9, respectively. Compare two input methods: first keep the full judgment of the first layer, then keep only the highest-scoring grade.

```pycon
>>> repeat = [[0.9, 0.1], [0.1, 0.9]]
>>> lower = brb_inference([[1], [0]], fitted)
>>> for degrees in (lower[:2], [0, 1]):
...     upper = brb_inference([[d] for d in degrees], repeat)
...     print(round(float(upper[1]), 4))
0.759
0.9

```

The first layer gives $(0.3,0.7)$, which the two equally weighted upper-layer rules use as activation weights; the two columns of each row of `repeat` are “no repeat, repeat.” The unnormalized repeat mass is merged term by term as in 8.3.2: $0.03\times0.63+0.03\times0.3+0.7\times0.63=0.4689$, while no-repeat receives 0.1489, so after normalization the repeat belief is about 0.759. The second computation keeps only “good,” so the rule corresponding to “fair” loses its original 0.3 activation weight. If the training data contain only repeat outcomes, the parameters of both layers can be adjusted together according to the top-level prediction error. [Yang et al. 2007, §IV Equations (30)–(34)](https://doi.org/10.1109/TSMCA.2007.897606) discuss this joint training. The example above fixes the parameters and demonstrates layer-by-layer propagation.

### 8.3.6　When a New Order Arrives, Should a Rule Be Added? {#online}

What happens if a new record has exactly the same antecedent as an existing rule and we add a duplicate rule? Reusing the consequents learned above, add a copy of the fast rule and compare an order that lies midway between fast and slow.

```pycon
>>> middle = [[0.5], [0.5]]
>>> rule_activation(middle).tolist()
[0.5, 0.5]
>>> copied = middle + [middle[0]]
>>> round(float(sum(rule_activation(copied)[::2])), 4)
0.6667
>>> round(float(brb_inference(middle, fitted)[1]), 4)
0.437
>>> round(float(brb_inference(copied, fitted + [fitted[0]])[1]), 4)
0.5413

```

After duplication, the three rules each take one third, and the total activation weight of the fast rule rises from one half to two thirds. The belief of “good” thereby rises from 0.4370 to 0.5413, even though the copy provides no new evaluation information. [Zhou et al. 2010](https://doi.org/10.1016/j.eswa.2009.07.067) use statistical utility in §4 to decide on adding and deleting rules and update the parameters order by order. Taking Equation (9) as an example, suppose the sums of unnormalized matching strengths of the two rules on historical orders are 8 and 2, and their consequents' average ratings are 0.7 and 0.2. Multiplying each rule's rating by its share of cumulative strength gives its contribution.

```pycon
>>> strengths = [8, 2]
>>> [round(row[1]*s/sum(strengths), 2) for row, s in zip(fitted, strengths)]
[0.56, 0.04]

```

If the share of slow orders rises in the future, the contribution of the second rule will also increase. Try changing the strengths to `[2, 8]` and look again at the ordering of the two rules' contributions. A complete online update also needs to check the conditions for adding rules and the pruning thresholds.

### 8.3.7　When Does a Belief Rule Base Need Extending? {#extended}

The traditional BRB above assigns a single reference grade to each antecedent. If a historical order is recorded as “fast 0.7, slow 0.3,” keeping only the highest-matching “fast” loses the 0.3 that belongs to “slow.” The extended belief rule base (EBRB) allows a distribution to be stored in the rule antecedent. The two historical records below select the same maximum; only by keeping the whole row can their difference be seen. [Liu et al. 2013, representation and generation of extended rules](https://doi.org/10.1016/j.knosys.2013.08.019)

```pycon
>>> history = [[0.7, 0.3], [1.0, 0.0]]
>>> [row.index(max(row)) for row in history]
[0, 0]
>>> [row[1] for row in history]
[0.3, 0.0]

```

This step compares only the antecedent representation. The current [BRB interface](../functions/evpiece/brb.md) handles full inputs, conjunctive rules with shared attribute weights, and single-reference-grade antecedent matching (one rule gives one matching degree per attribute); the consequent may be a multi-grade distribution and may also retain an uncommitted mass. Follow the [brb_inference source](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) to see how `unknown` and `unused` are propagated respectively. To learn weights from samples or generate rules with distributions, continue with the [parameter training and extended rules papers](papers.md#rule-papers).

The worked examples of this chapter and the fit in 8.3.3 treat rule weights, attribute weights, and reliability (discount) coefficients only as externally given; the original paper and later work allow these parameters to be adjusted or estimated from data under constraints, as can be seen in the papers on parameter training and extended rules. One point remains unaddressed: attributes here are parallel, whereas in real evaluations the output of one attribute is often the input of the next; with many variables, the focal-element combinations that the joint mass table must enumerate grow exponentially with the number of variables. Unit 9 handles this chaining.

## 8.4　Related Resources {#resources}

The worked examples in this chapter involve only two or three attributes and a few rules; at larger scale, one must switch to an implementation and cross-check against an external reference. [BFTA 2025 Lecture 3](https://www.bfasociety.org/BFTA2025/index.html#programme) introduces the combination of belief functions. Use the two complete evaluations in this chapter as a comparison: first set all weights and reliabilities to 1, then lower a single weight.

## 8.5　References {#references}

1. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
2. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
3. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
4. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
5. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
6. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
7. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.

[Next unit　Multivariate Propagation and State Prediction](networks.md) · [Learning Path](index.md)
