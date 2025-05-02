from devlog.parser import parse_note


def test_parse_basic():
    text = "# 2025-01-02 Hello #tag1\nBody here"
    [e] = parse_note(text, path="x.md")
    assert e.date == "2025-01-02"
    assert e.title == "Hello #tag1" or e.title == "Hello"
    assert set(e.tags) >= {"tag1"}

