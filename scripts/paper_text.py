"""从保留版式的论文文本中选取相关片段。"""

import re
from typing import Optional

_METHOD = re.compile(r"\b(?:algorithms?|methods?|methodology|definitions?|steps?)\b|算法|方法|定义", re.I)
_EXAMPLE = re.compile(r"\b(?:examples?|illustrations?|case study)\b|示例|算例|例子", re.I)
_NUMBER = r"(\d+(?:\.\d+)*[a-z]?)(?![\da-z]|\.\d)"
_LABEL = re.compile(rf"[（(]\s*{_NUMBER}\s*[）)]", re.IGNORECASE)
_TARGET = re.compile(rf"(?:\beq(?:uation)?s?\.?|\bformulas?|公式|式)\s*[（(]?\s*{_NUMBER}", re.IGNORECASE)
_FOLLOWING = re.compile(
    r"\s*[）)]?\s*(?:[,，、～~–—&]|(?<!\s)-|-(?!\d+\.\d)|至|到|与|和|以及|及|\b(?:and|to)\b)"
    rf"\s*第?\s*[（(]?\s*{_NUMBER}"
)


def _numbers(focus: str) -> set[str]:
    """提取搜索编号，忽略方括号中的示例向量及其他与公式无关的数字。

    Args:
        focus: 目标说明。相邻整数之间的短横线表示范围，空格后的负小数视为输入示例。

    Returns:
        set[str]: 归一化的编号集合。没有明确标记时保留普通编号搜索。

    Examples:
        >>> _numbers("Equation (2) for [4, 0]")
        {'2'}
    """
    text = focus.casefold()
    marked = set()
    for target in _TARGET.finditer(text):
        marked.add(target[1])
        following = _FOLLOWING.match(text, target.end())
        while following:
            marked.add(following[1])
            following = _FOLLOWING.match(text, following.end())
    if marked:
        return marked
    return set(re.findall(_NUMBER, re.sub(r"\[[^\]]*]", "", text)))


def locate_equation(pages: dict[int, str], focus: str) -> Optional[tuple[int, str]]:
    r"""从排版中查找明确指定的单个公式，不把正文中的交叉引用当作公式。

    Args:
        pages: PDF 页码与保留原始空白的选段。
        focus: 用户指定的算法或公式，空字符串表示自动选择。

    Returns:
        Optional[tuple[int, str]]: 唯一命中时返回页号与原文编号。无明确编号或有歧义时返回 None。

    Raises:
        ValueError: 指定了一个公式但在选段中找不到对应编号。

    Examples:
        >>> locate_equation({1: "See Eq. (9) below.", 2: "a = b    (9)"}, "式（9）")
        (2, '(9)')
    """
    target = _TARGET.search(focus)
    if not target or len(_numbers(focus)) != 1:
        return None
    matches = set()
    for number, page in pages.items():
        for line in page.splitlines():
            for label in _LABEL.finditer(line):
                if label[1].lower() != target[1].lower():
                    continue
                before, after = line[:label.start()], line[label.end():]
                if (not before.strip() or before.endswith("  ") or "=" in before) and (
                    not after.strip() or after.startswith("  ")
                ):
                    matches.add((number, " ".join(label[0].split())))
    if not matches:
        raise ValueError("选段中未定位到指定公式，请核对公式编号或改用原文方法名。")
    return next(iter(matches)) if len(matches) == 1 else None


def fraction_hints(page: str, anchor: str) -> list[str]:
    r"""从编号公式上下两行的对齐位置辨认简单分式。

    `pdftotext -layout` 可能丢失分数线。仅在等号右侧留白、上下两行的
    单个符号同列且逐一对应时给出提示。复杂分子、跨栏文字和错位排版保留原文。

    Args:
        page: 保留空格和换行的 PDF 页内选段。
        anchor: 已定位的带括号公式编号。

    Returns:
        list[str]: 供模型与审查者核对的候选分式。无法唯一辨认时返回空列表。

    Examples:
        >>> fraction_hints("    a\nx =      (7)\n    b", "(7)")
        ['x = a / b']
    """
    lines = page.splitlines()
    positions = [
        index for index, line in enumerate(lines)
        if any(" ".join(label[0].split()) == anchor for label in _LABEL.finditer(line))
    ]
    if len(positions) != 1 or not 0 < positions[0] < len(lines) - 1:
        return []
    index = positions[0]
    above = list(re.finditer(r"\S+", lines[index - 1]))
    below = list(re.finditer(r"\S+", lines[index + 1]))
    line = lines[index]
    assignments = list(re.finditer(r"\b([^\W\d_]\w{0,3})\s*=", line))
    if not len(above) == len(below) == len(assignments):
        return []
    hints = []
    for position, left in enumerate(assignments):
        top, bottom = above[position], below[position]
        if (top.start() != bottom.start() or not 0 <= top.start() - left.end() <= 4
                or line[left.end():max(top.end(), bottom.end())].strip()
                or not all(re.fullmatch(r"\w{1,4}", token[0]) for token in (top, bottom))):
            return []
        hints.append(f"{left[1]} = {top[0]} / {bottom[0]}")
    return hints


def select_pages(text: str, focus: str) -> dict[int, str]:
    r"""按目标选取论文片段，保留原始页码。

    Args:
        text: pdftotext -layout -enc UTF-8 输出的文本，页间以换页符分隔。
        focus: 算法名或公式编号，空字符串表示优先选方法和例子。

    Returns:
        dict[int, str]: 从 1 起算的页码及页内原文，总长至多 9500 字符。

    Raises:
        ValueError: 所有页面均无可读文字。

    Examples:
        >>> select_pages("\fA = B    (6)\f", "公式 (6)")
        {2: 'A = B    (6)'}
    """
    numbers = _numbers(focus)
    terms = set(re.findall(r"[^\W\d_]+", focus.casefold())) - {
        "eq", "equation", "formula", "公式", "式", "and", "the", "of",
    }
    candidates = []
    pages = [page.strip() for page in text.split("\f")]
    for number, page in enumerate(pages, 1):
        for start in range(0, len(page), 1500):
            part = page[start:start + 2300]
            if not any(char.isalpha() for char in part):
                continue
            folded = part.casefold()
            labels = set()
            references = set()
            for match in _LABEL.finditer(folded):
                if match[1] in numbers:
                    references.add(match[1])
                    tail = folded[match.end():].partition("\n")[0]
                    if folded[:match.start()].endswith("  ") or not tail.strip():
                        labels.add(match[1])
            score = 100 * len(labels) + 30 * len(references)
            if numbers.intersection(re.findall(r"(?:algorithm|算法)\s*(\d+)", folded)):
                score += 50
            score += 10 * sum(term in folded for term in terms)
            score += 3 * bool(_METHOD.search(part)) + 4 * bool(_EXAMPLE.search(part))
            candidates.append((-score, number, start))
            if start + 2300 >= len(page):
                break
    if not candidates:
        raise ValueError("论文中没有可读文字。")

    remaining = 9500
    selected: dict[int, dict[int, str]] = {}
    for _, number, start in sorted(candidates):
        if any(abs(start - pos) < 2300 for pos in selected.get(number, {})):
            continue
        separator = 3 if number in selected else 0
        end = start + min(2300, remaining - separator)
        part = pages[number - 1][start:end].strip()
        if part:
            selected.setdefault(number, {})[start] = part
            remaining -= len(part) + separator
        if remaining < 300:
            break
    return {
        number: "\n…\n".join(parts[pos] for pos in sorted(parts))
        for number, parts in sorted(selected.items())
    }
