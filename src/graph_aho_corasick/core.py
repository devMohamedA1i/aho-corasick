"""Aho-Corasick multi-pattern matching in one linear pass."""

from __future__ import annotations

from collections import deque


class _Node:
    __slots__ = ("children", "fail", "outputs")

    def __init__(self):
        self.children = {}
        self.fail = None
        self.outputs = []


class AhoCorasick:
    def __init__(self, patterns=None):
        self.root = _Node()
        self.root.fail = self.root
        self.patterns = []
        self._built = False
        for pattern in patterns or []:
            self.add_pattern(pattern)

    def add_pattern(self, pattern):
        pattern = str(pattern)
        if not pattern:
            return
        self._built = False
        node = self.root
        for ch in pattern:
            node = node.children.setdefault(ch, _Node())
        if pattern not in node.outputs:
            node.outputs.append(pattern)
        if pattern not in self.patterns:
            self.patterns.append(pattern)

    def build(self):
        queue = deque()
        for child in self.root.children.values():
            child.fail = self.root
            queue.append(child)
        while queue:
            node = queue.popleft()
            for ch, child in node.children.items():
                fail_state = node.fail
                while fail_state is not self.root and ch not in fail_state.children:
                    fail_state = fail_state.fail
                child.fail = fail_state.children.get(ch, self.root)
                child.outputs = child.outputs + child.fail.outputs
                queue.append(child)
        self._built = True
        return self

    def find_all(self, text):
        if not self._built:
            self.build()
        text = str(text)
        state = self.root
        hits = []
        for i, ch in enumerate(text):
            while state is not self.root and ch not in state.children:
                state = state.fail
            state = state.children.get(ch, self.root)
            for pattern in state.outputs:
                hits.append(
                    {
                        "pattern": pattern,
                        "start": i - len(pattern) + 1,
                        "end": i + 1,
                    }
                )
        hits.sort(key=lambda h: (h["start"], h["end"]))
        return hits


def find_all(text, patterns):
    return AhoCorasick(patterns).build().find_all(text)
