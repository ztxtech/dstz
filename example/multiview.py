"""在 Han 等的六视图手写数字数据上训练证据分类头。

数据取自 hanmenghan/TMC@a3272b874686 的 `TMC ICLR/datasets/handwritten_6views.mat`。
沿用原始样本划分，仅在训练集拟合缩放参数，固定随机种子并使用 CPU。
论文及损失见 https://arxiv.org/abs/2102.02051 。
"""

import argparse
import hashlib
from pathlib import Path

import torch
from scipy.io import loadmat

from dstz import edl, use_backend


def train(dataset: Path, epochs: int = 20) -> dict:
    """训练六个线性分类头，用留出集报告融合后的准确率和不确定性。

    Args:
        dataset: 作者提供的原始 MATLAB 数据文件路径。
        epochs: 正整数训练轮数，默认 20。前十轮线性增加 KL 权重。

    Returns:
        dict: 训练和测试样本数、测试正确数、准确率、平均全集质量与多类 Brier 分数。
            每次运行将 PyTorch 随机种子设为 42，不保存参数。

    Raises:
        ValueError: 轮数无效或输入文件与指定数据版本不一致。

    Examples:
        ```python
        metrics = train(Path("handwritten_6views.mat"))
        print(metrics["accuracy"])
        ```
    """
    if epochs < 1:
        raise ValueError("至少训练一轮")
    digest = hashlib.sha256(dataset.read_bytes()).hexdigest()
    if digest != "d731ec02aaa97cf9a5826df68b0dd1e73ba61a82ba3c8f64606ba402926c885b":
        raise ValueError("请使用教程指定版本的 handwritten_6views.mat")
    data = loadmat(dataset)
    torch.manual_seed(42)
    train_views, test_views = [], []
    heads = torch.nn.ModuleList()
    for index in range(1, 7):
        samples = torch.as_tensor(data[f"x{index}_train"], dtype=torch.float64)
        held_out = torch.as_tensor(data[f"x{index}_test"], dtype=torch.float64)
        lower = samples.amin(0)
        span = samples.amax(0) - lower
        scale = torch.where(span > 0, span, torch.ones_like(span))
        train_views.append((samples - lower) / scale)
        test_views.append((held_out - lower) / scale)
        heads.append(torch.nn.Sequential(
            torch.nn.Linear(samples.shape[1], 10, dtype=torch.float64), torch.nn.Softplus()
        ))
    targets = torch.as_tensor(data["gt_train"].ravel(), dtype=torch.long) - 1
    truth = torch.as_tensor(data["gt_test"].ravel(), dtype=torch.long) - 1
    labels = torch.nn.functional.one_hot(targets, num_classes=10)
    optimizer = torch.optim.Adam(heads.parameters(), lr=0.01)
    with use_backend("torch"):
        for epoch in range(1, epochs + 1):
            for rows in torch.randperm(len(labels)).split(128):
                optimizer.zero_grad()
                views = torch.stack([head(train_views[index][rows])
                                     for index, head in enumerate(heads)], dim=1)
                loss = edl.multiview_loss(views, labels[rows], kl_weight=min(epoch / 10, 1))
                loss.mean().backward()
                optimizer.step()
        heads.eval()
        with torch.no_grad():
            views = torch.stack([head(test_views[index])
                                 for index, head in enumerate(heads)], dim=1)
            opinion = edl.dirichlet(edl.fuse_views(views))
            correct = int((opinion.probability.argmax(-1) == truth).sum())
            errors = opinion.probability - torch.nn.functional.one_hot(truth, num_classes=10)
            return {
                "train": len(labels),
                "test": len(truth),
                "correct": correct,
                "accuracy": correct / len(truth),
                "uncertainty": float(opinion.uncertainty.mean()),
                "brier": float(errors.square().sum(-1).mean()),
            }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--epochs", type=int, default=20)
    arguments = parser.parse_args()
    print(train(arguments.dataset, arguments.epochs))
