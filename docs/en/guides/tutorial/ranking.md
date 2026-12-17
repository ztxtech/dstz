# 21　Permutation Encoding and Ranking Decisions

!!! abstract "Chapter highlights"
    - **Problem**: The visit order of three stations is B → C → A, while the frame is fixed as A, B, C. How can order be encoded together with membership, with support for deleting a station and restoring the order, and on what inputs should order-conflict merging and ranking be performed?
    - **Guide**: Under a fixed frame, can whether each station appears and which station leads directly to which each occupy a cell? After deleting a station, where is the new adjacency read from? How can two reports with different orders be compared?
    - **Method**: Write the path as an adjacency matrix in frame order; diagonal 1s record stations that appeared, other 1s record direct edges, and decoding reads the permutation along unique successors.
    - **Boundary**: The matrix always occupies $n^2$ cells, 9 for three stations; changing the frame changes the basis; only directed paths without repetition are accepted.

**Chapter structure**

```mermaid
mindmap
  root((Permutation encoding and ranking decisions))
    21.1 Fix coordinates, then fill adjacency
      Frame fixes rows and columns
      Diagonal and off-diagonal separated
    21.2 Delete one station
      Decode first, then re-encode
      Adjacency is re-evaluated
    21.3 Reports with different orders
      Left and right intersection
    21.4 From scores to rankings
      Sample mean and standard error
      Reliability and left intersection
    Boundary
      Storage grows with the square of stations
      The matrix cannot record vertex states
```

### Earlier review

Unit 13 changes focal elements from sets to permutations and directed graphs: there are $n!/(n-k)!$ permutations of length $k$ with no internal repetition; when two permutations are combined, left intersection keeps the order of the first record and right intersection keeps the order of the second—for example, left intersection of (A,B,C) and (C,A) gives (A,C), while right intersection gives (C,A). Unit 20 assigns each set focal element a fixed binary index, with A in the lowest bit, stores the empty set, A, B, and AB in order, and for each query set $S$ takes the masses of focal elements overlapping $S$ in an odd number of atoms with a negative sign and those overlapping in an even number with a positive sign, obtaining $W(S)=\sum_X(-1)^{|S\cap X|}m(X)$; for example, the mass vector [0.0, 0.3, 0.2, 0.5] has spectrum [1.0, −0.6, −0.4, 0.0].

Permutation focal elements and the set indices of Unit 20 each lack a block of fixed-width coordinates: permutation focal elements can have different lengths, so the two-station AB and the three-station BCA cannot go into one fixed-width table; set indices are fixed but recognize only members, so B → C → A and C → B → A both collapse to {A,B,C}, leaving no place for order. Writing both the stations that appeared and the direct relations between stations into a table whose rows and columns are fixed by the frame lets order be restored and stations be deleted; merging order conflicts and ranking by scores are organized into computable procedures, neither of which had been defined before.

### Limitations so far

- **Permutation sets lack fixed-width indices**: Unit 13 changes focal elements to permutations, so AB and BA can be separated, but permutation lengths can differ (such as AB and BCA), leaving no shared fixed-width index that assigns positions by frame.
- **Spectra recognize only sets**: Unit 20 assigns each focal element a binary index, letting {A,B,C} occupy one cell; order has no place.
- **Order is lost**: B → C → A and C → B → A both collapse to {A,B,C}, the conflict is 0, and the two agree.
- **Not a matter of precision**: The representation has no place to store "B comes before C", so this known condition cannot be used.
- **Limits of existing encodings**: Cheng et al. point out that encodings that record elements position by position (for example, recording a permutation as a list of elements at each position) do not contain the local structural relation between consecutive elements.

### Insights of this unit

- **Two kinds of information stored separately**: Rows and columns are fixed by frame order; diagonal 1s record only that the station at that position appeared, and the remaining 1s record only direct relations.
- **Size comes from coordinates**: The $n \times n$ coordinates carry their own size, so paths of length 2 and 3 share the same table without allocating space by length.
- **Restoration from unique successors**: The diagonal gives the active nodes; a nonempty path has exactly one zero-indegree start, and following unique successors reads the permutation.
- **Diagonal and off-diagonal counts**: A path of length $k$ occupies $k$ diagonal 1s and $k-1$ direct 1s; for three stations, 3 and 2.
- **Re-encoding is still possible after deleting a station**: `restrict_adjacency` in 21.2 decodes, deletes the station, and re-encodes; the merging and marginal computations in 21.3 and 21.4 likewise operate on permutation tuples and scores.

