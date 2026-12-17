# 20　Two Spectra of a Mass Vector

!!! abstract "Chapter Highlights"
    - **Question**: Can we find coordinates in which combinations such as conjunction or symmetric difference act independently by coordinate, while the transform is invertible and its result can be restored to a mass vector?
    - **Guiding questions**: Which coordinates turn pairwise products in unnormalized conjunction into pointwise multiplication? When two spectra are multiplied pointwise and transformed back, do we obtain symmetric difference or intersection?
    - **Approach**: Conjunction multiplies entry by entry in commonality-function coordinates; symmetric difference uses the Walsh–Hadamard matrix, which is also a special case of the Fourier transform at standard frequencies.
    - **Limits**: Both constructions require an agreed atom order to arrange indices. A product of Walsh spectra—and a product of Fourier spectra at standard frequencies—corresponds to symmetric difference, not intersection.

**Chapter structure**

```mermaid
mindmap
  root((Two Spectra of a Mass Vector))
    20.1 Walsh–Hadamard Transform
      Fix an index for each atom
      The sign matrix is invertible
    20.2 Fourier frequencies
      One frequency gives two real constraints
      Grid points correspond to four rows
    20.3 Spectral product
      Conjunction uses the commonality function
      Walsh spectral product gives the symmetric difference
    Boundaries and costs
      Reordering atoms permutes the indices
      Continuous focal elements are not handled
```

### Review of Previous Material

Unit 2 changed mass into the commonality function $Q(A)=\sum_{B\supseteq A}m(B)$, summing the masses of focal elements containing $A$. In this function, unnormalized conjunction became entry-wise multiplication $Q_{\cap}(S)=Q_1(S)Q_2(S)$. In the Unit 2 example, $Q(\varnothing)=1$, $Q(\{a\})=0.9$, $Q(\{b\})=0.6$, and $Q(\{a,b\})=0.5$. Two identical, independent pieces of evidence multiply the $Q$ values entry by entry and then invert, giving mass $0.9^2-0.5^2=0.56$ for $\{a\}$ and $1-0.9^2-0.6^2+0.5^2=0.08$ for the empty set. Unit 4's conjunction pairs elements by intersection; counted over all $2^n$ subsets including the empty set and zero-mass entries, four two-atom entries require 16 pairs and eight three-atom entries require 64 pairs. Counted over non-empty focal elements, the numbers are 9 and 49 pairs. Unit 17 switched to tree nodes and Unit 18 to sampling, accepting structural assumptions or random error in exchange for scalability, respectively.

All these methods remain in coordinates organized by subset. The forward and inverse transforms of the commonality function each require $O(n2^n)$ operations, and they have not been compared with another set of invertible coordinates. Assigning each focal element a fixed index, constructing a transform from positive and negative coefficients, and determining whether pointwise multiplication in those coordinates recovers intersection or symmetric difference had not been defined before.

### Limitations of Previous Material

- **Pairing cost**: Over all subsets including the empty set and zero-mass entries, two atoms have four entries and require 16 pairings; three atoms have eight entries and require 64, multiplying the number of pairings by four for each added atom. Over non-empty focal elements, the numbers are 9 and 49.
- **Subset sums**: Reading $\operatorname{Bel}(A)$ still requires another sum over subsets of $A$.
- **Conjunction does not factorize**: $m_{\cap}(S)$ is determined by both whole tables; no formula depends only on $m_1(S)$ and $m_2(S)$.
- **Existing workarounds**: Unit 17 switched to tree nodes and Unit 18 used sampling, paying with structural assumptions or random error.
- **Commonality coordinates not compared with spectra**: Unit 2 already turned conjunction into entry-wise multiplication using the commonality function, with forward and inverse transforms each costing $O(n2^n)$, but did not place it alongside the spectral transform.

### Insights from This Unit

- **Conjunction multiplies coordinate by coordinate**: Under unnormalized conjunction, both sources contain $S$ if and only if each contains $S$, so $Q_{\cap}(S)=Q_1(S)Q_2(S)$.
- **Cost of conjunction**: $Q$ and $m$ are connected by the zeta/Möbius transform, requiring two forward transforms, one inversion (each $O(n2^n)$), and $2^n$ multiplications.
- **Symmetric difference uses a group operation**: The characters on $(\mathbb{Z}_2)^n$ are $(-1)^{|S\cap X|}$. Arranged by $(S,X)$ they form the Walsh–Hadamard matrix, which is invertible by orthogonality, and symmetric-difference convolution becomes pointwise multiplication in the spectrum.
- **The two operations act on different combinations**: A spectral product recovers $X\triangle Y$, not $X\cap Y$. When both support only $A$, the spectral product gives the empty set, while conjunction gives $A$ (20.3).

