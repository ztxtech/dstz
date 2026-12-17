# 10  Nearest Neighbors, Prototypes, and Clustering

!!! abstract "Key Points of This Chapter"
    - **Problem**: The mass table does not exist in advance; it must be computed from the relationship between each query point and the samples; labels may be complete or absent.
    - **Guiding questions**: The farther a sample point is from the query point, how much support can it still provide? How can a neighbor's support be split between its class and the full set? Without labels, what kind of sets can the samples still be grouped into?
    - **Approach**: A single neighbor assigns only part of its support to its own class and leaves the remainder with the full set; when representative points are replaced by trainable prototypes, training can learn their parameters from samples; without labels, the output is a set-valued credal partition.
    - **Boundaries**: The Gaussian form of the exponential is a design choice; the number of neighbors and the distance scale are selected from the training set and must be reselected for a different dataset.

**Structure of This Chapter**

```mermaid
mindmap
  root((Nearest Neighbors, Prototypes, and Clustering))
    10.1 Evidence from neighbors
      A single class receives support
      The remainder stays on the full set
      Prototypes can be trained
    10.1.1 The query point selects neighbors
      Distance decay
      Changing neighbors changes the reading
    10.2 ECM and the credal partition
      Representative point per subset
      Zero-cost terms share the mass equally
    10.3 Variants
      8 columns versus 4 columns
    Boundaries and costs
      Functional forms and some parameters are fixed in advance
```

### Review of Earlier Units

The computations in the first eight units all take place on a mass table written over a fixed frame, with mass assigned to several candidate sets (focal elements). Unit 1 sums the masses of focal elements wholly contained in event $A$ to obtain the lower bound $\operatorname{Bel}(A)$, and sums the masses of focal elements intersecting $A$ to obtain the upper bound $\operatorname{Pl}(A)$; the single-station record gives 0.42 and 0.82. Unit 4 intersects every pair of entries from two tables, records the mass whose intersection is empty as $K$, and divides nonempty terms by $1-K$. Unit 6 divides the mass of each nonempty focal element equally among each individual outcome (atom) it contains, then normalizes by the total nonempty mass, compressing the whole table into a decision probability for each atom (in this example, the decision probability of rain is $0.42+0.40/2=0.62$). The table itself is supplied by reports, rules, or the construction in Unit 7; Unit 9 then writes each relation as allowed rows, joins them on shared variables, eliminates variables, and computes $m(\{慢\})=0.8$ and $m(\{快,慢\})=0.2$.

All these methods first require a record of which candidate sets receive mass; the distances between samples and the query point do not enter. With samples alone, one must first decide from distance how much support each neighbor gives and leave the remainder with the full set before obtaining a table; without labels, not even the membership $u_{ik}$ of each class can be written, let alone treating “which clusters this point belongs to” as a whole as the object of mass allocation.

### Limitations Before This Unit

- **A table must exist in advance**: The first eight units write mass into a table first, supplied by reports, rules, or the construction in Unit 7 (7.3, 7.4); Unit 9 writes a relational table that only declares the variables involved, but operations still take the table as input.
- **Normalization loses two things**: Point probabilities normalize neighbor similarities to 1, hiding both how strong the support is and how much support remains undetermined.
- **Two situations yield the same numbers**: With samples at 0 and 2 labeled 甲 and 乙, query point 1 gets 0.5 from each side; after normalization each is 0.5, the same reading as splitting half to each of two classes while knowing nothing at all.
- **The amount of commitment is supplied by hand**: If distance decay, maximum support, representative-point positions, and memberships are all supplied by hand, the formula is merely a hand-tuned empirical formula.
- **Unlabeled data lacks a layer**: The prototype layer must write $u_{ik}$ for each class, which cannot be done without labels; the layer “which clusters this point belongs to” had not been constructed before.

### Insights of This Unit

- **Support stays with the full set**: The prototype layer computes $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$; a single class receives $s_i u_{ik}$, and the remainder $1-s_i$ is assigned to the full set.
- **Intersection at the midpoint**: At the midpoint each prototype supports its class by half; pairwise intersection gives 0.25 each to the empty set, 甲, 乙, and the full set; after excluding the empty set, the three terms are each $0.25/0.75=1/3$.
- **Normalization removes the empty set**: What this normalization removes is the 0.25 on the empty set; point-probability normalization is what spreads the full-set term across the classes.
- **Trainable parameters**: $\alpha_i$, $\gamma_i$, $v_i$, and $u_{ik}$ can all serve as model parameters learned from samples by training; this page demonstrates only the forward computation with given parameters; at position 12 the supports of the two prototypes are $2^{-144}$ and $2^{-100}$, and the full-set mass is 1 to four decimal places.
- **Without labels**: ECM gives each nonempty subset $A$ a representative point $\bar v_A$; at the midpoint, the composite-cluster representative lies exactly at 1, the cost is zero, and all mass goes to $\{甲,乙\}$.

