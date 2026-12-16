import json

from graph_aho_corasick import find_all
from graph_aho_corasick.cli import main


def test_classic_example():
    hits = find_all("ushers", ["he", "she", "her", "hers"])
    found = {(h["pattern"], h["start"]) for h in hits}
    assert ("she", 1) in found
    assert ("he", 2) in found
    assert ("her", 2) in found
    assert ("hers", 2) in found


def test_no_match_and_cli(capsys):
    assert find_all("abc", ["xyz"]) == []
    assert main(["ushers", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert any(h["pattern"] == "she" for h in payload)
