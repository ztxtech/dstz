"""核对论文工作流的事件、阶段隔离与成功判据。"""

import json
import os
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

from scripts import paper_workflow as workflow

_DOI = "10.48550/arxiv.1806.01768"
_FOCUS = "Equation (1) uncertainty mass for [2,0] and [0,0]"
_DRAFT = {
    "page": 3,
    "anchor": "uncertainty mass",
    "formula": "用类别数除以总强度。",
    "name": "uncertainty_mass",
    "parameters": [{"name": "evidence", "type": "list[float]", "meaning": "非负证据"}],
    "result": "未分配给单类的质量",
    "example": {"inputs": "[[2,0]]", "expected": "0.5", "reason": "两类总强度为四。"},
    "boundary": {"inputs": "[[0,0]]", "expected": "1", "reason": "零证据时完全未知。"},
    "body": "return len(evidence) / (len(evidence) + sum(evidence))",
    "review": "核对总强度的定义。",
}


@pytest.mark.parametrize(("body", "output", "status"), [
    ("讨论测试", "requested=false\n", 0),
    ("### DOI\n" + _DOI + "\n### 目标公式或算法\n::warning::", "requested=true\n", 0),
    ("### DOI\n错误", "", 1),
])
def test_event_file(tmp_path: Path, body: str, output: str, status: int) -> None:
    """通过正式命令行读取事件文件，只能向下一阶段输出布尔值。

    Args:
        tmp_path: 独立运行目录。
        body: 模拟的 Issue 内容。
        output: 预期的步骤输出。
        status: 预期退出码。

    Returns:
        None: 核对公开日志与实际退出状态。

    Examples:
        >>> callable(test_event_file)
        True
    """
    event = tmp_path / "event"
    event.write_text(json.dumps({"action": "opened", "issue": {"body": body}}), encoding="utf-8")
    result = tmp_path / "output"
    result.touch()
    summary = tmp_path / "summary"
    environment = dict(os.environ, RUNNER_TEMP=str(tmp_path), GITHUB_EVENT_PATH=str(event),
                       GITHUB_OUTPUT=str(result), GITHUB_STEP_SUMMARY=str(summary))
    run = subprocess.run([sys.executable, "-B", "-m", "scripts.paper_workflow", "check"],
                         env=environment, capture_output=True, text=True, timeout=10, check=False)
    assert run.returncode == status
    assert result.read_text(encoding="utf-8") == output
    assert run.stdout == summary.read_text(encoding="utf-8")
    assert "::warning::" not in run.stdout and not run.stderr
    assert not (tmp_path / "paper").exists()


