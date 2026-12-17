---
title: Deng entropy in formulas and Python · Uncertainty in evidence theory
description: Compute Shannon entropy, weighted Hartley nonspecificity, and Deng entropy for the same set of focal elements, compare how the three measures treat candidate-set size, and derive the maximum-entropy distribution.
image: assets/entropy.png
---

# 12 Uncertainty and information

!!! abstract "Key points of this chapter"
    - **Problem**: How uncertain is a mass function—measured by one number that covers both the spread of focal-element labels and the number of candidates inside each focal element?
    - **Guided questions**: How can the spread of focal-element labels and the number of candidates inside a focal element each be written as a quantity? To make one term count only label spread and the other count only internal size, what should go inside the logarithm? When is the number of internal states counted as subsets, and when as permutations?
    - **Approach**: $H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$ adds the two terms in a single formula, with $g(A)$ specified by the user.
    - **Boundaries**: Focal elements are non-empty, masses are normalized, sums run over focal elements with positive mass, and logarithms are base 2; the upper bound also depends on the focal-element family.

**Chapter structure**

```mermaid
mindmap
  root((Uncertainty and Information))
    12.1 Two random questions
      Label spread H
      Internal size N
    12.2 Number of internal states
      Count non-empty subsets
      Use permutations for ordered events
    12.3-12.4 Maximum entropy and upper bounds
      Mass proportional to the number of states
      Upper bound depends on the focal-element family
    12.5 Variance and temperature
      Information variance
      Temperature transformation
    Boundaries and costs
      Keep the counting convention consistent
```

### Review of earlier units

The first eleven units write a piece of evidence as a mass function $m$: mass is distributed among several candidate sets (focal elements), and the masses of the focal elements sum to 1. To query an event $A$, summing the masses of focal elements that lie entirely within $A$ gives the lower bound $\operatorname{Bel}(A)$, and summing the masses of focal elements that intersect $A$ gives the upper bound $\operatorname{Pl}(A)$ (Unit 1); the radar gives 0.6 to rain and 0.4 to the full set, from which we read a lower bound of 0.6 and an upper bound of 1 for rain, while the ground station gives 0.3 to clear and 0.7 to the full set. Unit 4 multiplies the focal elements of the two reports pairwise and aggregates by intersection; the mass whose intersection is empty is recorded as $K=0.6\times0.3=0.18$, and each non-empty term is divided by $1-K=0.82$. Units 7 through 11 then build such tables from likelihoods, rules, relation tables, nearest neighbors, and network outputs.

All these readings settle only one event or one pair of inputs: bounds scan the subset table by event, and conflict mass measures only the part whose intersection is empty after pairing. None of them is a single number for how uncertain the whole piece of evidence is. When mass is scattered across several focal elements, it is harder to guess which focal element holds it; when mass is concentrated in one large focal element, it is harder to guess which candidate inside it is the right one. Previously neither kind of uncertainty had its own definition, nor was there a way to write both into one formula, and how many states to count inside a focal element was likewise undefined.

### Limitations of the earlier treatment

- **Per-event readings**: The radar gives 0.6 to rain and 0.4 to the full set; the Bel/Pl of Unit 1 reads off only a lower bound of 0.6 and an upper bound of 1 for rain, and reading each event requires scanning the subset table; after combining with the ground station in Unit 4, the empty-set mass is 0.18. None of these is a reading of the uncertainty of the whole piece of evidence.
- **The two terms move in opposite directions**: When all mass goes to $\{甲,乙\}$, the label spread is 0 and the internal size is 1; when the mass is split into $\{甲\}$ and $\{乙\}$ with 0.5 each, the two terms are 1 and 0 (12.1). The two terms rank in opposite orders, and reading them side by side still does not give one number.
- **Different sampling**: Label spread samples focal-element labels, while internal size first draws a focal element and then looks at how many candidates remain inside it; the two experiments sample different objects, and a finer estimate from one cannot fill in the other. In the 12.1 example the two measures rank in opposite orders.
- **No count inside**: Earlier text treated a focal element only as a set of members, and how many distinguishable states a focal element of size $k$ has inside was not defined; 12.2 writes either the subset count ($2^k-1$) or the permutation count into $g(A)$, and the two conventions give different numbers.

