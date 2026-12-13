"""用解析特例、DST 决策和训练步验证证据深度学习接口。"""

import math

import numpy as np
import pytest

from dstz import Element, Evidence, edl, use_backend
from dstz.evpiece.dual import ds_rule
from dstz.evpiece.single import pignistic_probability_transformation


def test_opinion_to_dst() -> None:
    """验证均匀基率下的 BetP 等于 Dirichlet 均值，且全未知是融合单位元。

    Returns:
        None: 若遗漏全集质量或类别顺序错误则断言失败。

    Examples:
        >>> test_opinion_to_dst()
    """
    labels = ["red", "green", "blue"]
    opinion = edl.dirichlet([2, 1, 0])
    masses = edl.to_evidence([2, 1, 0], labels)
    assert masses == pytest.approx({Element({"red"}): 1 / 3, Element({"green"}): 1 / 6,
                                    Element(set(labels)): 0.5})
    decision = pignistic_probability_transformation(masses)
    assert [decision[Element(label)] for label in labels] == pytest.approx(opinion.probability)
    unknown = edl.to_evidence([0, 0, 0], labels)
    assert unknown == Evidence({Element(set(labels)): 1.0})
    assert ds_rule(masses, unknown) == masses
    assert edl.classification_loss([0, 0], [1, 0]) == pytest.approx(2 / 3)
    assert edl.classification_loss([0, 0], [1, 0], kind="log") == pytest.approx(math.log(2))


@pytest.mark.parametrize("name", ["numpy", "torch", "jax"])
def test_analytic_losses(name: str) -> None:
    """检查两个类别的解析损失、KL 屏蔽和 Student t 密度。

    Args:
        name: `numpy`、`torch` 或 `jax`，需有相应特殊函数。

    Returns:
        None: 任一后端与解析值不符时断言失败。

    Examples:
        >>> test_analytic_losses("numpy")
    """
    pytest.importorskip("scipy" if name == "numpy" else name)
    with use_backend(name):
        for kind, value in [("log", math.log(2)), ("digamma", 1.0), ("mse", 2 / 3)]:
            result = edl.classification_loss([0, 0], [1, 0], kind=kind, kl_weight=1.0)
            assert float(result) == pytest.approx(value, abs=1e-12)
        scores = [[1, 0], [0, 1]]
        targets = [[1, 0], [1, 0]]
        base = edl.classification_loss(scores, targets)
        regularized = edl.classification_loss(scores, targets, kl_weight=0.5)
        np.testing.assert_allclose(np.subtract(regularized.tolist(), base.tolist()),
                                   [0, (math.log(2) - 0.5) / 2], atol=1e-12)
        parameters = [[0, 1, 2, 1], [1, 2, 3, 4]]
        prediction = edl.regression_prediction(parameters)
        assert prediction.aleatoric.tolist() == [1, 2]
        assert prediction.epistemic.tolist() == [1, 1]
        loss = edl.regression_loss(parameters, [0, 3])
        expected = (0.5 * math.log(12 * math.pi) + 3.5 * math.log(4 / 3)
                    + math.lgamma(3) - math.lgamma(3.5) + 14)
        assert loss.tolist() == pytest.approx([math.log(8 / 3), expected], abs=1e-12)


def test_invalid_predictions() -> None:
    """拒绝无效证据、非独热标签及会意外广播的回归目标。

    Returns:
        None: 任一非法输入被接受时断言失败。

    Examples:
        >>> test_invalid_predictions()
    """
    for source in ([0], [-1, 0], [1, math.nan], [math.inf, 1]):
        with pytest.raises(ValueError):
            edl.dirichlet(source)
    for labels in ([1], [0.5, 0.5], [1, 1], [0, 0]):
        with pytest.raises(ValueError):
            edl.classification_loss([1, 2], labels)
    with pytest.raises(ValueError):
        edl.to_evidence([0, 1], ["red", "red"])
    with pytest.raises(ValueError):
        edl.classification_loss([1, 2], [1, 0], kl_weight=-1)
    for params in ([0, 1, 1, 1], [0, 0, 2, 1], [0, 1, 2, -1], [0, 1, 2]):
        with pytest.raises(ValueError):
            edl.regression_prediction(params)
    with pytest.raises(ValueError):
        edl.regression_loss([[0, 1, 2, 1]], [[0]])
    for views in ([2, 1], [[1], [2]], [[-1, 1], [2, 0]], np.empty((0, 2))):
        with pytest.raises(ValueError):
            edl.fuse_views(views)
    with pytest.raises(ValueError):
        edl.multiview_loss([[1, 2]], [0, 1])
    with pytest.raises(ValueError):
        edl.multiview_loss([[[1, 2], [1, 2]]], [0, 1])


