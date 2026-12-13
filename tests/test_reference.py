"""用 pybelief 0.1.0 和 reineking/pyds@30d669c58263 独立核对数值。"""

import random

import pytest

from dstz import Element, Evidence, bel, pl, q
from dstz.evpiece import (
    canonical_weights, cautious_rule, conditioning, conflict_mass, conjunctive_rule,
    disjunctive_rule, ds_rule, from_histogram, generalized_bayes, inverse_pignistic,
    pignistic_probability_transformation, plausibility_transformation, shafer_discounting,
    yager_rule,
)
from dstz.math.stat.moment import deng_entropy, nonspecificity


def test_pybelief_reference() -> None:
    """在三个原子的全部子集上逐项核对 64 对非退化质量分配。

    Returns:
        None: 绝对误差超过 `1e-12` 时报告不一致的分量。

    Examples:
        >>> test_pybelief_reference()
    """
    reference = pytest.importorskip("pybelief")
    random_source = random.Random(240213058)
    frame = ("red", "green", "blue")
    subsets = [{atom for index, atom in enumerate(frame) if mask & (1 << index)}
               for mask in range(8)]
    for _ in range(64):
        pairs = []
        for _source in range(2):
            weights = [random_source.randint(1, 100) for _mask in range(7)]
            total = sum(weights)
            masses = {mask: weight / total for mask, weight in enumerate(weights, 1)}
            source = Evidence({Element(subsets[mask]): mass for mask, mass in masses.items()})
            pairs.append((source, reference.MassFunction(frame, masses)))
        (left, first), (right, second) = pairs
        for query, expected in [(bel, first.belief), (pl, first.plausibility),
                                (q, first.commonality)]:
            for mask, subset in enumerate(subsets):
                assert query(Element(subset), left) == pytest.approx(expected(mask), abs=1e-12)
        for actual, expected in [
            (conjunctive_rule(left, right), first.combine_conjunctive(second)),
            (ds_rule(left, right), first.combine_dempster(second)),
            (yager_rule(left, right), first.combine_yager(second)),
            (conditioning(left, subsets[3]), first.condition(3)),
            (shafer_discounting(left, 0.8), first.discount(0.2)),
        ]:
            assert [actual.get(Element(subset), 0.0) for subset in subsets] == pytest.approx(
                [expected[mask] for mask in range(8)], abs=1e-12)
        for result, probabilities in [
            (pignistic_probability_transformation(left), first.pignistic()),
            (plausibility_transformation(left), first.plausibility_transform()),
            (pignistic_probability_transformation(conjunctive_rule(left, right),
                                                 normalize_conflict=True),
             first.combine_conjunctive(second).pignistic()),
        ]:
            assert {key.value: mass for key, mass in result.items()} == pytest.approx(
                probabilities, abs=1e-12)
        assert conflict_mass(left, right) == pytest.approx(first.conflict(second), abs=1e-12)
        assert nonspecificity(left) == pytest.approx(first.specificity(), abs=1e-12)
        assert deng_entropy(left) == pytest.approx(first.entropy_deng(), abs=1e-12)


def test_probability_boundaries() -> None:
    """对全冲突拒绝无定义的概率，部分冲突要求调用者显式选择。

    Returns:
        None: 不同空集约定混用时断言失败。

    Examples:
        >>> test_probability_boundaries()
    """
    empty = Evidence({Element(set()): 1.0})
    with pytest.raises(ValueError):
        pignistic_probability_transformation(empty, normalize_conflict=True)
    with pytest.raises(ValueError):
        plausibility_transformation(empty)
    partial = Evidence({Element(set()): 0.2, Element({"red", "green"}): 0.8})
    with pytest.raises(ValueError):
        pignistic_probability_transformation(partial)
    decision = pignistic_probability_transformation(partial, normalize_conflict=True)
    assert decision == {Element("red"): 0.5, Element("green"): 0.5}
    for invalid in (-0.1, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            pignistic_probability_transformation(
                Evidence({Element("red"): 1.0, Element("green"): invalid}),
                normalize_conflict=True,
            )


def test_pyds_reference() -> None:
    """对照 pyds 的合取、析取、规范权重、谨慎合取、广义贝叶斯和逆 BetP。

    Returns:
        None: 对照库和本包使用相同框架时，各子集上的质量应相符。

    Examples:
        >>> test_pyds_reference()
    """
    reference = pytest.importorskip("pyds").MassFunction
    source = random.Random(20080508)
    universe = frozenset("ABC")
    subsets = [frozenset(atom for index, atom in enumerate("ABC") if mask & (1 << index))
               for mask in range(8)]
    for _ in range(32):
        records = []
        for focal in (frozenset("AB"), frozenset("BC")):
            support = source.randint(1, 31) / 32
            masses = {focal: support, universe: 1.0 - support}
            sparse = Evidence({Element(set(key)): mass for key, mass in masses.items()})
            records.append((sparse, reference(masses)))
        (left, first), (right, second) = records
        weights = canonical_weights(left)
        for key, weight in first.weight_function().items():
            assert weights.get(Element(set(key)), 1.0) == pytest.approx(weight, abs=1e-12)
        likelihoods = {atom: source.random() for atom in "ABC"}
        probabilities = {atom: first.pignistic()[{atom}] for atom in "ABC"}
        counts = {atom: source.randint(1, 10) for atom in "ABC"}
        for actual, expected in [
            (conjunctive_rule(left, right), first.combine_conjunctive(second, normalization=False)),
            (ds_rule(left, right), first.combine_conjunctive(second)),
            (disjunctive_rule(left, right), first.combine_disjunctive(second)),
            (cautious_rule(left, right), first.combine_cautious(second)),
            (generalized_bayes(likelihoods), reference.gbt(likelihoods)),
            (inverse_pignistic(probabilities), reference.pignistic_inverse(probabilities)),
            (from_histogram(counts), reference.from_samples(counts, method="idm")),
        ]:
            assert [actual.get(Element(set(key)), 0.0) for key in subsets] == pytest.approx(
                [expected[key] for key in subsets], abs=1e-12
            )