!!! important "Core Formula"
    $$s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$$

### Boundaries and Costs

- **The form is a design choice**: The Gaussian exponential is a design choice; distance scale and number of neighbors are selected from the training set; when the query point moves to 4 in 10.1.1, the neighbors become 5 and 2, and the mass of class 乙 is 0.53125 (displayed as 0.5312 to four digits).
- **Three other conventions**: ECM's $\alpha$, $\beta$, and $\delta$ are fixed in advance; $\beta>1$ controls how dispersed the mass is, and $\delta$ determines the order of magnitude of the outlier cost.
- **Equal splitting is a convention**: Splitting mass equally among zero-cost terms is an algorithmic convention; the number and order of output columns differ between the two sections, so check the number of classes before comparing them.
- **Known labels are required**: The prototype layer needs known labels to write $u_{ik}$; without labels, use ECM (10.2).

!!! warning "A Common Pitfall"
    Point probabilities first normalize neighbor similarities to 1, so support of 0.5 from each side of the midpoint yields the same numbers as knowing nothing; when excluding the empty set, what gets removed is that 0.25.

## 10.1  From Neighbors to Evidence {#_1}

Point probabilities first collapse distance into one number and then normalize it to 1, discarding both how strong the support is and how much ignorance remains at this step; to retain them, each neighbor must provide only part of its support while the remainder is assigned to the full set. Denœux gave a nearest-neighbor classification method in 1995. Each selected labeled neighbor provides limited support to its own class, and support is usually weaker the farther the neighbor is from the query point. The remaining mass stays on the full set. Combining several such supports then reveals how much class evidence and retained ignorance there are; here each neighbor (or prototype) is treated as an independent source and combined using the conjunction rule from Unit 4, while shared training records or feature extractors require separate treatment of dependence. Replacing neighbors with trainable representative points allows prototype positions, reliabilities, and memberships in classes to become model parameters. [Original nearest-neighbor paper](https://doi.org/10.1109/21.376493) · [Prototype network](https://doi.org/10.1109/3468.833094)

Let $x$ denote input features, $v_i$ prototype position, $\alpha_i\in[0,1]$ maximum support, and $\gamma_i\ge0$ distance-decay strength. DSTZ's prototype layer computes

$$
s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2).
$$

Let $u_{ik}$ denote the membership of prototype $i$ in class $k$, with the values for all classes summing to 1. A single class receives $s_i u_{ik}$, and the full set receives $1-s_i$. Set the maximum support on both sides to 1 and the decay strength to $\ln 2$. The midpoint is at distance 1 from both sides, so each prototype gives half its mass to its own class.

[![The two prototype support curves meet at position 1 with support 0.5 each.](../../assets/prototypes.png){ .lesson-figure }](../../assets/prototypes.png)

```pycon
>>> from math import log
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.enn import prototype_masses
>>> centers = [[0], [2]]
>>> labels = [[1, 0], [0, 1]]
>>> out = prototype_masses([[1], [12]], centers, labels, [1, 1], [log(2), log(2)])
>>> out.round(4).tolist()
[[0.3333, 0.3333, 0.3333], [0.0, 0.0, 1.0]]
>>> left, right, both = Element({"甲"}), Element({"乙"}), Element({"甲", "乙"})
>>> a = Evidence({left: 0.5, both: 0.5})
>>> b = Evidence({right: 0.5, both: 0.5})
>>> merged = ds_rule(a, b)
>>> [round(merged[key], 4) for key in (left, right, both)]
[0.3333, 0.3333, 0.3333]

```

The three output columns are, in order, 甲, 乙, and the full set. At the midpoint, each piece of evidence has two focal elements with mass 0.5. Pairwise intersection gives the empty set, 甲, 乙, and the full set, each with mass 0.25. After excluding the empty set, each term has mass $0.25/0.75=1/3$. At position 12, the supports of the two prototypes are $2^{-144}$ and $2^{-100}$, respectively, and the full-set mass is 1 to four decimal places. Prototypes are given here; to reproduce a nearest-neighbor classification experiment, one must also choose neighbors from the training set, estimate the distance scale, and select the number of neighbors.

### 10.1.1  Let the Query Point Choose Its Neighbors {#knn}

Place a third training point at 5 with label 乙. With the query point at 1, the two nearest training points are still 0 and 2. Move it right to 4, and the neighbors become 5 and 2. Use the same distance decay as before and merge only the two simple supports that are selected each time.

