import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from contextvault import ask_local, load_corpus

def test_local_finds_deadline():
    out = ask_local("Deadline is Dec 15.\nPrize is $20,000.", "What is the deadline?")
    assert "Dec 15" in out and "local fallback" in out

def test_local_no_match():
    assert "No matching" in ask_local("hello world", "quantum physics?")

def test_load_corpus(tmp_path):
    p = tmp_path / "a.txt"; p.write_text("abc")
    assert "abc" in load_corpus([str(p)])