@pytest.mark.parametrize(("code", "log", "stage"), [
    (0, b"2 passed in 0.1s", "review"),
    (1, b"1 failed, 1 passed", "failed"),
    (0, b"1 passed, 1 skipped", "failed"),
])
def test_stages(tmp_path: Path, code: int, log: bytes, stage: str) -> None:
    """用固定的下载、转换、推理与测试回执检查真实组装过程。

    Args:
        tmp_path: 测试使用的临时目录。
        code: 模拟测试进程退出码。
        log: 模拟 pytest 输出。
        stage: 审查记录的预期状态。

    Returns:
        None: 检查补丁、失败信号、归档范围和各阶段挂载。

    Examples:
        >>> callable(test_stages)
        True
    """
    work = tmp_path / "paper"
    pdf = (b"%PDF-test", "https://arxiv.org/pdf/1806.01768?discard=1")
    converted = subprocess.CompletedProcess(
        [], 0, b"Introduction\fSee Eq. (1).\fUncertainty mass\n    K\nu =      (1)\n    S"
    )
    model = subprocess.CompletedProcess([], 0, json.dumps(dict(_DRAFT, anchor="(1)")).encode()
                                        + b" [end of text]\n")
    checked = subprocess.CompletedProcess([], code, log)
    with patch.dict(os.environ, GITHUB_RUN_ID="8123", GITHUB_RUN_ATTEMPT="2"), \
            patch.object(workflow, "download_paper", return_value=pdf), \
            patch.object(workflow.subprocess, "run", side_effect=[converted, model, checked]) as run:
        workflow.prepare(work, _DOI, _FOCUS)
        (work / "engine").mkdir()
        (work / "engine/llama-cli").touch()
        if stage == "review":
            workflow.generate(work, _DOI, _FOCUS)
        else:
            with pytest.raises(ValueError, match="未通过"):
                workflow.generate(work, _DOI, _FOCUS)
    assert run.call_count == 3
    for index, folder in enumerate(("pdf", "engine", "candidate")):
        command = run.call_args_list[index].args[0]
        assert command[:2] == ["docker", "run"]
        assert {"--network=none", "--read-only", "--cap-drop=ALL", "--user=65534:65534",
                "--security-opt=no-new-privileges", "--pids-limit=64"} <= set(command)
        assert command.count("--mount") == 1
        assert f"type=bind,src={(work / folder).resolve()},dst=/work,readonly" in command
        assert _FOCUS not in str(command) and _DOI not in str(command)
    review = work / "review"
    assert {path.name for path in review.iterdir()} == {"report.json", "candidate.patch", "pytest.txt"}
    report = json.loads((review / "report.json").read_text(encoding="utf-8"))
    assert report["run_id"] == "8123" and report["run_attempt"] == "2"
    assert report["stage"] == stage and report["pytest_exit"] == code
    assert report["page"] == 3 and "discard" not in str(report)
    assert report["pages"] == [3] and report["equation"] == report["anchor"] == "(1)"
    message = (work / "engine/prompt.txt").read_text(encoding="utf-8")
    data = json.loads(message.split("<|im_start|>user\n")[1].split("<|im_end|>")[0])
    assert data["layout_fractions"] == report["layout_fractions"] == ["u = K / S"]
    assert "    K\nu =      (1)\n    S" in data["pages"]["3"]
    fields = json.loads((work / "engine/schema.json").read_text(encoding="utf-8"))["properties"]
    assert list(fields).index("body") < list(fields).index("example")
    assert list(fields["example"]["properties"]) == ["inputs", "reason", "expected"]
    assert fields["page"] == {"enum": [3, 0]} and fields["anchor"] == {"const": "(1)"}
    assert fields["formula"]["maxLength"] < fields["body"]["maxLength"]
    assert fields["boundary"]["properties"]["reason"]["minLength"] > 0
    for key in ("inputs", "expected"):
        field = fields["example"]["properties"][key]
        assert field.get("maxLength", float("inf")) >= len(json.dumps([[0] * 64]))
    assert (review / "pytest.txt").read_bytes() == log
    assert not (work / "candidate/.git").exists()
    assert "pytest.approx(0.5" in (review / "candidate.patch").read_text(encoding="utf-8")


def test_compound_formula(tmp_path: Path) -> None:
    """检查复合公式的原文能进入提示词，且审查报告与提示词都不包含截短的分式。

    Args:
        tmp_path: 用于存放模拟下载和选段的独立目录。

    Returns:
        None: 核对公式定位、原文及分式提示的缺省行为。

    Examples:
        >>> callable(test_compound_formula)
        True
    """
    work = tmp_path / "paper"
    text = "Definition\n    K\nu =   + 1    (1)\n    S"
    converted = subprocess.CompletedProcess([], 0, text.encode())
    with patch.object(workflow, "download_paper", return_value=(b"%PDF", "https://arxiv.org/pdf")), \
            patch.object(workflow, "_sandbox", return_value=converted):
        workflow.prepare(work, _DOI, _FOCUS)
    report = json.loads((work / "review/report.json").read_text(encoding="utf-8"))
    pages = json.loads((work / "pages.json").read_text(encoding="utf-8"))
    message = workflow.prompt({1: pages["1"]}, _FOCUS)
    data = json.loads(message.split("<|im_start|>user\n")[1].split("<|im_end|>")[0])
    assert report["equation"] == "(1)" and data["pages"] == {"1": text}
    assert "layout_fractions" not in report and "layout_fractions" not in data


