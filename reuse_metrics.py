#!/usr/bin/env python3
"""Estimate content reuse based on snippet references in `xml/topics/*.xml`.

This portfolio estimate is intentionally conservative:
- We treat each XML line as a small content unit.
- We subtract a small constant to avoid over-penalizing tiny demo topics.

Reuse rate:
  reuse_rate = snippet_reference_count / (snippet_reference_count + max(1, total_lines - 10))

Replace this with your organization's preferred reuse metric if needed.
"""
import glob, os, re
from collections import Counter

TOPIC_GLOB = os.path.join("xml","topics","*.xml")
SNIPPET_REF_RE = re.compile(r'ref="snippets/([^"]+)"')

def main():
    refs = []
    total_lines = 0

    for path in glob.glob(TOPIC_GLOB):
        txt = open(path, "r", encoding="utf-8").read()
        total_lines += txt.count("\n") + 1
        refs += SNIPPET_REF_RE.findall(txt)

    counts = Counter(refs)
    snippet_refs = sum(counts.values())

    content_units = max(1, total_lines - 10)
    reuse_rate = snippet_refs / (snippet_refs + content_units) * 100.0

    print("Topics:", len(glob.glob(TOPIC_GLOB)))
    print("Snippet references:", snippet_refs)
    print("Estimated reuse rate: {:.0f}%".format(reuse_rate))
    print("\nTop snippets:")
    for k, v in counts.most_common(8):
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()