!!! important "Key conclusion"
    The diagonal and off-diagonal positions store two kinds of information; decoding follows unique successors to read the permutation; the size is given by the $n \times n$ coordinates themselves.

### Boundary and cost

- **The frame must be saved**: Frame order is part of the coordinates; the same matrix read under BAC gives A → C → B, so align frames before changing them.
- **Storage grows quadratically**: The matrix always occupies $n^2$ cells; for three stations, 4 of the 9 cells record "no direct edge", and sparsity is not exploited.
- **Path restrictions**: Only directed paths without repetition are accepted; records in which a station appears twice or the route branches cannot take part in operations as nonempty permutations.
- **Deleting a station does not preserve direct edges**: In the example of 21.2, BA is adjacent in the reduced matrix but is not a direct edge in the original graph's edge set.
- **Judgments and cycles are outside the encoding**: The matrix cannot record the state of a station; an adjacency matrix containing cycles, forks, or repeated nodes cannot decode to a nonempty permutation. In Unit 22, `ranking_pattern` handles reverse edges and cycles when ranking graph patterns; vertex states and ties or partial orders that a single linear permutation cannot express are left to Unit 22; permutation coordinates represent only linear paths without repetition.

!!! warning "Common pitfalls"
    The same matrix read under frame BAC gives A → C → B; the matrix must be stored together with the frame, and frames must be aligned before cross-frame comparison.

## 21.1　Fix coordinates first, then fill in adjacency {#adjacency}

A set has no rows or columns. To place B → C → A into a fixed-size array, each station first needs a row and column position. Both rows and columns are ordered by the frame `ABC`. A 1 on the diagonal means the station appeared. A 1 elsewhere means moving directly from the station corresponding to the row to the station corresponding to the column. C follows B, so write 1 in row 2, column 3. A follows C, so write 1 in row 3, column 1.

[![The route B to C to A has two off-diagonal entries at row B column C and row C column A.](../../assets/adjacency.png){ .lesson-figure }](../../assets/adjacency.png)

```pycon
>>> import dstz
>>> frame = ('A', 'B', 'C')
>>> matrix = dstz.encode_adjacency('BCA', frame)
>>> matrix.tolist()
[[1.0, 0.0, 0.0], [0.0, 1.0, 1.0], [1.0, 0.0, 1.0]]
>>> event = dstz.decode_adjacency(matrix, frame)
>>> isinstance(event, dstz.Element), event.value
(True, ('B', 'C', 'A'))
>>> ''.join(event.value)
'BCA'
>>> dstz.decode_adjacency(matrix, 'BAC').value
('A', 'C', 'B')

```

Decoding first finds the stations that appeared from the diagonal, then ignores the diagonal and looks for a station with no incoming edge. In this example only B has no incoming edge; following the unique successors gives C and then A. A nonempty permutation requires all stations that appear to form a directed path without repetition. Changing the frame to `BAC` makes positions 2, 3, and 1 stand for A, C, and B, respectively, so the same matrix decodes to A → C → B. Store the frame order together with the matrix.