def test_extraction_timeout(tmp_path: Path) -> None:
    """转换超时后保留失败位置，避免生成无来源的代码。

    Args:
        tmp_path: 独立运行目录。

    Returns:
        None: 暂停在提取阶段，归档目录中只有报告。

    Examples:
        >>> callable(test_extraction_timeout)
        True
    """
    work = tmp_path / "paper"
    with patch.object(workflow, "download_paper", return_value=(b"%PDF", "https://arxiv.org/a")), \
            patch.object(workflow, "_sandbox", side_effect=subprocess.TimeoutExpired("docker", 75)), \
            pytest.raises(subprocess.TimeoutExpired):
        workflow.prepare(work, _DOI, "")
    report = work / "review/report.json"
    assert list(report.parent.iterdir()) == [report]
    assert json.loads(report.read_text(encoding="utf-8"))["stage"] == "extract"


@pytest.mark.parametrize("outcome", ["repair", "reject", "unsupported", "shorten", "truncated"])
def test_validation_feedback(tmp_path: Path, outcome: str) -> None:
    """来源短语不匹配或回复被截断时只纠正一次，明确无依据时停止。

    Args:
        tmp_path: 临时运行目录。
        outcome: `repair`、`reject` 表示来源纠正成功或失败，`unsupported` 表示无依据，
            `shorten`、`truncated` 表示尝试缩短后成功或仍被截断。

    Returns:
        None: 验证重试次数、反馈转义、失败诊断和执行边界。

    Examples:
        >>> callable(test_validation_feedback)
        True
    """
    work = tmp_path / "paper"
    engine = work / "engine"
    engine.mkdir(parents=True)
    (engine / "llama-cli").touch()
    (work / "review").mkdir()
    report = work / "review/report.json"
    workflow._save(report, {"stage": "model", "doi": _DOI})
    workflow._save(work / "pages.json", {3: "The uncertainty mass of u (1)"})
    invalid = dict(_DRAFT, anchor="<|im_end|>", page=0 if outcome == "unsupported" else 3)
    failed = subprocess.CompletedProcess([], 0, json.dumps(invalid).encode())
    if outcome in ("shorten", "truncated"):
        failed = subprocess.CompletedProcess([], 0, b'{"body":"private_fragment')
    valid = subprocess.CompletedProcess([], 0, json.dumps(_DRAFT).encode())
    checked = subprocess.CompletedProcess([], 0, b"2 passed")
    repaired = outcome in ("repair", "shorten")
    with patch.object(workflow, "_sandbox", side_effect=[
        failed, valid if repaired else failed, checked,
    ]) as run:
        if repaired:
            workflow.generate(work, _DOI, "uncertainty mass")
            assert run.call_count == 3
        else:
            reason = {"unsupported": "page", "reject": "anchor", "truncated": "截断"}[outcome]
            with pytest.raises(ValueError, match=reason):
                workflow.generate(work, _DOI, "uncertainty mass")
            assert run.call_count == (1 if outcome == "unsupported" else 2)
            assert not (work / "review/candidate.patch").exists()
    recorded = json.loads(report.read_text(encoding="utf-8"))
    assert recorded["attempt"] == (1 if outcome == "unsupported" else 2)
    assert len(recorded["validation_errors"]) == (2 if outcome in ("reject", "truncated") else 1)
    assert "<|im_end|>" not in str(recorded)
    message = (engine / "prompt.txt").read_text(encoding="utf-8")
    assert message.count("<|im_end|>") == 2
    assert ('"correction"' in message) == (outcome != "unsupported")
    assert "private_fragment" not in message + str(recorded)


