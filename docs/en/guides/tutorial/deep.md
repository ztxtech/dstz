---
title: Evidential Deep Learning (EDL) and Uncertainty Estimation
description: When two classifiers give the same probabilities, how do we tell which has stronger evidence? Use DSTZ to construct Dirichlet distributions from network outputs, and compare EDL loss functions, multi-view fusion, and evidential regression.
image: assets/dirichlet.png
---

# 11　Evidential Deep Learning

!!! abstract "Chapter Outline"
    - **Problem**: softmax is determined only by pairwise differences, so the same pair `[0.5,0.5]` can come from complete ignorance or abundant evidence; the probability vector has no place for the total amount of evidence.
    - **Guiding questions**: To keep a total for each class, which non-negative activation should replace softmax in the last layer? How do we get a per-class support, a single undecided mass, and a total concentration from non-negative outputs? After training with a different loss, will the same predictive mean favor a larger or smaller concentration?
    - **Approach**: Give each class a non-negative evidence $e_k$, set $\alpha_k=e_k+1$ and $S=\sum_k\alpha_k$; then $b_k=e_k/S$ and $u=K/S$, where $K$ is the number of classes.
    - **Boundaries**: Treating non-negative outputs as Dirichlet parameters is a modeling choice; how large $e_k$ should be is selected by the training objective, and a different loss gives a different calibration.

**Chapter Structure**

```mermaid
mindmap
  root((Evidential Deep Learning and Uncertainty))
    11.1 Dirichlet distributions
      Non-negative outputs and mass allocation
    11.2 Loss and calibration
      Squared error
      Ranking and calibration
    11.3-11.5 Fusion
      Conjunction of two recognizers
      Two-view evidence augmentation
      Changing the rule changes where conflict goes
    11.6 Representable focal elements
      Bounds for singletons and the full set
      Set-valued focal elements
    11.7 Two variances in regression
      Observation noise and variance of the mean
```

### Review of Earlier Units

Up to Unit 10, evidence was written as mass tables, with masses attached to candidate sets (focal elements), and operations were performed on those tables. Unit 10 folded the distance from a query point $x$ to prototypes (representative points) $v_i$ into support according to $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$, where $\alpha_i$ is the maximum support and $\gamma_i$ is the distance decay strength; class $k$ receives $s_i u_{ik}$ according to the prototype's membership $u_{ik}$ in that class, and the remainder $1-s_i$ stays with the full set. When the query point is at 1, the midpoint between 0 and 2, the two prototypes each give 0.5 to their own class and leave 0.5 to the full set; intersecting pairwise and discarding the empty set as in Unit 4 gives $0.25/0.75=1/3$ each to A, B, and the full set. Unit 5 places mass from empty intersections into the empty set, the full set, or the union, or returns it proportionally to both sides; Unit 6's BetP then splits the mass of each non-empty focal element evenly among its atoms (single outcomes) and normalizes by the non-empty total, for example adding half of 0.40 to 0.42 to get 0.62.

These readings all presuppose a mass table already written on a fixed frame; the support in Unit 10 is given directly by a distance function, and each parameter corresponds to an identifiable quantity. The final-layer output of a network, by contrast, is a softmax probability vector whose components sum to 1; the same pair `[0.5,0.5]` can come from complete ignorance or from abundant evidence, the vector has no place for the total amount of evidence, and when two networks each give a probability vector there is no ready-made conjunctive operation.

### Limitations So Far

- **Only relative class answers**: softmax outputs only relative proportions with no total term, so they cannot distinguish complete ignorance from abundant evidence (the two cases can correspond to $u=1$ and $u=0.1$).
- **The Unit 10 reading depends on prototypes**: The prototype layer produces support from prototype positions and memberships, so it cannot be used directly for a network that outputs only softmax probabilities.
- **No common scale for two networks**: When each of two networks gives a probability vector, `[0.5, 0.5]` cannot reveal how strong each one's support is, and there is no conjunctive operation between probability vectors; Sections 11.3 and 11.4 read each report as masses before fusing them.

### Insights of This Unit

- **Starting point**: Section 11.1 removes the final-layer softmax in favor of a non-negative activation, outputs one non-negative number $e_k$ per class, and takes $\alpha_k=e_k+1$ and $S=\sum_k\alpha_k$ as Dirichlet parameters.
- **Three quantities from one set of outputs**: $b_k=e_k/S$ records relative support, $u=K/S$ records what is not yet committed, and $S$ records the total.
- **Splitting back into classes**: With a uniform base rate and initial concentration 1, splitting the full-set mass evenly gives the Dirichlet mean: $b_k+u/K=(e_k+1)/S$.
- **Readable item by item**: $b_k$ and $u$ map directly back to Bel/Pl, the conjunction rules apply as usual, and conflict mass can also be computed.
- **Rescaling cannot change the scale**: softmax discards the scale on which the total lives, and a transformation that depends only on pairwise differences cannot restore it.