`event` can be used directly as a key of `Evidence`, and `.value` extracts the permutation tuple. If station names contain multiple characters, pass a sequence such as `('North', 'West', 'East')` as input. [Encoding and decoding source](../../api/element/adjacency.md) · [Cheng et al., adjacency matrix representation](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2　Delete C: are B and A still adjacent {#cb-a}

Deleting a station from the frame does not affect the other labels, but the original path passed through it, so whether the remaining two stations are still adjacent must be re-evaluated. Choose the matrix `diag([1, 1, 0])` to keep A and B in frame order. `restrict_adjacency` first decodes, then deletes C from the permutation BCA, and finally re-encodes the subsequence BA into a matrix of the same order as the input, with all rows and columns for the unselected C set to 0. The B → A in this new matrix expresses the order relation between the retained stations. To ask whether the original route had a direct edge B → A, query the original graph's edge set.

```pycon
>>> from dstz.element.adjacency import restrict_adjacency
>>> import numpy as np
>>> reduced = restrict_adjacency(matrix, np.diag([1, 1, 0]))
>>> reduced.tolist()
[[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 0.0]]
>>> dstz.decode_adjacency(reduced, frame).value
('B', 'A')
>>> ('B', 'A') in dstz.Graph.from_order(event.value).edges
False

```

## 21.3　Agreeing on members but not on order {#_1}

Below, merging is performed on decoded permutation tuples. `adjacency_rule` also accepts `Evidence` distributed over permutations: it first encodes them into adjacency matrices, performs left or right intersection, then decodes back to permutations and combines the masses; if the evidence is already stored as adjacency matrices, it must first be decoded into permutation tuples. For two reports with the same members in opposite orders, one must decide whose order to follow before merging. The two reports assign all mass to AB and BA, respectively. Left intersection arranges common members in the left order, and right intersection in the right order. The Wang orthogonal sum first computes a position code for common members. Indices start from 0: the combined position code for A is $\max(0,1)=1$, and for B it is $\max(1,0)=1$. The rule requires choosing one member from each position-code group. Here there is only one group, so choosing A or choosing B produces two singleton permutations, splitting the pair of reports' mass $1\times1$ equally. [Wang, Li, and Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

```pycon
>>> from dstz import Element, Evidence, rps_left_rule, rps_right_rule
>>> from dstz.evpiece import wang_orthogonal_rule, rps_marginal
>>> ab, ba = Element(('A', 'B')), Element(('B', 'A'))
>>> left, right = Evidence({ab: 1.0}), Evidence({ba: 1.0})
>>> for rule in (rps_left_rule, rps_right_rule, wang_orthogonal_rule):
...     print(sorted((''.join(k.value), p) for k, p in rule(left, right).items()))
[('AB', 1.0)]
[('BA', 1.0)]
[('A', 0.5), ('B', 0.5)]

```

Now use one mass distribution to represent a batch of reports, of which 70% rank AB and 30% rank BA. When querying AB, `pl_sup` adds the masses of permutations sharing at least one member with the query, giving $0.7+0.3=1$. `pl_oc` also requires the relative order of common members to agree; only AB satisfies this, giving 0.7.

How is permutation mass distributed to individual candidates? For a permutation of length 2, `orness` is the weight of first place. At 0.5 the two places split the mass equally. At 0.7, A ranks first in AB and second in BA, so its score is $0.7\times0.7+0.3\times0.3=0.58$. Here the report proportions and position weights happen to coincide, but the former comes from data while the latter is specified by the decision maker.

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4　From repeated scores to rankings {#scores}

The inputs in the preceding sections are already ordered permutations; this section takes a list of scores, so order must first be generated from the data, and each candidate is rated a different number of times. For each candidate rated at least twice, `sample_rankings` computes the sample mean and standard error $s/\sqrt n$, where $s$ is the sample standard deviation and $n$ is the number of ratings. It draws independent normal scores for each candidate with the mean as center and the standard error as standard deviation, sorts candidates from highest to lowest score, and estimates mass from the frequency of each permutation; ties preserve the iteration order of the score dictionary. The default is `samples=1000`; different `seed` values produce different sampling sequences that may change frequency estimates when standard errors are nonzero, while a given `seed` is reproducible. It returns the tuple `(permutation evidence, standard error dictionary)`. In this example the repeated scores are identical, so the standard errors are zero and the first judge always yields AB. The second judge rated B only once, so B's standard error cannot be estimated and only the singleton permutation A is generated.

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` assigns half the weight to coverage and half to accuracy by default: coverage is the number of valid candidates divided by the number of candidates in the frame, where a valid candidate has been rated at least twice. First, for each source, take the arithmetic mean of the standard errors of that source's valid candidates, denoted $\bar e_i$; then across sources take $e_{\max}=\max_i\bar e_i$ and $e_{\min}=\min_i\bar e_i$. When $e_{\max}=e_{\min}$, all sources receive accuracy 1; otherwise $p_i=(e_{\max}-\bar e_i)/(e_{\max}-e_{\min})$ (the lowest mean standard error receives accuracy 1, and the highest receives 0). Both judges have the same mean standard error, so both receive accuracy 1. The first covers two candidates, giving reliability 1. The second covers only one, giving reliability $(1/2+1)/2=0.75$. Performing left intersection in descending order of reliability, AB and A share only member A, so the result is A.

**Exercise.** Add another rating of 10 to the second judge's B. Now the two rankings are AB and BA, with reliability 1 for both. Run again after swapping the input order, and check how left intersection keeps the order from the judge placed first in the input when reliabilities tie. [Score fusion source](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

What remains unresolved is the judgment itself: the matrix records which two stations are connected, not what state a station is in; two records on the same graph can have identical vertices and edges yet different judgments, which Unit 22 takes over.

## 21.5　Related resources {#resources}

Use [Python's `itertools.permutations`](https://docs.python.org/3/library/itertools.html#itertools.permutations) to enumerate `permutations("ABC", 2)`. Encode and then decode each of the six results, and check how AB and BA differ in the matrix.

## 21.6　References {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[Next unit　Graph features and pattern reasoning](patterns.md) · [Learning path](index.md)
