#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""终端版：在命令行里把 18 道题做完，直接打印你的光谱。

    python cli.py
"""

import sys

from quiz_core import DIMS, LABELS, QUESTIONS, RESULTS, compute, headline, share_text


def ask(index, question):
    text, hint, options = question
    print()
    print(f"  [{index + 1}/{len(QUESTIONS)}] {text}")
    if hint:
        print(f"       {hint}")
    for i, (label, _) in enumerate(options, 1):
        print(f"       {i}. {label}")
    while True:
        raw = input("  你的选择（输入序号，q 退出）：").strip().lower()
        if raw in ("q", "quit", "exit"):
            print("已退出。")
            sys.exit(0)
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return int(raw) - 1
        print("  请输入 1 - %d 之间的序号。" % len(options))


def bar(pct, width=28):
    filled = round(pct / 100 * width)
    return "█" * filled + "·" * (width - filled)


def main():
    print("=" * 58)
    print("  性取向光谱测试 · 终端版")
    print("  仅供娱乐与自我探索，不构成任何诊断。未满 20 周岁请勿参与。")
    print("=" * 58)
    if input("  我已满 20 周岁并理解以上说明（y/n）：").strip().lower() not in ("y", "yes", "是"):
        print("已退出。")
        return

    answers = []
    for i, q in enumerate(QUESTIONS):
        answers.append(ask(i, q))

    result = compute(answers)
    title, en = headline(result)

    print()
    print("=" * 58)
    print(f"  结果：{title}  ({en})")
    print(f"  {RESULTS[result['winner']]['tag']}")
    print("=" * 58)
    print()
    for key in DIMS:
        print(f"  {LABELS[key]:<12}{bar(result['pct'][key])} {result['pct'][key]:>3}%")
    print()
    side = "光谱靠异性端" if result["pos"] < 35 else ("光谱靠同性端" if result["pos"] > 65 else "光谱中间地带")
    print(f"  光谱位置：{side}（{result['pos']} / 100，0 = 异性端，100 = 同性端）")
    print()
    for para in RESULTS[result["winner"]]["body"]:
        print("  " + para)
        print()
    print("  " + RESULTS[result["winner"]]["note"].replace("<b>", "").replace("</b>", ""))
    print()
    print("  分享文案：")
    for line in share_text(result).splitlines():
        print("    " + line)
    print()


if __name__ == "__main__":
    main()
