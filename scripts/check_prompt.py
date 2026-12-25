#!/usr/bin/env python3
"""Check the numbered full-format prompts. Python 3.9+, standard library only."""

import re
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECTION = re.compile(r"^【(\d{2})\s+([^】\n]+)】[ \t]*$", re.M)
NUM = r"\d+(?:\.\d+)?"
RANGE = rf"({NUM})\s*(?:秒|s)?\s*[-–—~至]\s*({NUM})\s*(?:秒|s)"
SHOT = re.compile(rf"^【镜头\s*(\d+)\s*[｜|]\s*{RANGE}\s*[｜|]([^】\n]+)】[ \t]*$", re.M)
PHASE = re.compile(rf"^{RANGE}[，, ]", re.M)
DURATION = re.compile(rf"({NUM})\s*(?:秒|s)")
COUNT = re.compile(r"(\d+)\s*个?\s*(?:分镜|镜头|镜)")
UNRESOLVED = re.compile(r"\[cite\s*:|【待补|〔[^〕]*〕|起点–终点", re.I)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_ranges(ranges, start, end, label):
    cursor = start
    for a, b in ranges:
        require(a == cursor, f"{label}在 {cursor} 秒后不连续，下一段从 {a} 秒开始")
        require(b > a, f"{label}区间无效 {a}–{b} 秒")
        cursor = b
    require(cursor == end, f"{label}结束于 {cursor} 秒，预期 {end} 秒")


def check_prompt(text):
    sections = list(SECTION.finditer(text))
    ids = [int(m[1]) for m in sections]
    require(ids == list(range(1, 15)), f"需要按顺序给出 01–14 节，实际为 {ids}")
    require(not UNRESOLVED.search(text), "含占位符或残留的引用标记")
    bodies = {}
    for i, m in enumerate(sections):
        stop = sections[i + 1].start() if i + 1 < len(sections) else len(text)
        body = text[m.end():stop].strip()
        require(body, f"第 {m[1]} 节缺少正文")
        bodies[i + 1] = body

    duration = DURATION.search(bodies[1])
    count = COUNT.search(bodies[1])
    require(duration and count, "第 01 节应以数字声明总秒数和实际镜数")
    end, n = Decimal(duration[1]), int(count[1])
    shots = list(SHOT.finditer(bodies[10]))
    require(n > 0 and len(shots) == n, f"声明 {n} 镜，第 10 节可识别 {len(shots)} 镜")
    require(len(re.findall(r"^【镜头", text, re.M)) == n, "有镜头标题格式或位置错误")
    ranges = []
    for i, m in enumerate(shots):
        require(int(m[1]) == i + 1, f"第 {i + 1} 个镜头的编号为 {m[1]}")
        a, b = Decimal(m[2]), Decimal(m[3])
        ranges.append((a, b))
        stop = shots[i + 1].start() if i + 1 < n else len(bodies[10])
        body = bodies[10][m.end():stop].strip()
        require(body and m[4].strip(), f"镜头 {m[1]} 缺少标题或正文")
        phases = [(Decimal(x[1]), Decimal(x[2])) for x in PHASE.finditer(body)]
        if phases:
            check_ranges(phases, a, b, f"镜头 {m[1]} 内的分段")
    check_ranges(ranges, Decimal(0), end, "全片")
    return end, n


def main(paths):
    failed = False
    for path in paths:
        try:
            data = path.read_text(encoding="utf-8-sig")
            prompts = re.split(r"^---[ \t]*$", data, flags=re.M)
            for index, prompt in enumerate(prompts, 1):
                duration, count = check_prompt(prompt)
                print(f"通过  {path.name}  第 {index} 份  14 节  {count} 镜  {duration} 秒")
        except (ValueError, OSError) as err:
            print(f"未通过  {path}  {err}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    inputs = [Path(item) for item in sys.argv[1:]] or sorted((ROOT / "examples").glob("*.md"))
    if not inputs:
        sys.exit("请提供完整格式的提示词文件路径。")
    sys.exit(main(inputs))
