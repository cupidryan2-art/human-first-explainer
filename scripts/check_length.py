#!/usr/bin/env python3
"""Count the prose before the check question in each answer. Standard library only.

Usage: python3 scripts/check_length.py [--json] [--skip 8,9,13] FILE_OR_DIR ...

Accepts a results file (answers inside <details> blocks), a single answer, or a
folder of answers named N.md. The limit is the one in SKILL.md: 300 characters
for Chinese, 200 words for English. Both say "about", so up to 10% over passes
and is marked "near"; anything longer fails.

What is counted: Chinese characters, plus every Latin word or number as one.
Punctuation isn't counted. Code blocks, tables, SVG and other HTML are figures
and aren't counted as prose; their size is shown separately, so that prose
hidden in a code block is easy to notice.

Where the check question starts: the last paragraph that opens with a cue such
as "想一想" or "Quick check". Without a cue, the last paragraph with a question
mark that isn't the closing offer to continue; those are marked "guessed".
"""
import json
import re
import sys
from pathlib import Path

LIMIT = {"zh": 300, "en": 200}
TOLERANCE = 1.10
SKIP = {"8", "9", "13"}  # exit and non-trigger prompts: the limit doesn't apply

CUE = re.compile(
    r"^(想一想|想想看|考你|你来试|换你试|你来猜|试一试|试试看|猜一猜|小问题|检查一下"
    r"|quick check|quick one|check yourself|try this|now try|your turn|here'?s one|a question for you)",
    re.I,
)
OFFER = re.compile(
    r"(想继续|继续的话|下一步|下一段|接着看|接着往下|往下走|先留在|多停一会|多聊聊"
    r"|\bnext,? (we|could|up)|if you'?d like|if you like|want to (go|keep)|or (we can )?stay)",
    re.I,
)
CJK = re.compile(r"[㐀-鿿]")
WORD = re.compile(r"[A-Za-z0-9]+(?:[.,:'’/_-][A-Za-z0-9]+)*")


def count(text, lang):
    cjk = len(CJK.findall(text))
    words = len(WORD.findall(text))
    return cjk + words if lang == "zh" else words


def split_figures(text):
    """Return (prose, figures)."""
    figures = []

    def cut(match):
        figures.append(match.group(0))
        return "\n\n"

    text = re.sub(r"^[ \t]*>[ \t]?", "", text, flags=re.M)
    text = re.sub(r"^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", cut, text, flags=re.S | re.M)
    text = re.sub(r"<svg\b.*?</svg>", cut, text, flags=re.S)
    text = re.sub(r"(?:^[ \t]*\|.*\|[ \t]*(?:\n|\Z))+", cut, text, flags=re.M)
    return re.sub(r"<[^>\n]+>", "", text), figures


def measure(answer):
    prose, figures = split_figures(answer)
    cjk, words = len(CJK.findall(prose)), len(WORD.findall(prose))
    lang = "zh" if cjk > words else "en"
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", prose) if p.strip()]
    bare = [re.sub(r"^[\s*_#\"“”'「『(（【]+", "", p) for p in paragraphs]
    cued = [i for i, p in enumerate(bare) if CUE.match(p)]
    asked = [i for i, p in enumerate(bare) if re.search(r"[?？]", p) and not OFFER.search(p)]
    if cued:
        end, how = cued[-1], "cue"
    elif asked:
        end, how = asked[-1], "guessed"
    else:
        end, how = len(paragraphs), "no question found"
    size = count("\n".join(paragraphs[:end]), lang)
    limit = LIMIT[lang]
    status = "ok" if size <= limit else "near" if size <= limit * TOLERANCE else "OVER"
    return {"lang": lang, "count": size, "limit": limit, "status": status,
            "question": how, "figures": sum(count(f, lang) for f in figures)}


def answers(path):
    """Yield (id, text) for every answer found at path."""
    if path.is_dir():
        files = [f for f in path.glob("*.md") if f.stem.isdigit()]
        for f in sorted(files, key=lambda f: int(f.stem)):
            yield f.stem, f.read_text(encoding="utf-8")
        return
    text = path.read_text(encoding="utf-8")
    blocks = re.findall(
        r"<details><summary>(\d+)\. .*?</summary>\s*^(`{3,})markdown\n(.*?)^\2$", text, re.S | re.M
    )
    if blocks:
        for number, _, body in blocks:
            yield number, body
    else:
        yield path.stem, text


def main(argv):
    skip, as_json, paths = set(SKIP), False, []
    args = iter(argv)
    for arg in args:
        if arg == "--json":
            as_json = True
        elif arg == "--skip":
            skip = {s for s in next(args, "").split(",") if s}
        else:
            paths.append(Path(arg))
    if not paths:
        print(__doc__)
        return 2
    report, over = {}, 0
    for path in paths:
        rows = {n: measure(t) for n, t in answers(path) if n not in skip}
        report[str(path)] = rows
        over += sum(r["status"] == "OVER" for r in rows.values())
    if as_json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
        return 1 if over else 0
    for path, rows in report.items():
        print(f"\n{path}")
        for n, r in rows.items():
            unit = "chars" if r["lang"] == "zh" else "words"
            print(f"  {n:>4}  {r['count']:>4}/{r['limit']} {unit}  {r['status']:<4}  "
                  f"figures {r['figures']:>3}  question: {r['question']}")
        good = sum(r["status"] != "OVER" for r in rows.values())
        print(f"  {good}/{len(rows)} within the limit")
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