```pycon
>>> samples = [(0, left), (2, right), (5, right)]
>>> for query in (1, 4):
...     neighbors = sorted(samples, key=lambda row: abs(row[0] - query))[:2]
...     result = Evidence({both: 1.0})
...     for position, label in neighbors:
...         support = 2.0 ** (-(position - query)**2)
...         result = ds_rule(result, Evidence({label: support, both: 1 - support}))
...     print([row[0] for row in neighbors], round(result[right], 4))
[0, 2] 0.3333
[5, 2] 0.5312

```

With the query point at 4, the two class-乙 neighbors are at distances 1 and 2, with supports $2^{-1}=0.5$ and $2^{-4}=1/16$, respectively. The two do not conflict, and the full-set mass is $(1-0.5)(1-1/16)=0.46875$, so the mass of 乙 is 0.53125. Majority voting records only that both votes belong to 乙; distance decay also reflects how far each neighbor is from the query point. [Chapter 29 of the collection](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2  Treating Sets of Clusters as Candidates {#_2}

A prototype in the previous section needs a known label before $u_{ik}$ can be written; without labels this step has no starting point, and one can only treat “which clusters this point belongs to” as a single undetermined set. Masson and Denœux's evidential c-means (ECM) assigns each sample a mass over subsets of clusters, collectively called a **credal partition**. The representative point $\bar v_A$ of each nonempty subset $A$ is the average of the cluster centers it contains. Here $\alpha$ penalizes overly large sets, $\beta>1$ controls how dispersed the mass is, and $\delta$ is the distance corresponding to the outlier cost. For one sample, its contribution to the objective is

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

ECM alternately updates sample masses and cluster centers. With centers fixed, the mass of each sample over all subsets of the full power set (including the empty set) is nonnegative and sums to 1; the empty-set mass represents the degree of outlierness. If all cost coefficients $c_A$ are positive, minimizing $\sum_A c_A m_x(A)^\beta$ requires $c_A m_x(A)^{\beta-1}$ to be equal for all $A$, so the mass is proportional to $c_A^{-1/(\beta-1)}$. If zero-cost terms exist, the procedure splits the mass equally among them.

Take samples 0, 1, 2, with initial centers 0 and 2. The default parameters are $\alpha=1,\beta=2,\delta=10$. For midpoint 1, in the order empty set, 甲, 乙, 甲乙, the four cost coefficients are 100, 1, 1, 0; the center of the composite cluster is $(0+2)/2=1$, its cost coefficient is $|A|^\alpha\lVert x-\bar v_A\rVert^2=2\times0=0$, and it is the only term with zero cost.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

For the same midpoint, the prototype layer leaves one third of the mass on the full set, while ECM assigns mass 1 to $\{甲,乙\}$; with two clusters this set is also the full set for the cluster frame. The prototype layer combines the supports given by two labeled representatives; ECM compares the distances from each subset representative to the sample. ECM's empty set also carries the outlier cost, which differs from the cause of an empty intersection between two sensors. [Original ECM paper](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3  Variation: Adding a Distant Cluster {#_3}

The preceding two sections each arrange output columns according to their own frame of discernment: the prototype layer lists only single classes and the full set, while ECM lists the empty set and all nonempty subsets; when comparing the same data across the two outputs, the number and order of columns do not agree. If a third cluster 丙 is far from the midpoint, can the model assign mass only to the set consisting of 甲 and 乙?

**Answer.** With three clusters, full power-set ECM has 8 columns and can still assign mass specifically to {甲,乙}, excluding 丙. At this point the prototype layer has only 4 output columns, whose last column contains 甲, 乙, and 丙 together. These 4 columns represent 甲, 乙, 丙, and the full set in order. The power-set vector of a binary frame also has 4 columns, but its first column is the empty set. Check the number of classes and the column order before reading the output.

Follow [the prototype-layer usage](../functions/enn.md#usage-dstz.enn.prototype_masses) into the API source of [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) to inspect the two internal variables `single` and `whole`. Then look in the API source of [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans) for the subset cost and the zero-distance branch. If only pairwise distances are available, you can learn about another construction from [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) and [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011).

Training can determine parameters such as maximum support, decay, prototype positions, and memberships; the Gaussian exponential and the ECM cost function are design choices, while the distance scale, number of neighbors, and ECM's $\alpha$, $\beta$, and $\delta$ must be reselected according to the data. Each parameter in the prototype layer corresponds to an identifiable quantity, whereas the next chapter's input comes from a network; whether the values it outputs can be treated as evidence, and how much they can support, requires another method of testing.

## 10.4  Related Resources {#resources}

[BFTA 2025 Lecture 11 · Evidential Machine Learning](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Compare the nearest-neighbor and prototype methods and identify the mass transferred to the full set as distance increases.

## 10.5  References {#references}

1. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
2. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
3. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
4. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
5. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
6. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
7. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.

[Next unit: Evidential Deep Learning](deep.md) · [Learning path](index.md)