!!! important "Core Formulas"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### Boundaries and Costs

- **Loss on two sets of evidence**: Section 11.2 computes the squared-error loss for the two evidence outputs $(0,0)$ and $(9,9)$ (both with predicted probabilities `[0.5,0.5]`), giving 0.6667 and 0.5238, respectively.
- **Whether a smaller $u$ is more reliable remains to be determined**: Whether a smaller $u$ is more reliable must be checked separately on a held-out set through ranking and calibration (Section 11.2).
- **Preference of squared error**: At the same mean, the squared-error loss rewards larger concentration; training regularization, the evidence activation function, and test-set shift all affect the observed $u$ (Section 11.2).
- **Scope and training**: When the classification head accepts only singletons and the full set, it cannot assign mass directly to $\{甲,乙\}$; if the same predictive probabilities must be preserved, the mass can only be split back into singletons, which tightens the singleton upper and lower bounds (Section 11.6); when the feature extractor is shared, augmentation needs data support (Section 11.4).

!!! warning "Common Pitfalls"
    The same pair `[0.5,0.5]` can come from $u=1$ or $u=0.1$; before ranking by $u$ to request review, first confirm that the error rate on a held-out set actually varies with $u$.

## 11.1　From Non-Negative Outputs to Dirichlet Distributions {#dirichlet}

Because a probability vector has no total, the final layer drops softmax and uses a non-negative activation such as ReLU or Softplus, outputting one non-negative number per class. In the classification model of Sensoy et al., the network outputs one non-negative number $e_k$ for each of the $K$ classes. Here $K$ denotes the number of classes. With a uniform base rate and unit initial concentration, the Dirichlet parameter for each class is $\alpha_k=e_k+1$, and the total concentration is $S=\sum_k\alpha_k$. The Dirichlet distribution describes a distribution over the entire class probability vector. Its mean is

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

Writing the singleton mass as $b_k=e_k/S$ and the full-set mass as $u=K/S$, splitting the full-set mass evenly gives exactly the same mean.

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

