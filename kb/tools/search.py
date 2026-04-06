#!/usr/bin/env python3
"""
Simple keyword search over wiki markdown files.

Usage:
    python tools/search.py "search terms"
    python tools/search.py "search terms" --limit 5
    python tools/search.py "search terms" --dir ../raw  # search raw sources instead

Searches all .md files in the wiki directory by default.
Ranks results by number of keyword matches (case-insensitive).
"""

import argparse
import os
import re
import sys
from pathlib import Path


def search_files(query: str, search_dir: Path, limit: int = 10) -> list[dict]:
    """Search markdown files for query terms and return ranked results."""
    terms = query.lower().split()
    results = []

    for md_file in search_dir.rglob("*.md"):
        try:
            content = md_file.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue

        content_lower = content.lower()
        score = sum(content_lower.count(term) for term in terms)

        if score > 0:
            # Extract a snippet around the first match
            first_term = next((t for t in terms if t in content_lower), None)
            snippet = ""
            if first_term:
                idx = content_lower.index(first_term)
                start = max(0, idx - 60)
                end = min(len(content), idx + len(first_term) + 60)
                snippet = content[start:end].replace("\n", " ").strip()
                if start > 0:
                    snippet = "..." + snippet
                if end < len(content):
                    snippet = snippet + "..."

            results.append({
                "file": str(md_file.relative_to(search_dir)),
                "score": score,
                "snippet": snippet,
            })

    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:limit]


def main():
    parser = argparse.ArgumentParser(description="Search wiki markdown files")
    parser.add_argument("query", help="Search terms (space-separated)")
    parser.add_argument("--limit", type=int, default=10, help="Max results (default: 10)")
    parser.add_argument("--dir", type=str, default=None, help="Directory to search (default: wiki/)")
    args = parser.parse_args()

    script_dir = Path(__file__).parent
    kb_dir = script_dir.parent

    if args.dir:
        search_dir = Path(args.dir)
        if not search_dir.is_absolute():
            search_dir = kb_dir / args.dir
    else:
        search_dir = kb_dir / "wiki"

    if not search_dir.exists():
        print(f"Error: directory not found: {search_dir}", file=sys.stderr)
        sys.exit(1)

    results = search_files(args.query, search_dir, args.limit)

    if not results:
        print("No results found.")
        return

    for r in results:
        print(f"  [{r['score']:3d}] {r['file']}")
        if r["snippet"]:
            print(f"        {r['snippet']}")
        print()


if __name__ == "__main__":
    main()
