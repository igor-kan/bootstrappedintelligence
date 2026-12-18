"""Toy incongruity-resolution scorer for the SSTH joke model.

Stdlib only. This is deliberately simple: it turns a setup and punchline into
token sets and computes (1) set distance as a proxy for incongruity and
(2) overlapping vocabulary as a proxy for resolution. It illustrates the shape
of the formula in the article, not a production humor model.
"""


def tokens(text):
    return {w.strip(".,!?;:\"'").lower() for w in text.split() if w.strip(".,!?;:\"'")}


def jaccard(a, b):
    return len(a & b) / len(a | b) if (a | b) else 0.0


def score(setup_a, setup_b, punchline):
    s1, s2, p = tokens(setup_a), tokens(setup_b), tokens(punchline)
    incongruity = 1.0 - jaccard(s1, s2)
    resolution = jaccard(p, s1 | s2)
    return incongruity, resolution, incongruity * resolution


if __name__ == "__main__":
    examples = [
        ("I used to be a banker", "but I lost interest", "lost interest"),
        ("Time flies like an arrow", "fruit flies like a banana", "fruit flies"),
        ("A programmer's partner says", "bring me a cup, then go to the store",
         "go to the store"),
    ]
    for a, b, p in examples:
        i, r, f = score(a, b, p)
        print(f"I={i:.2f} R={r:.2f} F~={f:.2f} | {a} / {b}")
