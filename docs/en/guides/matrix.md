# Smets's Matrix Method and Fast Combination

The radar predicts rain and the ground station predicts clear weather. We computed a conflict of 0.18 in the [intersection table for the two forecasts](evidence.md#forecast-conflict). With only four cells, filling the table cell by cell is convenient. Suppose the two reports each have 1,024 focal elements; over a million cells would need to be filled. Can each entry of the result be computed directly?

Smets's approach changes the question. For each set $A$, first ask whether the intersection **contains** $A$, and then recover the mass of intersections **equal to** $A$. The first question can be answered separately by the two sources, after which values at the same position are multiplied.

## First Establish an Answer for Verification

Assume the two sources are independent and refer to the weather at the same time and place. The radar assigns 0.6 to rain and the ground station assigns 0.3 to clear weather, leaving the remaining mass of each to the full set. Let $R$ denote rain, $D$ clear weather, and $\Omega=\{R,D\}$. Run the code sections in order using the default NumPy backend.

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

The four positions are, in order, the empty set, rain, clear, and the full set. `conjunctive_rule` intersects elements pairwise and sums products that yield the same intersection. Only the pair “rain meets clear” has an empty intersection, so the first entry is $0.6\times0.3=0.18$. The two mass vectors must use the same `frame`; otherwise the positions of rain and clear will be misaligned.

## Why a Common Function Turns the Combination into Multiplication

[![Multiplying the commonalities row by row and inverting yields masses 0.18, 0.42, 0.12, and 0.28.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

Let $B,C$ be candidate sets given by the two reports. For their intersection to contain a specified set $A$, both sides must contain $A$.

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

Summing the masses of all focal elements in a report that contain $A$ gives the commonality function $q(A)$. Independence makes the joint mass of each pair of focal elements equal to the product of the two. We can therefore separate the sum over all pairs.

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

For example, both focal elements given by the radar allow rain, while only the full set from the ground station allows rain. After conjunction, the mass allowing rain is $1\times0.7=0.7$, which still includes the 0.28 allowing both kinds of weather.

| Set to contain | Radar $q_1$ | Ground station $q_2$ | Both contain $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| Empty set | 1 | 1 | 1 |
| Rain | 1 | 0.7 | 0.7 |
| Clear | 0.4 | 1 | 0.4 |
| Full set | 0.4 | 0.7 | 0.28 |

## Expressing This Table as a Matrix

Treat mass $m$ as a column vector. Rows of the matrix $M_q$ represent the sets being queried, and columns represent focal elements supplying mass. Write 1 when a column set contains the row set, and 0 otherwise. The second row selects rain and the full set, giving exactly the earlier “allows rain.”

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` takes the dot product of each row of the matrix with the mass vector. For combination, `q1 * q2` performs **element-wise multiplication** (the Hadamard product, written $\odot$), keeping one answer per set. The dot product `q1 @ q2` of two one-dimensional vectors adds the four entries, and the resulting 2.38 can no longer distinguish rain from clear.

### Recovering Mass from the Commonality Function

Work upward from the bottom of the table. The full set has no larger superset, so its mass is 0.28. The mass supporting only rain is $0.7-0.28=0.42$, and the mass supporting only clear is $0.4-0.28=0.12$. Subtracting these three entries from the total 1 leaves 0.18 for the empty set. This step is Möbius inversion.

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

The code solves $M_qm_{\cap}=q_{\cap}$ directly. `matrix_rule` combines the transform, multiplication, and solution in one call.

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

Conjunction retains conflict first. To normalize according to Dempster's rule, divide the non-empty masses by the total non-empty mass 0.82 and set the empty-set mass to zero. Under complete conflict the non-empty total is zero, and `ds_rule` raises `ValueError`.

Note the first row of the table. Every set contains the empty set, so the vector transform's $q(\varnothing)$ is the **total mass**, which remains 1 even after conjunction. Read conflict at `raw[0]`. DSTZ's scalar query [`q`](../api/math/func.md#dstz.math.func.q) accumulates only non-empty focal elements, so querying the empty set in this example returns 0.82.

### How Smets's Combination Matrix Becomes Diagonal

Fix the radar report and write the operation “conjunctions with the radar” as a matrix $S_1$. Smets calls it the Dempster specialization matrix. If the ground station gives all its mass to the $j$-th set, where does that mass go after conjunction? The $j$-th column gives the answer. In the formula, $\operatorname{diag}(q_1)$ puts the entries of $q_1$ on the diagonal and zeros elsewhere.

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

Index 2 corresponds to clear weather. The radar's 0.6 supporting only rain falls into the empty set when intersected with clear, while the remaining 0.4 stays on clear. The ground station actually assigns 0.3 to clear, so this column contributes $0.3\times0.6=0.18$ of conflict.

In mass coordinates, one column can distribute mass across multiple positions. In commonality coordinates, $M_q S_1 M_q^{-1}$ has values only on the diagonal. The $j$-th component is multiplied only by its own coefficient $q_1[j]$. This is the matrix interpretation of element-wise multiplication.

## Which Matrix Changes When Taking Unions

The disjunctive rule assigns the mass of each pair of focal elements to their union. For the union to lie within $A$, both sides must lie within $A$. Thus we switch to the subset sum $b$ (implicability), including empty-set mass. Under the same subset ordering, the implicability matrix $M_b$ is exactly the transpose of $M_q$.

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

This time the union of all four pairs is the full set. When changing to an input with conflict, distinguish $b(A)$ from the belief $\operatorname{Bel}(A)$: they differ by $m(\varnothing)$. Using `powerset_transform(..., domain="implicability")` preserves this term.

## Where the Speedup Saves Work

An explicit matrix makes every coefficient easy to verify. For actual batch computation, `powerset_transform` exploits the repeated structure in the matrix and performs additions and subtractions by binary bit. Take the radar vector as an example: first process the rain bit, then the clear bit. Each round pairs only positions that differ in that bit.

| Step | Empty set | Rain | Clear | Full set |
| --- | ---: | ---: | ---: | ---: |
| Initial mass | 0 | 0.6 | 0 | 0.4 |
| Add components containing rain to corresponding components without rain | 0.6 | 0.6 | 0.4 | 0.4 |
| Add components containing clear to corresponding components without clear | 1 | 1 | 0.4 | 0.4 |

After the second round, the four positions exactly equal `Mq @ left`. Inversion replaces each pair's addition with subtraction. To process multiple reports together, put subsets in the last dimension. Each report below occupies one row, so verify matrix multiplication by multiplying by the transpose `Mq.T` on the right.

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

With $n$ atoms, one fast transform performs $n$ rounds, updating $2^{n-1}$ positions per round. Two forward transforms, one inverse transform, and $2^n$ multiplications in between take $O(n2^n)$ time, and each vector uses $O(2^n)$ space.

For 10 atoms, enumerating pairs across two full mass tables requires checking $4^{10}=1\,048\,576$ pairs. Counting the mathematical steps, the three transforms perform 15,360 additions and subtractions, and only 1,024 multiplications of corresponding components are needed between the two commonality functions. Actual running time also depends on the backend, array reads and writes, and batch size. For example, the NumPy implementation also multiplies by sign factors each round. With only two focal elements in each of the two forecasts at the start, directly computing four intersections is very convenient.

### Exercise　When a Third Independent Report Arrives

A third source assigns 0.5 to rain and 0.5 to the full set. Predict the conflict first. The original 0.18 stays in the empty set; half of the original 0.12 supporting only clear also meets rain, so conflict should rise to 0.24. If only the final result matters, multiply in commonality-function space throughout and invert once at the end.

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

Here `axis=0` multiplies along sources while retaining all subsets. Forwarding the same forecast recounts support from the same source, so source identity must be checked before using this approach.

## What Can Be Read at Frequencies Zero and π

Use the same subset order `∅, A, B, AB`. At the origin all masses have the same sign, so the spectral value is 1.
Set the frequency of A to π, and the two terms containing A change sign. In the example below, the mass containing A is
`0.3 + 0.5 = 0.8`, so the value at that frequency is `0.2 - 0.8 = -0.6`.

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

These vertices alone suffice to recover all masses. To inspect phases at intermediate frequencies, lay out a grid in atom order, starting each axis at 0 and sampling one full period at equal spacing without repeating 2π. `indexing="ij"` ensures that the first axis corresponds to A and the second to B.

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

The mixed partial derivative of the Fourier transform at the origin, multiplied by $i^{|S|}$, gives exactly the sum of focal-element masses containing $S$, namely $q(S)$.
Thus `powerset_transform(m)` can compute all mixed moments at the origin at once. Multiplying the Walsh–Hadamard spectra of two pieces of evidence and inverting yields the symmetric difference. If both sides support only A, XOR places the mass on the empty set, while XNOR places it on the full set.

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

See [Fourier transform of basic probability assignment, equations (22)–(24) and (28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) and [Walsh-Hadamard Transform of Basic Probability Assignment, Example 2 and Proposition 8](https://doi.org/10.1007/978-3-032-41960-6_30).

## Choosing an Interface and Reading the Sources

| Data at hand | Where to start |
| --- | --- |
| A dictionary with few focal elements | Use [pairwise intersection](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) to retain conflict |
| Want to verify the matrix row by row | Use [constructing transform matrices](functions/math/matrix/const.md) and [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) |
| Two batches of already encoded vectors | Use [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors) for conjunction or disjunction |
| Multiple independent reports, needing only the final mass | Use [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform), multiply along sources, then invert once |

- P. Smets (2002), [The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). Section 3 of the [author's public manuscript](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18) covers fast transforms; Tables 11 and 12 in Section 10.1 give the diagonalizations of the conjunctive and disjunctive matrices, respectively. The paper's `QfrM` and `BfrM` correspond to $M_q$ and $M_b$ here.
- R. Kennes and P. Smets (UAI 1990), [Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122). Compare the fast transform with the [`powerset_transform` implementation](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) to see how each round pairs subsets.