### Insights of this unit

- **Number of internal states**: A set of size $k$ has $2^k-1$ non-empty subsets; writing this number as $g(A)$ and putting it into the logarithm term of $H_g$ makes the magnitude of the second term depend on the $g(A)$ of each focal element.
- **The two terms coexist**: $H(m)$ counts how focal-element labels are distributed, and the internal logarithm term $\sum_A m(A)\log_2 g(A)$ counts how many distinguishable states each focal element has inside; once written into $H_g$, the two terms add in a single formula, with no need to pick a separate merging function. $N(m)$ is just the internal term with $g(A)=|A|$ and is not the same as the internal term of Deng entropy.
- **Deng entropy**: Take $g(A)=2^{|A|}-1$; when all mass goes to $\{甲,乙\}$ it is $\log_2 3\approx1.585$ bit, and when split into two singletons, $H=1$ and $N=0$, so the two terms rank in opposite orders.
- **Ordered events**: Use instead the number of all non-empty partial permutations contained in an ordered event of length $k$, $\sum_{j=1}^k k!/(k-j)!$; 甲, 乙, 甲乙, 乙甲 give 4 internal states in total, and the same pair of atoms gives 2 bit.
- **Optimal distribution**: Let $Z=\sum_A g(A)$ and $p_g(A)=g(A)/Z$ over the allowed focal-element family; $H_g$ equals $\log_2 Z$ minus the KL divergence between $m$ and $p_g$, so the maximum is $\log_2 Z$.

!!! important "Core formula"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    Deng entropy takes $g(A)=2^{|A|}-1$; RPS entropy takes the number of non-empty partial permutations.

### Boundaries and trade-offs

- **Conventions**: Only focal elements with positive mass are summed; Shannon entropy, nonspecificity, and permutation-set entropy automatically skip zero-mass terms, while `deng_entropy` and `information_var` require zero-mass placeholder entries to be removed from the input first, otherwise they raise `ValueError`; logarithms are base 2 and the unit is bit; $g(A)$ is given by the user.
- **Conventions must agree**: The same binary focal element, when all mass is concentrated on it, is 1.585 bit under subset counting and 2 bit under permutation counting; two pieces of evidence can be compared only under the same convention.
- **The upper bound depends on the focal-element family**: On the set side for three atoms there are 19 internal states in total, and on the permutation side 117, giving upper bounds of 4.2479 bit and 6.8704 bit; using only the single three-element set gives $\log_2 7$, which is 1.4406 bit less than the set-side upper bound $\log_2 19$. When only some focal elements actually occur, recompute $Z$ over the allowed focal elements.
- **The three measures emphasize different things**: They are not three approximations of the same quantity; in the 12.1 example, label spread and internal size rank in opposite orders, and after switching ordered events to permutation counting, the entropy of the same binary focal element changes from 1.585 bit to 2 bit (12.2). Merging between permutations and graph focal elements are left to the next unit.

!!! warning "Common pitfalls"
    Taking the subset count or the permutation count changes the entropy: the same binary focal element, when all mass is concentrated on it, is 1.585 bit under set counting and 2 bit under permutation counting; unify the counting convention before comparing.

## 12.1 Two different random questions {#_1}

Each measure corresponds to one random experiment, and this section separates them first: one samples the label of a focal element, and the other first draws a focal element and then looks at how many candidates remain inside it. Assume focal elements are non-empty and masses are normalized. Logarithms are base 2 and the unit is bit. Sum only over focal elements with positive mass. Treating the focal-element label itself as the outcome of one draw, Shannon entropy measures the spread of labels.

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

Weighted Hartley nonspecificity instead computes the logarithmic size needed to distinguish the candidates inside a focal element once that focal element is drawn.

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