!!! important "Core Formulas"
    $$W(S)=\sum_X(-1)^{|S\cap X|}m(X),\qquad F(\omega)=\sum_X m(X)e^{-i\sum_{j\in X}\omega_j}$$

    $$Q_{\cap}(S)=Q_1(S)Q_2(S)\qquad(\text{unnormalized conjunction})$$

### Boundaries and Costs

- **Atom order**: Both transforms require an agreed atom order to arrange input indices. Reordering only permutes indices and frequency axes, and the computed result undergoes the corresponding permutation.
- **Scale growth**: Adding one atom grows the number of frequency points from $2^n$ to $2^{n+1}$, the same source of the scale problem in Units 17 and 18.
- **Number of frequency points**: A general frequency supplies two constraints, on the real and imaginary parts. Counting independent frequencies, inverting $2^n$ components requires at least $2^{n-1}$ frequencies, since for real masses negative and positive frequencies are conjugates and must not be counted twice. This is a counting lower bound; the inverse-transform interface on this page requires at least two equally spaced grid points per axis, so the standard grid $\{0,\pi\}^n$ uses all $2^n$ points.
- **Out of scope**: Discretization of continuous focal elements is not addressed here. Order and structure are not contained in set coordinates and are left to Units 21 and 22.

!!! warning "Common Pitfall"
    Entry-wise multiplication of the commonality function is what gives conjunction. A product of Walsh spectra—and of Fourier spectra on the standard frequency set $\{0,\pi\}^n$—gives symmetric-difference (XOR) convolution; a Fourier product at general frequencies is not XOR convolution. When both sides support only $A$, the Walsh-spectrum product places mass $1$ on the empty set, while conjunction places mass $1$ on $A$.

## 20.1　What the Walsh–Hadamard Transform Measures {#walshhadamard}

To place each set at one index, first fix the atom order A, B. A occupies the lowest bit and B the next bit. Store the empty set, A, B, and AB at integer indices 0, 1, 2, and 3, respectively. For each query set $S$, focal elements sharing an odd number of atoms with $S$ receive a negative sign, while those sharing an even number receive a positive sign.

$$
W(S)=\sum_X(-1)^{|S\cap X|}m(X).
$$

| Query | Empty set | A | B | AB | Weighted sum |
| --- | ---: | ---: | ---: | ---: | ---: |
| Empty set | +1 | +1 | +1 | +1 | 1 |
| A | +1 | −1 | +1 | −1 | −0.6 |
| B | +1 | +1 | −1 | −1 | −0.4 |
| AB | +1 | −1 | −1 | +1 | 0 |

```pycon
>>> import numpy as np
>>> import dstz
>>> m = [0.0, 0.3, 0.2, 0.5]
>>> spectrum = dstz.walsh_hadamard_transform(m)
>>> np.round(spectrum.tolist(), 4).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> recovered = dstz.walsh_hadamard_transform(spectrum, inverse=True)
>>> np.testing.assert_allclose(recovered.tolist(), m, rtol=0, atol=1e-12)
>>> np.round(recovered.tolist(), 4).tolist()
[0.0, 0.3, 0.2, 0.5]

```

When querying A, focal elements containing A take a negative sign and the rest take a positive sign, so $W(A)=0.2-(0.3+0.5)=-0.6$. When querying AB, the total mass of the two singletons equals the mass of AB, so $W(AB)=0$. The coefficients here represent the difference between the mass with even overlap and the mass with odd overlap.

