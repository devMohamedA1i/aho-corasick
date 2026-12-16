# graph-aho-corasick

Linear-time Aho–Corasick multi-pattern matcher reporting every occurrence (with suffix overlaps) in one pass. A Python package for graph algorithms, solvers, and knowledge graphs that runs locally, with a test suite designed to pass completely offline.

## Problem

Scanning text per keyword is quadratic bait. Failure links let one pass find all patterns, including suffix-nested matches like he/she/hers.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Classic overlapping example:

```bash
graph-aho-corasick ushers --json
```

3. Custom patterns:

```bash
graph-aho-corasick "the quick brown fox" --patterns "quick,fox,own"
```

## Architecture

Patterns build a trie; BFS sets failure links and merges output sets so walking each character reports all ending matches. Start indices derive from pattern lengths.

## Usage

```python
from graph_aho_corasick import find_all

print(find_all("ushers", ["he", "she"]))
```

CLI flags: positional `text`, `--patterns a,b,c`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
