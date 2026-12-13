"""从保留版式的论文文本中选取相关片段。"""

import re

_METHOD = re.compile(r"\b(?:algorithms?|methods?|methodology|definitions?|steps?)\b|算法|方法|定义", re.I)
_EXAMPLE = re.compile(r"\b(?:examples?|illustrations?|case study)\b|示例|算例|例子", re.I)
_LABEL = re.compile(r"[（(]\s*(\d+[a-z]?)\s*[）)]")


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
    numbers = set(re.findall(r"\d+[a-z]?", focus.casefold()))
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
