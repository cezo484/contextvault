#!/usr/bin/env python3
"""ContextVault: long-context document intelligence with SubQ Savant."""
import os, re, sys, json, urllib.request

API_URL = os.environ.get("SUBQ_API_URL", "https://api.subq.ai/v1/chat/completions")
MODEL = os.environ.get("SUBQ_MODEL", "savant")

def load_corpus(paths):
    parts = []
    for p in paths:
        with open(p, encoding="utf-8", errors="replace") as f:
            parts.append(f"=== {p} ===\n" + f.read())
    return "\n\n".join(parts)

def ask_savant(corpus, question, api_key):
    payload = {"model": MODEL, "messages": [
        {"role": "system", "content": "Answer only from the corpus. Quote verbatim citations for every claim."},
        {"role": "user", "content": f"CORPUS:\n{corpus}\n\nQUESTION: {question}"}]}
    req = urllib.request.Request(API_URL, data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["choices"][0]["message"]["content"]

def ask_local(corpus, question):
    """Extractive fallback, labeled as such. No fabricated answer."""
    words = [w for w in re.findall(r"[a-z]{4,}", question.lower())]
    lines = [l.strip() for l in corpus.splitlines() if l.strip()]
    scored = sorted(lines, key=lambda l: -sum(w in l.lower() for w in words))
    top = [l for l in scored[:3] if any(w in l.lower() for w in words)]
    if not top:
        return "[local fallback] No matching excerpt found."
    return "[local fallback] Relevant excerpts:\n" + "\n".join(f"- {l}" for l in top)

def main(argv):
    if len(argv) >= 2 and argv[1] == "demo":
        corpus = load_corpus([os.path.join(os.path.dirname(__file__), "..", "docs", "sample.txt")])
        q = "What are the submission deadlines and prize amounts?"
    elif len(argv) >= 4 and argv[1] == "ask":
        corpus, q = load_corpus([argv[2]]), argv[3]
    else:
        print(__doc__); return 2
    key = os.environ.get("SUBQ_API_KEY")
    print(ask_savant(corpus, q, key) if key else ask_local(corpus, q))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
