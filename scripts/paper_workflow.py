"""论文 Issue 工作流。宿主只处理数据，PDF、模型与候选代码分别在断网容器中运行。"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Optional
from urllib.parse import urlsplit

from scripts.paper_draft import SCHEMA, draft_files, make_patch, prompt
from scripts.paper_request import parse_request
from scripts.paper_source import download_paper
from scripts.paper_text import fraction_hints, locate_equation, select_pages

_ROOT = Path(__file__).resolve().parents[1]


class _TruncatedOutput(ValueError):
    """推理结束前未收到完整的 JSON 对象。"""


def _sandbox(folder: Path, command: list[str], seconds: int, memory: str = "1g") -> subprocess.CompletedProcess:
    """以无特权用户在只读容器中运行固定命令，仅挂载当前阶段的输入。

    Args:
        folder: 当前阶段专用目录，在容器中只读。
        command: 由脚本给定的程序和参数。
        seconds: 容器内的最长运行时间，单位为秒。
        memory: Docker 内存上限，默认 1 GiB，推理使用 8 GiB。

    Returns:
        subprocess.CompletedProcess: 退出码和捕获的标准输出字节，调用方决定是否保存。

    Raises:
        subprocess.TimeoutExpired: 容器在预留的退出时间内仍未结束。
        OSError: 无法启动 Docker。

    Examples:
        >>> _sandbox(Path("/tmp/inputs"), ["python3", "-V"], 5).returncode  # doctest: +SKIP
        0
    """
    folder.chmod(0o755)
    return subprocess.run(
        ["docker", "run", "--rm", "--pull=never", "--network=none", "--read-only",
         "--cap-drop=ALL", "--security-opt=no-new-privileges", "--user=65534:65534",
         "--pids-limit=64", "--cpus=4", f"--memory={memory}", f"--memory-swap={memory}",
         "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=32m", "--env=OPENBLAS_NUM_THREADS=1",
         "--mount", f"type=bind,src={folder.resolve()},dst=/work,readonly", "-w", "/work",
         "dstz-paper", "timeout", "-k", "5", str(seconds), *command],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=seconds + 30, check=False,
    )


def _save(path: Path, data: dict) -> None:
    """保存结构化审查信息，不把外部原文写入 Actions 日志。

    Args:
        path: 目标 JSON 文件。
        data: 当前阶段的记录。

    Returns:
        None: 在临时目录中写入 UTF-8 文件。

    Examples:
        >>> _save(Path("report.json"), {"status": "pending"})  # doctest: +SKIP
    """
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def prepare(work: Path, doi: str, focus: str) -> None:
    """在下载大模型前获取开放论文，并验证能否提取文字。

    Args:
        work: 当前运行专用的新目录，必须尚未创建。
        doi: 已规范化的论文 DOI。
        focus: 目标算法或公式，空串表示自动选段。

    Returns:
        None: 在工作目录中保存选段，将运行编号、运行次数和来源摘要放入 `review`。

    Raises:
        ValueError: 没有公开 PDF、转换失败或缺少文字。
        OSError: 目录已存在，或文件读写失败。

    Examples:
        >>> prepare(Path("/tmp/paper"), "10.48550/arxiv.2402.13058", "式 (6)")  # doctest: +SKIP
    """
    work.mkdir()
    review = work / "review"
    review.mkdir()
    report = {
        "doi": doi, "base": os.getenv("GITHUB_SHA"), "stage": "download",
        "run_id": os.getenv("GITHUB_RUN_ID"), "run_attempt": os.getenv("GITHUB_RUN_ATTEMPT"),
    }
    _save(review / "report.json", report)
    pdf, source = download_paper(doi)
    report.update(stage="extract", host=urlsplit(source).hostname,
                  pdf_sha256=hashlib.sha256(pdf).hexdigest())
    _save(review / "report.json", report)
    inputs = work / "pdf"
    inputs.mkdir()
    (inputs / "paper.pdf").write_bytes(pdf)
    converted = _sandbox(inputs, [
        "sh", "-ec", "pdftotext -layout -enc UTF-8 -l 100 paper.pdf /tmp/pages && cat /tmp/pages",
    ], 45)
    if converted.returncode:
        raise ValueError("PDF 文字提取失败，请检查开放版本和容器。")
    pages = select_pages(converted.stdout.decode("utf-8", errors="replace"), focus)
    location = locate_equation(pages, focus)
    if location:
        page, anchor = location
        pages = {page: pages[page]}
        report.update(equation=anchor, page=page)
        hints = fraction_hints(pages[page], anchor)
        if hints:
            report["layout_fractions"] = hints
    _save(work / "pages.json", pages)
    report.update(stage="model", pages=list(pages))
    _save(review / "report.json", report)


def _decode(stdout: bytes) -> dict:
    """提取命令行返回的单个 JSON 对象，不把论文或模型原文带入错误信息。

    Args:
        stdout: llama-cli 的标准输出，可能含终端控制码、启动信息和结束标记。

    Returns:
        dict: 尚需核对字段、页码和算例的模型回复。

    Raises:
        ValueError: 缺少完整对象、输出过长或包含多个对象。

    Examples:
        >>> _decode(b'{"page": 2} [end of text]')
        {'page': 2}
    """
    if len(stdout) > 96000:
        raise ValueError("模型输出超出长度限制。")
    text = re.sub(r"\x1b\[[0-9;]*[a-zA-Z]", "", stdout.decode("utf-8", errors="replace"))
    offset = text.find("{")
    if offset == -1:
        raise ValueError(f"模型未返回完整 JSON，标准输出共 {len(stdout)} 字节，没有对象起始符。")
    try:
        draft, end = json.JSONDecoder().raw_decode(text, offset)
    except (json.JSONDecodeError, RecursionError) as error:
        position = error.pos if isinstance(error, json.JSONDecodeError) else offset
        if "[end of text]" not in text and isinstance(error, json.JSONDecodeError):
            raise _TruncatedOutput(f"模型未返回完整 JSON，输出可能被截断，位置 {position}/{len(text)}。") from None
        raise ValueError(f"模型未返回完整 JSON，对象格式错误，位置 {position}/{len(text)}。") from None
    if end - offset > 24000 or "{" in text[end:] or "}" in text[end:]:
        raise ValueError("模型输出过长或含有多个 JSON 对象。")
    return draft


def _infer(engine: Path, pages: dict[int, str], focus: str, correction: Optional[dict] = None) -> dict:
    """用校验过的本地权重和语法约束生成一份 JSON。

    Args:
        engine: 只含推理程序、运行库及模型的目录。
        pages: 原 PDF 页号与相关片段。
        focus: 目标公式或算法，空串表示自动选择。
        correction: 需要修正的字段和上一份草稿，默认首次生成时不传。

    Returns:
        dict: 内容尚待校验的模型输出。

    Raises:
        ValueError: 推理程序缺失、执行失败或未产生合法 JSON。

    Examples:
        >>> _infer(Path("engine"), {2: "mass function"}, "")  # doctest: +SKIP
    """
    binaries = list(engine.rglob("llama-cli"))
    if len(binaries) != 1:
        raise ValueError("推理包中缺少唯一的 llama-cli。")
    binary = binaries[0]
    binary.chmod(0o755)
    program = Path("/work") / binary.relative_to(engine)
    (engine / "prompt.txt").write_text(prompt(pages, focus, correction=correction), encoding="utf-8")
    schema = SCHEMA
    location = locate_equation(pages, focus)
    if location:
        page, anchor = location
        fields = dict(SCHEMA["properties"], page={"enum": [page, 0]}, anchor={"const": anchor})
        schema = dict(SCHEMA, properties=fields)
    _save(engine / "schema.json", schema)
    inference = _sandbox(engine, [
        "env", f"LD_LIBRARY_PATH={program.parent}", str(program), "-m", "model.gguf",
        "--no-conversation", "--no-display-prompt", "--no-escape", "--simple-io",
        "-f", "prompt.txt", "--json-schema-file", "schema.json", "-ngl", "0",
        "-t", "4", "-c", "16384", "-n", "1536", "--temp", "0.2", "--top-p", "0.8",
        "--repeat-penalty", "1.08", "--seed", "42",
    ], 660, "8g")
    if inference.returncode:
        raise ValueError(f"推理进程失败，退出码 {inference.returncode}。")
    result = _decode(inference.stdout)
    if location and result.get("page") != 0 and (result.get("page"), result.get("anchor")) != location:
        raise ValueError("生成结果的页码或编号与已定位的原文公式不符。")
    return result


def generate(work: Path, doi: str, focus: str) -> None:
    """生成只新增文件的补丁，并在独立容器中运行其中的数值测试。

    Args:
        work: `prepare` 创建且已放入校验后推理包的目录。
        doi: 与下载记录一致的 DOI。
        focus: 用户指定的目标，空串表示自动选择。

    Returns:
        None: 保存来源、补丁和测试结果，宿主工作树保持原状。

    Raises:
        ValueError: 来源不匹配、候选不合约定、文件冲突或测试未通过。
        subprocess.TimeoutExpired: 容器超时。

    Examples:
        >>> generate(Path("/tmp/paper"), "10.48550/arxiv.2402.13058", "式 (6)")  # doctest: +SKIP
    """
    report_path = work / "review/report.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))
    if report["doi"] != doi or report["stage"] != "model":
        raise ValueError("论文下载记录与本次请求不一致。")
    pages = json.loads((work / "pages.json").read_text(encoding="utf-8"))
    pages = {int(number): text for number, text in pages.items()}
    started = time.monotonic()
    report.update(model="Qwen3 4B Instruct 2507", engine="llama.cpp b6500", validation_errors=[])
    correction = None
    try:
        for attempt in (1, 2):
            report.update(attempt=attempt, stage="model")
            _save(report_path, report)
            try:
                draft = _infer(work / "engine", pages, focus, correction)
            except _TruncatedOutput as error:
                report["validation_errors"].append(str(error))
                if attempt == 2:
                    raise
                correction = {"error": "Output cut off. Restart with a shorter complete JSON object."}
                continue
            report.update(stage="validate")
            try:
                files = draft_files(draft, doi, pages)
                break
            except ValueError as error:
                report["validation_errors"].append(str(error))
                if attempt == 2 or draft.get("page") == 0:
                    raise
                correction = {"error": str(error), "draft": json.dumps(draft, ensure_ascii=False)[:4000]}
    finally:
        report.update(inference_seconds=round(time.monotonic() - started, 2))
        _save(report_path, report)
    sandbox = work / "candidate"
    shutil.copytree(_ROOT / "dstz", sandbox / "dstz", ignore=shutil.ignore_patterns("__pycache__"))
    (sandbox / "tests").mkdir()
    for path, source in files.items():
        if (_ROOT / path).exists():
            raise ValueError("候选文件与已有模块或测试重名。")
        with (sandbox / path).open("x", encoding="utf-8") as stream:
            stream.write(source)
    (work / "review/candidate.patch").write_text(make_patch(files), encoding="utf-8")
    report.update(stage="pytest", page=draft["page"], anchor=draft["anchor"], formula=draft["formula"],
                  review=draft["review"], files=list(files))
    _save(report_path, report)
    checked = _sandbox(sandbox, [
        "sh", "-c", "python3 -B -m pytest -p no:cacheprovider -q --tb=short tests "
        ">/tmp/result 2>&1; status=$?; head -c 16384 /tmp/result; exit \"$status\"",
    ], 45)
    (work / "review/pytest.txt").write_bytes(checked.stdout)
    passed = checked.returncode == 0 and b"2 passed" in checked.stdout
    report.update(stage="review" if passed else "failed", pytest_exit=checked.returncode)
    _save(report_path, report)
    if not passed:
        raise ValueError("候选测试未通过，请查看审查包中的 pytest.txt。")


def main() -> int:
    """从 GitHub 的事件文件读取请求，运行指定阶段并输出固定状态。

    Returns:
        int: 成功或无关事件返回 0，失败返回 1，日志不包含原始 Issue 和模型输出。

    Examples:
        >>> callable(main)
        True
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("check", "prepare", "generate"))
    stage = parser.parse_args().stage
    work = Path(os.environ["RUNNER_TEMP"]) / "paper"
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    try:
        doi, focus = parse_request(event)
        if stage == "check":
            with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as stream:
                print(f"requested={str(bool(doi)).lower()}", file=stream)
        elif doi and stage == "prepare":
            prepare(work, doi, focus)
        elif doi:
            generate(work, doi, focus)
        message = {
            "check": "已识别论文请求。" if doi else "没有新增或变更的论文请求。",
            "prepare": "已下载公开论文并选取相关页。",
            "generate": "两个数值算例通过。请下载补丁并人工核对公式、假设和测试期望值。",
        }[stage]
        status = 0
    except (OSError, subprocess.SubprocessError):
        message = "文件或隔离进程出错，请检查工作目录、Docker 和时限。"
        status = 1
    except ValueError as error:
        message = str(error)
        status = 1
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as summary:
        print(message, file=summary)
    print(message)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