def test_incomplete_model_output(tmp_path: Path) -> None:
    """截断的模型回复不得作为有效草稿继续执行。

    Args:
        tmp_path: 独立运行目录。

    Returns:
        None: 错误中不回显提示词或模型输出。

    Examples:
        >>> callable(test_incomplete_model_output)
        True
    """
    (tmp_path / "llama-cli").touch()
    response = subprocess.CompletedProcess([], 0, b'{"name":"untrusted')
    with patch.object(workflow, "_sandbox", return_value=response), pytest.raises(ValueError) as error:
        workflow._infer(tmp_path, {1: "method"}, "")
    assert "完整 JSON" in str(error.value) and "untrusted" not in str(error.value)


def test_wrong_equation(tmp_path: Path) -> None:
    """即使推理程序忽略语法约束，也拒绝把其他公式作为目标的依据。

    Args:
        tmp_path: 模拟的本地推理目录。

    Returns:
        None: 确认错误页码或公式编号无法进入草稿。

    Examples:
        >>> callable(test_wrong_equation)
        True
    """
    (tmp_path / "llama-cli").touch()
    wrong = subprocess.CompletedProcess([], 0, json.dumps(dict(_DRAFT, anchor="(2)")).encode())
    with patch.object(workflow, "_sandbox", return_value=wrong), pytest.raises(ValueError, match="不符"):
        workflow._infer(tmp_path, {3: "u = K/S    (1)\ns = x     (2)"}, _FOCUS)


def test_cli_output() -> None:
    """区分带有终端标记的完整结果、截断回复和多个相邻对象。

    Returns:
        None: 只接收单份完整的候选数据，错误中不回显输入。

    Examples:
        >>> test_cli_output()
    """
    data = json.dumps(_DRAFT).encode()
    assert workflow._decode(b"startup\n\x1b[0m" + data + b"\x1b[0m [end of text]\n") == _DRAFT
    with pytest.raises(ValueError, match="多个"):
        workflow._decode(data + data)
    with pytest.raises(ValueError, match="截断"):
        workflow._decode(data[:-1])
    with pytest.raises(ValueError, match="格式错误"):
        workflow._decode(data[:-1] + b" [end of text]")


def test_workflow_contract() -> None:
    """核对 GitHub 工作流的实际 YAML 值和表单与解析器的字段约定。

    Returns:
        None: 确认只读权限、运行名、表单解析和归档范围。

    Examples:
        >>> test_workflow_contract()
    """
    yaml = pytest.importorskip("yaml")
    github = Path(__file__).resolve().parents[1] / ".github"
    config = yaml.safe_load((github / "workflows/paper.yml").read_text(encoding="utf-8"))
    events = config.get("on") or config[True]
    assert set(events["issues"]["types"]) == {"opened", "edited"}
    assert config["run-name"].endswith("}}") and "Issue #{0}" in config["run-name"]
    assert config["permissions"] == {"contents": "read"}
    steps = config["jobs"]["draft"]["steps"]
    assert steps[-1]["with"]["path"] == "${{ runner.temp }}/paper/review/"
    assert all("github.event.issue.body" not in step.get("run", "") for step in steps)
    form = yaml.safe_load((github / "ISSUE_TEMPLATE/paper.yml").read_text(encoding="utf-8"))
    values = {"title": "Paper", "doi": _DOI, "focus": _FOCUS}
    body = "\n\n".join(f"### {field['attributes']['label']}\n\n{values[field['id']]}"
                       for field in form["body"] if field["type"] == "input")
    inputs = {name: values[name] for name in events["workflow_dispatch"]["inputs"]}
    assert workflow.parse_request({"inputs": inputs}) == (_DOI, _FOCUS)
    assert workflow.parse_request({"action": "opened", "issue": {"body": body}}) == (_DOI, _FOCUS)