@pytest.mark.parametrize("name", ["numpy", "torch", "jax"])
def test_multiview_fusion(name: str) -> None:
    """逐样本与稀疏 DS 组合对照，检查近全冲突和逐视图训练项。

    Args:
        name: `numpy`、`torch` 或 `jax`，使用相应后端的特殊函数。

    Returns:
        None: 类别质量、全集质量或训练目标不一致时断言失败。

    Examples:
        >>> test_multiview_fusion("numpy")
    """
    pytest.importorskip("scipy" if name == "numpy" else name)
    samples = [[[2, 0, 1], [1, 1, 2], [0, 3, 1]], [[0, 0, 0], [2, 0, 0], [0, 0, 0]]]
    classes = ["red", "green", "blue"]
    with use_backend(name):
        combined = edl.fuse_views(samples)
        assert combined.shape == (2, 3)
        assert combined[1].tolist() == [2, 0, 0]
        for index, views in enumerate(samples):
            reference = edl.to_evidence(views[0], classes)
            for view in views[1:]:
                reference = ds_rule(reference, edl.to_evidence(view, classes))
            assert edl.to_evidence(combined[index], classes) == pytest.approx(reference)
        opposing = edl.fuse_views([[1e100, 0], [0, 1e100]])
        assert edl.dirichlet(opposing).probability.tolist() == pytest.approx([0.5, 0.5])
        targets = [[1, 0, 0], [0, 1, 0]]
        losses = edl.multiview_loss(samples, targets, kl_weight=0.4)
        for index, views in enumerate(samples):
            expected = sum(float(edl.classification_loss(
                view, targets[index], kind="digamma", kl_weight=0.4
            )) for view in [*views, combined[index]])
            assert float(losses[index]) == pytest.approx(expected, abs=1e-12)


def test_multiview_gradient() -> None:
    """用中心差分检查从融合训练目标到每个视图的梯度。

    Returns:
        None: 自动求导和数值梯度不符时断言失败。

    Examples:
        >>> test_multiview_gradient()
    """
    torch = pytest.importorskip("torch")
    with use_backend("torch"):
        views = torch.tensor([[0.2, 0.7], [1.3, 0.5]], dtype=torch.float64, requires_grad=True)
        assert torch.autograd.gradcheck(
            lambda values: edl.multiview_loss(values, [1, 0], kl_weight=0.2), (views,)
        )


def test_torch_training_step() -> None:
    """对分类头和回归头各做一次真实的梯度下降更新。

    Returns:
        None: 梯度无效或更新后损失未下降时断言失败。

    Examples:
        >>> test_torch_training_step()
    """
    torch = pytest.importorskip("torch")
    with use_backend("torch"):
        for outputs in (2, 4):
            head = torch.nn.Linear(1, outputs, bias=False, dtype=torch.float64)
            torch.nn.init.constant_(head.weight, 0.2)
            optimizer = torch.optim.SGD(head.parameters(), lr=0.01)
            history = []
            for _ in range(2):
                optimizer.zero_grad()
                raw = head(torch.ones((1, 1), dtype=torch.float64))
                if outputs == 2:
                    loss = edl.classification_loss(torch.nn.functional.softplus(raw),
                                                   [[1, 0]], kl_weight=0.3)
                else:
                    loss = edl.regression_loss(edl.nig_parameters(raw), [1.0])
                history.append(loss.item())
                loss.mean().backward()
                assert torch.isfinite(head.weight.grad).all()
                optimizer.step()
            assert history[1] < history[0]


def test_jax_derivatives() -> None:
    """比较 JAX 编译后梯度与 NumPy 中心差分，并检查精度设置恢复。

    Returns:
        None: 梯度误差过大或后端设置泄露时断言失败。

    Examples:
        >>> test_jax_derivatives()
    """
    jax = pytest.importorskip("jax")
    original = jax.config.x64_enabled
    for loss, values in [
        (lambda scores: edl.classification_loss(scores, [1, 0], kl_weight=0.2),
         np.array([0.3, 0.7])),
        (lambda scores: edl.regression_loss(edl.nig_parameters(scores), 0.5),
         np.array([0.3, -0.1, 0.2, 0.6])),
    ]:
        expected = [(loss(values + step) - loss(values - step)) / 2e-5
                    for step in np.eye(values.size) * 1e-5]
        with use_backend("jax"):
            gradient = jax.jit(jax.grad(loss))(values)
            np.testing.assert_allclose(gradient, expected, rtol=1e-5, atol=1e-6)
    assert jax.config.x64_enabled == original
