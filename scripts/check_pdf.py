#!/usr/bin/env python3
"""Basic QA for the generated handout PDF."""
from __future__ import annotations
import argparse, sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BANNED = [
    "AI 指导", "AI 写作教练", "教练", "Coach", "Coach’s Feedback",
    "Teacher's Edition", "Teacher’s Edition", "Sample Opening Paragraph",
    "Sample Conclusion Paragraph", "你想先练习",
]

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    args = ap.parse_args()
    try:
        import pymupdf
    except ImportError as exc:
        raise SystemExit("pymupdf is required for check_pdf.py") from exc
    p = Path(args.pdf)
    doc = pymupdf.open(p)
    text = "".join(page.get_text() for page in doc)
    print(f"pages: {len(doc)}  bytes: {p.stat().st_size}")
    print(f"starts with 题目: {text.strip().startswith('题目')}")
    print(f"contains 译：: {'译：' in text}")
    bad = [b for b in BANNED if b in text]
    print(f"banned wording: {bad if bad else 'none'}")
    low = []
    for i, page in enumerate(doc, 1):
        n = len(page.get_text().strip())
        if n < 500:
            low.append((i, n))
    print(f"near-blank pages (<500 chars): {low if low else 'none'}")
    if bad:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