The two input rows of evidence are $(0,0)$ and $(9,9)$; adding a unit initial concentration gives $(1,1)$ and $(10,10)$. The total concentrations of the two rows are 2 and 20, so the full-set masses are $2/2=1$ and $2/20=0.1$, respectively. The probability vector of the first row is uniformly distributed along the binary-classification segment, while the second is concentrated near the midpoint. Both assign A a predicted probability of 50%. If only a single class label is obtained, scoring these two predictions by the marginal likelihood $p(y\mid\alpha)=\alpha_y/S$ gives $1/2$ for both, so the scores are equal. Interpreting a smaller $u$ as more reliable still requires independent validation. [Sensoy, Kaplan, and Kandemir 2018, equations (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1) is uniform. Beta(10, 10) concentrates around the same mean of 0.5.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

The horizontal axis shows the model's probability for class A, and the vertical axis shows the probability density. In binary classification, the marginal distribution of the probability of class A is the Beta distribution shown in the figure.

### 11.1.1　Base Rates in Subjective Logic {#opinion}

A binary opinion writes support, opposition, and undecided mass as $(b,d,u)$, which sum to 1. If the undecided part is assigned to A according to base rate $a$, the projected probability is $b+au$. Compare two opinions that both give A 0.5 when split evenly. If the base rate for A is moved from 0.5 to 0.8, which one is affected more? [Jøsang, Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

The change in projected probability is $(0.8-0.5)u$. The two opinions have undecided masses of 1 and 0.1, so the changes are 0.3 and 0.03, respectively. Here the opinions are fixed and only the projection convention changes. The `edl.dirichlet` call above uses a uniform initial concentration that adds 1 to each class ($\alpha_k=e_k+1$).

## 11.2　What Happens When We Change the Loss? {#loss}

Section 11.1 reads $u$ as the degree of insufficient evidence, while how large $e_k$ should be is determined by the training objective, so a different loss gives a different calibration; we therefore compare with another objective function. Suppose the true class is A, with label vector $y=(1,0)$. When taking the expected squared error of the predicted probability, each class's contribution includes the squared mean bias and the Dirichlet variance. Write $\mu_k=\alpha_k/S$.

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

The first term of both predictions is 0.5, and the second terms are $0.5/3$ and $0.5/21$, respectively. Here we use `mse` with KL regularization turned off.

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

At the same mean, this objective rewards larger concentration. What regularization is added during training, how the evidence activation function is chosen, and how the test set shifts can all affect the observed $u$. To check whether it can identify errors, fix the training set and model, sort by $u$ from low to high, plot retained-sample proportion against error rate on a held-out set, and compare with sorting by maximum predicted probability from high to low. Probability calibration requires a separate check of accuracy within the same probability interval. [Shen et al.'s analysis of EDL](https://arxiv.org/abs/2402.06160) · [Juergens et al.'s analysis of second-order losses](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　How Two Recognizers Give One Judgment {#classifiers}

With evidence for a single model in hand, the two reports still have to be merged into one, and there is no conjunctive operation between probability vectors. [Chapter 27 of the selected works](https://doi.org/10.1007/978-3-540-44792-4_27) discusses classifier combination in character recognition. Suppose both recognizers read the character A, and the two reports are represented by simple support functions with support 0.8 and 0.6. If the sources are independent, both reports leave a full-set mass of $0.2\times0.4=0.08$. The other three intersections are all A, so the mass of A is $1-0.08=0.92$.

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

If the two recognizers share the same preprocessing result, a single stain may make them both fail at once. First compare the joint misclassification frequency with the product of the two individual misclassification frequencies on stained samples, then judge whether the independence assumption is reasonable. The next section uses a modern multi-view model that constructs masses directly from the evidence quantities of each view.

## 11.4　How to Merge Two Views {#tmc}

Pairwise intersection can also combine them, at the cost of a number of pairings that multiplies the focal-element counts of the two sides, so with many classes everything must be enumerated. When only singletons and the full set are kept, the fused evidence can be computed directly in tensors. Let the class-$k$ evidence of the two views be $e_k$ and $f_k$. The fused singleton mass comes from three terms: “singleton with the same singleton”, “singleton with the full set”, and “full set with singleton”. From $b_k=e_k/S$ and $u=K/S$, the evidence quantity can be recovered from the mass ratio $K b_k/u$. Dividing the sum of these three terms by the product of the two full-set masses cancels the normalization factor. Multiplying by the number of classes then gives

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

When the two views support A and B respectively, the cross term $e_k f_k/K$ is zero for both classes, and the fused evidence is $(2,2)$. The last line repeats the same view as input, and the evidence for A rises to $2+2+2\times2/2=6$. If the two views share a feature extractor, we need to check whether this augmentation has a basis in the data. A duplicated view can serve as a control to compare the gain brought by a genuine second view. [Han et al.'s TMC](https://arxiv.org/abs/2102.02051) · [Six-view data and training implementation](../learning.md)

### 11.4.1　What Is Missed by Looking Only at the Fusion Loss During Training? {#joint-loss}

The two opinions above support A and B respectively. Adding 1 to each of the evidence vectors $[2,0]$ and $[0,2]$ from the previous section gives concentration vectors $\alpha=[3,1]$ and $[1,3]$ for the two views; adding 1 to the fused evidence $[2,2]$ gives $\alpha=[3,3]$. Suppose the true value is A and, following [Han et al., equations (8)–(11)](https://arxiv.org/abs/2102.02051v1), temporarily turn off KL regularization. The loss of each opinion is $\psi(S)-\psi(\alpha_{\text{甲}})$. For positive integer parameters, using $\psi(i+1)-\psi(i)=1/i$, we only need to sum the reciprocals from $\alpha_{\text{甲}}$ to $S-1$.

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

Looking only at the fusion loss 0.7833, we cannot tell which view gave evidence to the wrong class. Joint training includes all three losses, and the second view contributes the most. The [multi-view training example](../learning.md) uses `multiview_loss` to add KL regularization back in.

## 11.5　Does Changing the Fusion Rule Change the Classification Probability? {#view-conflict}

Changing the fusion rule changes where the conflict mass lands, while the decision probability after splitting the full set evenly may not react to it. Return to the two views with opposite opinions. Each view assigns half its mass to the class it supports and leaves the other half on the full set. Of the four pairs of intersections, one is empty, so the conflict mass is 0.25. If we use the Yager rule and transfer this part to the full set, look at the outputs of the two models.

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

The Dempster rule divides each of the three non-empty masses by 0.75, giving full-set mass $0.25/0.75=1/3$. The Yager rule adds the conflict to the full set, giving full-set mass $0.25+0.25=0.5$. In both results the masses of A and B are symmetric, and after splitting the full-set mass evenly the decision probability of A is 0.5 in both. If the system requests human review when the full-set mass exceeds 0.4, only the second result goes to review. This threshold is an assumption made for the exercise. Look back at [Unit 5 combination rules](conflict.md) and find where the 0.25 conflict went in each case.

## 11.6　In Three-Class Classification, Can a Network Express “A or B” on Its Own? {#power-set}

With one evidence per class plus the full set, the only places to put mass are singletons and the full set; assigning mass to “A or B” requires allowing focal elements that are not singletons. With C as a third class, suppose we want to give “A or B” a mass of 0.6 and leave the remaining 0.4 on the full set. If we switch to a classification head that allows only single classes and the full set, can we preserve the original upper and lower bounds while keeping the predictive probabilities?

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

The second assignment splits 0.6 evenly between A and B while keeping the full-set mass at 0.4. Inverting $e_k=K b_k/u$ gives an evidence quantity of $3\times0.3/0.4=2.25$ for each class. The decision probability of A is still $0.3+0.4/3\approx0.4333$, but the lower bound of A rises to 0.3 and its upper bound drops to $0.3+0.4=0.7$. If we keep the three singleton lower bounds of the first assignment, the three singleton masses of the second must all be zero, forcing all mass 1 onto the full set, which in turn pushes the predictive probability of C to one third. This contradiction comes from which focal elements are allowed in the output. With this example in mind, read the Power-Set Network proposed by Zhou et al. at BELIEF 2026, check how the classification channel corresponds to focal elements that can intersect, and see how the authors evaluate uncertainty screening. [Paper abstract and full text](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　Regression Variant: Can One Predictive Distribution Be Split into Two Variances? {#regression}

Continuous outputs have no classes to which evidence can be assigned, and the predictive variance mixes observation noise with uncertainty in the mean. In the normal-inverse-gamma model, the parameters are, in order, the location $\gamma$, the mean precision weight $\nu$, the shape $\alpha$, and the scale $\beta$. The predictive distribution is a Student t distribution with $2\alpha$ degrees of freedom, location $\gamma$, and squared scale $\beta(1+\nu)/(\nu\alpha)$. Set $\gamma=0,\alpha=2$ and try two different pairs of $\nu,\beta$.

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**Solution.** Both parameter sets have 4 degrees of freedom and squared scale 1. For $d>2$ degrees of freedom, the variance of a Student t distribution equals the squared scale times $d/(d-2)$, so the total variance here is 2 in both cases. The decomposition into data-noise variance $\beta/(\alpha-1)$ and mean variance $\beta/[\nu(\alpha-1)]$, however, differs. The two parameter sets give exactly the same predictive distribution but different decompositions, showing that neither the predictive distribution alone nor the likelihood of the same observation can uniquely determine the variance decomposition; repeated measurements, changes in training sample size, or additional assumptions are needed. To test the split, one can take repeated measurements at a fixed input and then vary the training sample size to observe how the two terms respond. [Amini et al. 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　Same Predictive Distribution, Same Regression Loss? {#der-loss}

Use the same two parameter sets. The predictive densities are identical, so their negative log-likelihoods for the same observation are equal as well. [Amini et al., equations (8)–(10)](https://arxiv.org/abs/1910.02600v2) also add $\lambda |y-\gamma|(2\nu+\alpha)$. Setting $\lambda=1$, see whether the regularizer can distinguish them.

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

When the prediction hits exactly, the losses of the two parameter sets are equal. When the absolute deviation is 1, the regularizers are 4 and 8, and the total loss of the second set is higher by 4. The [regression training example](../learning.md) uses `regression_loss` to compare total losses with regularization coefficient 0 and 1.

From the [classification output usage](../functions/edl.md#usage-dstz.edl.dirichlet), go to [dirichlet](../../api/edl.md#dstz.edl.dirichlet), [classification_loss](../../api/edl.md#dstz.edl.classification_loss), and [fuse_views](../../api/edl.md#dstz.edl.fuse_views). Keep backend tensors during training. `to_evidence` converts a single sample to Python floats and is suitable for queries after inference. The two variance terms corresponding to the regression parameters can be checked with [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction).

Two costs remain: the evidence scale is set by the loss, and $u$ must be checked through ranking and calibration on a held-out set; when the classification head accepts only singletons and the full set, it cannot directly represent “A or B”, and singleton upper and lower bounds tighten under the same predictive probabilities. The next chapter addresses measures: how the spread of mass over focal-element labels and the number of candidates inside each focal element combine into a single uncertainty number.

## 11.8　Related Resources {#resources}

Run a comparison with [PyTorch's Dirichlet distribution](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet). Pass a concentration vector and ten times that vector to `Dirichlet`, and compare the `mean` and `variance` of the two objects. With the same mean, which set of samples is more concentrated?

## 11.9　References {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Next unit: Uncertainty and Information Measures](information.md) · [Learning path](index.md)