The first row has only one focal element, so $H=0$. This focal element contains two atoms, so $N=\log_2 2=1$. In the second row the two focal elements appear with equal probability, so $H=1$. Each focal element contains only one atom, so $N=0$. The third column is the Deng entropy of the next section. [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois and Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![Shannon entropy and nonspecificity rank the pair and the two singletons in opposite orders.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2 Putting internal structure into the formula {#_2}

When the two terms are separate, evaluating a piece of evidence still leaves you to pick an experiment yourself; to write them into one formula, you first have to say where the number of internal states comes from. A set of size $k$ has $2^k-1$ non-empty subsets. Deng entropy puts this number into the information definition. Writing the chosen number of internal states as $g(A)$ and expanding the formula below shows the Shannon term and the mass-weighted logarithms of the number of internal states: here the internal term $\sum_A m(A)\log_2 g(A)$ equals $N(m)$ when $g(A)=|A|$; Deng entropy takes $g(A)=2^{|A|}-1$, whose internal term differs from $N(m)$.

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

With $g(A)=2^{|A|}-1$, the three non-empty subsets of a two-element set are the two singletons 甲 and 乙 and the set itself. When all mass is concentrated on that set, Deng entropy is $\log_2 3\approx1.585$ bit. For an ordered event without repeated atoms, if all non-empty partial permutations are counted, an event of length $k$ gives $\sum_{j=1}^k k!/(k-j)!$ states. 甲, 乙, 甲乙, 乙甲 make four in total, hence 2 bit. This choice reflects how the measure views the structure inside a focal element. [Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Chen and Deng's permutation-set entropy](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3 At maximum entropy, how does focal-element mass vary with the number of internal states {#_3}

Beyond comparing two pieces of evidence, this chapter still owes an optimization problem: once the focal-element family is fixed, which mass distribution is the most uncertain? Fix the finite family of allowed focal elements and positive numbers $g(A)$. Let $Z=\sum_A g(A)$ and $p_g(A)=g(A)/Z$. Substituting $g(A)=Zp_g(A)$ back gives

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

where

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

Here the KL divergence is base 2, non-negative, and zero only when the two distributions coincide. Therefore the maximum is $\log_2 Z$, and the optimal mass is proportional to the number of states. For two atoms, the three non-empty set focal elements have $g$ values of $1$, $1$, $3$ in order, so $Z=5$; the permutation weights are $1$, $1$, $4$, $4$, so $Z=10$. Hence the normalization denominator of the set distribution is 5, and that of the permutation distribution is 10. [Maximum entropy of random permutation set](https://arxiv.org/abs/2203.11941) · [Zhan et al. on generalized information entropy and information dimension](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4 The entropy of one focal element and the upper bound of the whole frame {#maximum}

The optimal distribution in the previous section assumes the focal-element family is fixed; if the family is opened up, the upper bound becomes a function of the size of the frame. Take three atoms forming one focal element with mass 1. This focal element has 7 non-empty subsets, and its Deng entropy is $\log_2 7$. If mass may be distributed among any non-empty subsets of the frame, how much higher can the upper bound go?

| Focal element size | Number of sets × states per set | Number of permutations × states per permutation |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| Total | 19 | 117 |

The set column can also be counted in another way. Pick a focal element $S$, then pick a non-empty $T$ inside it. Each atom has three possible places: outside $S$, inside $S$ but outside $T$, and inside $T$. Discarding the case where $T$ is empty gives $3^n-2^n$. Writing outside $S$ as $-1$ (false), inside $S$ but outside $T$ as $1$ (true), and inside $T$ as $0$ (half true) shows why [the ternary coding of maximum Deng entropy](../structure.md) has at least one 0 in every row. This restriction comes from the counting problem here; when recording everyday observations you may still keep full-true or full-false judgments.

Compare three ways of checking. First take logarithms of the totals in the table, then pass only the number of atoms to get the upper bounds, and finally generate distributions that attain the upper bounds and compute the entropy term by term.

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

Using only a single three-element set falls short of the set-side upper bound by about 1.44 bit. Compare [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) and [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) to see which one uses a difference of powers and which recurs by length. If only part of the focal elements in the table can actually occur, recompute $Z$ over the allowed focal elements.

## 12.5 Information variance and the temperature transformation {#temperature}

Deng entropy is the mass-weighted average of the information of each focal element, and the same average can come from very different term-by-term values. A and AB each have half the mass. Spreading evenly over the non-empty subset count, the unit mass of A is $1/2$ and that of AB is $1/6$. Taking negative logarithms of the two gives an information difference of $\log_2 3$ bit. With equal weights, the information variance is exactly the square of this difference divided by four.

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` first raises the mass of each internal state to the power $t$, then multiplies by the number of states and normalizes. Thus in this example

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

When $t=2$, the masses of the two focal elements are 0.75 and 0.25, and the ratio of unit masses is $0.75/(0.25/3)=9$. The information variance is $0.75\times0.25\times(\log_2 9)^2\approx1.8841$. When $t=0$, the four internal choices have equal weight, and the information variance drops to zero. To recover the maximum-entropy distribution of the whole binary frame earlier, you also need to add the singleton focal element $\{B\}$. Try adding it to the input with positive mass and then taking the zeroth power. [Temperature transformation paper](https://doi.org/10.1016/j.physa.2026.131662) · [Source of information variance](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6 Exercise: what happens when you first maximize entropy and then forget the order {#forget-order}

How internal states are counted determines $g(A)$ and also the upper bounds computed above; projecting an ordered distribution back onto sets is exactly a check of whether the two counting schemes give the same number. Go back to two atoms. Convert each permutation in `ordered_max` above into a set. When two orders convert to the same set, first add their masses, then compute Deng entropy. Do you expect the result to equal the entropy of `unordered_max`?

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**Answer.** Together the two orders have four internal states, and after merging the two-element set holds $8/10$. Under direct set counting, it holds only $3/5$. The difference of 0.1320 bit is exactly the KL divergence of the projected distribution relative to the optimal set distribution. To push this idea to graphs, you first need to specify whether vertex labels are distinguished, whether edges are directed, and whether isomorphic graphs are merged. Different conventions change $g(A)$.

From [information usage](../functions/math/stat/moment.md) to [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) and [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy), compare how internal states are counted. Then read [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) to find out how the event generator determines the weights.

Shannon entropy, nonspecificity, Deng entropy, and RPS entropy can be compared here, but they cannot replace one another. The remaining question is about focal elements themselves: set-based counting still treats a focal element as a set, whose members have no order and no connectivity; permutation counting is used only for internal states and entropy, and merging between permutations as well as graph focal elements are left to the next unit.

## 12.7 Related resources {#resources}

- **Open course**　[MIT 6.441 Information Theory lecture notes](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) Chapter 1 goes from entropy to divergence. After reading the inequality in Section 2.1, return to the maximum-entropy derivation and find the condition for equality.
- **Free book**　MacKay's [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) Chapter 2 starts from probability. Treat the two pieces of evidence at the beginning as two sources, and think about how many bits each needs to record the focal-element label obtained in one draw.
- **Textbook**　Read Chapter 2, “Entropy, Relative Entropy, and Mutual Information,” of [Cover and Thomas's information theory textbook](https://doi.org/10.1002/047174882X.ch2). First draw a focal element according to the mass, then draw one of its internal states uniformly. Derive it with the chain rule for entropy and see which term of $H_g$ each of the two draws corresponds to.
- **Python check**　Use [SciPy's `entropy`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html) to check the final exercise. Arrange the two distributions in the order 甲, 乙, 甲乙, passing the projected distribution first and the maximum-entropy distribution second. With `base=2`, the result is in bits.

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8 References {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[Next unit: From sets to permutations and graph sets](graphset.md) · [Learning path](index.md)