The sign matrix $H$ is symmetric. Each row has inner product 4 with itself and 0 with any other row, so $H^2=4I$. The inverse transform performs the same additions and subtractions again and divides by 4. For general $n$, $H^2=2^n I$, so the inverse divides by $2^n$; Fourier inversion likewise depends on discrete orthogonality of equally spaced points covering a full period on each axis. Floating-point cancellation can leave residuals around $10^{-17}$, so the code checks the recovered masses with an absolute tolerance before rounding. [Cheng and Deng, Walsh–Hadamard transform](https://doi.org/10.1007/978-3-032-41960-6_30)

[![Even overlap contributes 0.2 and odd overlap contributes −0.8, giving a Walsh coefficient of −0.6.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　What One Fourier Frequency Can Recover {#fourier}

The sign table above was computed by hand query by query. Here the question is how many unknowns one frequency can determine. Let $u,v$ denote the angular frequencies of A and B, respectively, in radians. Each atom in a focal element adds its corresponding phase angle to the exponent. Since AB contains both atoms, its phase angle is $u+v$. Substituting this example's masses gives

$$
F(u,v)=0.3e^{-iu}+0.2e^{-iv}+0.5e^{-i(u+v)}.
$$

```pycon
>>> value = dstz.fourier_transform(m, [0.5, 1.0])
>>> print(f'{complex(value.item()):.4f}')
0.4067-0.8109j
>>> expected = 0.3*np.exp(-0.5j) + 0.2*np.exp(-1j) + 0.5*np.exp(-1.5j)
>>> np.testing.assert_allclose(value.item(), expected, atol=1e-12)

```

One complex number supplies only two real constraints, from its real and imaginary parts. If all four cell masses are unknown, even knowing the total mass is 1 generally does not allow them to be recovered uniquely from one frequency. Let $u$ and $v$ each be 0 or $\pi$ to obtain four frequency points. Since $e^{-i\pi}=-1$, each atom assigned $\pi$ contributes one negative sign if it appears in the focal element, so these four frequency points correspond exactly to the four rows of the table above.

The first grid axis is A and the second is B. When flattened in row-major order, the frequency $(0,\pi)$—the coefficient of B—appears after the zero frequency and before the coefficient of A. Only after transposing does the flattened order become empty set, A, B, AB. `inverse_fourier_transform` accepts the original grid directly.

```pycon
>>> grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
>>> samples = dstz.fourier_transform(m, grid)
>>> samples.real.round(4).tolist()
[[1.0, -0.4], [-0.6, 0.0]]
>>> np.testing.assert_allclose(samples.T.reshape(-1), spectrum, atol=1e-12)
>>> back = dstz.inverse_fourier_transform(samples, 2)
>>> np.testing.assert_allclose(back, m, rtol=0, atol=1e-12)

```

## 20.3　Which Combination Results from Multiplying Spectra {#_1}

Pointwise multiplication in a spectrum need not yield conjunction; first confirm which combination it corresponds to after inverse transformation. For independently drawn focal elements $X,Y$, making their intersection contain a non-empty set $S$ requires both to contain $S$. Thus the commonality function of unnormalized conjunction satisfies $Q_{\cap}(S)=Q_1(S)Q_2(S)$. For Walsh spectra, the product of two signs is

$$
(-1)^{|S\cap X|+|S\cap Y|}=(-1)^{|S\cap(X\triangle Y)|}.
$$

Atoms belonging to both $X$ and $Y$ contribute 0 or 2 to the exponent and do not change parity. Therefore the inverse transform of a Walsh-spectrum product yields the mass distribution of the symmetric difference $X\triangle Y$. If two pieces of evidence both support only A, their intersection is A and their symmetric difference is the empty set.

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

The first result has empty-set mass 1 because the symmetric difference of two identical sets is empty. `combine_vectors` computes unnormalized conjunction by default, so the second result places all mass on A. If the second piece is changed to support only B, which set receives mass 1 under symmetric difference and under intersection, respectively? Continue with the [original Fourier-transform paper](https://doi.org/10.1016/j.ins.2025.122818), the [spectral source code](../../api/math/matrix/spectral.md), and the [example with a denser grid](../matrix.md).

The cost is that spectra recognize only sets, not what lies inside a set. Both permutations $(A,B)$ and $(B,A)$ project to the support set and land on the same mass entry $\{A,B\}$; the paths “B then A” and “A then B” yield the same entry, so conflict and combination cannot read sequence. Unit 21 writes sequence into an encoding, and Unit 22 lets the same graph structure carry different judgments. They take over exactly what is lost here.

## 20.4　Related Resources {#resources}

Use [SciPy's `hadamard`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) to generate the order-4 sign matrix `H = hadamard(4)`. Arrange this chapter's masses as vector `m` in empty-set, A, B, AB order, compare `H @ m` with the hand calculation, and recover the original vector with `H @ (H @ m) / 4`.

## 20.5　References {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[Next unit　Permutation Encoding and Ranking Decisions](ranking.md) · [Learning Path](index.md)
