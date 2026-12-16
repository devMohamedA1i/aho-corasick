"""CLI for graph-aho-corasick."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import find_all


def build_parser():
    p = argparse.ArgumentParser(
        prog="graph-aho-corasick", description="Multi-pattern substring matching."
    )
    p.add_argument("text", nargs="?", default="ushers")
    p.add_argument("--patterns", default="he,she,her,hers")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    patterns = [p.strip() for p in args.patterns.split(",") if p.strip()]
    hits = find_all(args.text, patterns)
    print(
        json.dumps(hits, indent=2)
        if args.json
        else ", ".join(f"{h['pattern']}@{h['start']}" for h in hits) or "(none)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
