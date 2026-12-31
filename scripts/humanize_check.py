#!/usr/bin/env python3
"""Flag AI writing tells in a SungirlAI script. No network, no scoring claims."""
import re, sys
AI_WORDS = "delve tapestry pivotal crucial robust vibrant landscape realm testament underscore showcase leverage foster navigate embark elevate empower seamless transformative groundbreaking holistic intricate multifaceted".split()
PATTERNS = [
 ("em dash", r"\u2014"),
 ("not X it is Y staging", r"\bnot (just )?[^.]{3,40},? (it is|it\'s|but)\b"),
 ("staged run up", r"\b(here\'s the thing|let\'s dive in|let me tell you)\b"),
 ("sales language", r"\b(game[- ]changer|unlock your potential|breathtaking)\b"),
 ("chatbot line", r"\b(great question|i hope this helps|in conclusion)\b"),
 ("serves as", r"\b(serves as|stands as|boasts)\b"),
 ("experts say unnamed", r"\b(experts say|research shows)\b"),
]
def main(path):
    text = open(path, encoding="utf-8").read()
    low = text.lower(); issues = []
    for w in AI_WORDS:
        if re.search(r"\b" + w + r"\b", low): issues.append("AI word: " + w)
    for name, pat in PATTERNS:
        if re.search(pat, low): issues.append(name)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    starts = [s.strip().split()[0].lower() for s in sentences if s.strip().split()]
    for a, b, c in zip(starts, starts[1:], starts[2:]):
        if a == b == c: issues.append("same sentence opening three times: " + a); break
    print("sentences:", len(sentences), "words:", len(text.split()))
    print("\n".join("- " + i for i in issues) if issues else "No flagged tells. Read it aloud in Merina voice before recording.")
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "script.txt")
