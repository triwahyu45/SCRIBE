#!/usr/bin/env python3
"""Check English and Indonesian copy for clichés, cadence, and hook length."""

import argparse
import json
from pathlib import Path
import re
from statistics import pvariance
import sys

CLICHES = (
    "delve", "tapestry", "unleash", "in today's fast-paced world", "game-changer",
    "di era digital ini", "tak bisa dipungkiri", "solusi komprehensif",
)
WEAK = ("and then", "dan kemudian", "lalu kemudian")
CAUSAL = ("therefore", "but", "makanya", "tapi")
WORDS = re.compile(r"[^\W_]+(?:['’-][^\W_]+)*")


def phrase_counts(text, phrases):
    counts = {}
    for phrase in phrases:
        pattern = r"(?<![\w-])" + r"\s+".join(map(re.escape, phrase.split())) + r"(?![\w-])"
        count = sum(1 for _ in re.finditer(pattern, text, re.IGNORECASE))
        if count:
            counts[phrase] = count
    return counts


def lint(text):
    hook = next((line.strip() for line in text.splitlines() if line.strip()), "")
    hook_words = len(WORDS.findall(hook))
    sentences = [len(WORDS.findall(part)) for part in re.split(r"(?<=[.!?])\s+|\n\s*\n", text)]
    lengths = [count for count in sentences if count]
    normalized = text.translate(str.maketrans({"’": "'", "‑": "-", "–": "-"}))
    cliches = phrase_counts(normalized, CLICHES)
    weak = phrase_counts(normalized, WEAK)
    causal = phrase_counts(normalized, CAUSAL)
    issues = []
    if not lengths:
        issues.append("empty-copy")
    if cliches:
        issues.append("cliche")
    if weak:
        issues.append("weak-sequential-beat")
    if len(hook) > 120 or hook_words > 20:
        issues.append("long-hook")
    return {
        "passed": not issues, "issues": issues,
        "cliches": cliches, "weak_connectors": weak, "causal_connectors": causal,
        "sentence_count": len(lengths), "sentence_word_variance": pvariance(lengths) if lengths else None,
        "hook_char_count": len(hook), "hook_word_count": hook_words,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--text")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if (args.file is None) == (args.text is None):
        parser.error("provide one file or --text")
    try:
        text = args.text if args.file is None else args.file.read_text(encoding="utf-8-sig")
    except (OSError, ValueError) as error:
        print(json.dumps({"error": str(error)}) if args.json else f"Error: {error}")
        return 1
    result = lint(text)
    if args.json:
        print(json.dumps(result))
    else:
        for key, value in result.items():
            print(f"{key}: {value}")
    return int(args.strict and not result["passed"])


if __name__ == "__main__":
    sys.exit(main())
