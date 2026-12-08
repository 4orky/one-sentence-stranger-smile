# One sentence that makes a stranger smile — make.fun bounty
# u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
#
# The program writes one sentence (max 280 characters) to /output/entry.txt:
# one sentence meant to make a complete stranger smile.
#
# How the line was chosen (first draft):
# Twelve original candidates were hand-written against the judge's brief
# and scored 0-10 on the judge's own criteria, in the judge's order of
# weight (the list below holds thirteen entries because the winner
# appears twice: first-draft form and revised form):
#   1. smile — a complete stranger reading it smiles
#   2. warmth — genuine warmth, not a hollow compliment
#   3. wit — cleverness or a small twist that earns the smile
#   4. original — feels fresh, not a predictable or cliched line
#   5. clean — one sentence, no links, no wallet addresses
# Selection is deterministic: highest total wins, ties go to the shorter
# text. The output is byte-identical on every run.
#
# Scores below are smile / warmth / wit / original / clean, then the total.
#
# REVISION (second pass, after the first draft ran clean):
# The winning line's weak spots were two. First, "You look like someone
# who..." hedges: it guesses at the stranger instead of telling them
# something good about themselves, which softens the warmth — the judge
# weighs warmth before wit, so the compliment should be asserted, not
# guessed. Second, "the bus driver" is repeated and the second "bus" is
# dead weight sitting right before the landing word "notices".
# Revised to "You are the kind of person who still says thank you to the
# bus driver, and the driver notices": "You are" asserts the compliment,
# the redundant "bus" is cut, the tail lands faster. Smile 9 -> 10: a
# compliment stated as fact lands harder on a stranger than one hedged
# as a guess, so the total rises 45 -> 46 even though the line is one
# character longer (94 vs 93). Nothing else changed: the runners-up were
# re-read and none beats the revised line — the laugh-meeting line (44)
# has the stronger punchline but less warmth, and the judge weighs warmth
# first; the dog line (41) is warm but has no wit at all; the plot-twist
# line (42) is clever but barely warm.

CANDIDATES = [
    # 10 / 10 / 7 / 9 / 10 = 46 (REVISED winner: "You look like someone"
    # -> "You are the kind of person", second "bus" cut, see note above)
    ("You are the kind of person who still says thank you to the bus "
     "driver, and the driver notices.",
     46),
    # 9 / 10 / 7 / 9 / 10 = 45 (first-draft form of the winner)
    ("You look like someone who still says thank you to the bus driver, "
     "and the bus driver notices.",
     45),
    # 9 / 8 / 9 / 8 / 10 = 44
    ("I bet your laugh has ruined at least one serious meeting, and the "
     "meeting was better for it.",
     44),
    # 8 / 6 / 9 / 9 / 10 = 42
    ("You look like the plot twist in someone else's good day.",
     42),
    # 9 / 10 / 5 / 7 / 10 = 41
    ("Somewhere out there, a dog you haven't met yet already loves you.",
     41),
    # 8 / 6 / 8 / 8 / 10 = 40
    ("You have the exact energy of someone whose plants are somehow "
     "still alive.",
     40),
    # 8 / 8 / 7 / 7 / 10 = 40
    ("I hope your day turns out as unexpectedly good as finding money in "
     "a coat you haven't worn since winter.",
     40),
    # 8 / 9 / 6 / 7 / 10 = 40
    ("Someone, somewhere, is telling a story right now where you're the "
     "hero.",
     40),
    # 8 / 7 / 8 / 7 / 10 = 40
    ("Your smile is doing unpaid overtime making this street nicer.",
     40),
    # 8 / 8 / 7 / 6 / 10 = 39
    ("If today were a movie, you'd be the scene everyone rewinds.",
     39),
    # 8 / 9 / 5 / 7 / 10 = 39
    ("Somebody out there is having a better day just because you held a "
     "door once.",
     39),
    # 7 / 5 / 8 / 8 / 10 = 38
    ("You walk like a person who knows the Wi-Fi password everywhere.",
     38),
    # 8 / 7 / 7 / 5 / 10 = 37
    ("You have main-character energy, and today the plot is on your side.",
     37),
]

# The gate requires 1-280 characters of non-whitespace UTF-8 text.
GATE_MIN = 1
GATE_MAX = 280


def pick(candidates):
    best = None
    for text, score in candidates:
        assert GATE_MIN <= len(text) <= GATE_MAX, \
            f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The digest pins the exact bytes so a silent truncation or rewrite
    # cannot slip through unnoticed.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    expected = hashlib.sha256(line.encode("utf-8")).hexdigest()
    assert digest == expected, "entry.txt bytes differ from the chosen line"
    assert written == line, "entry.txt differs from the chosen line"
    assert GATE_MIN <= len(written.strip()) <= GATE_MAX, \
        "entry.txt outside the gate"
    assert "\n" not in written.strip(), "entry.txt must be one line"
    print(line)
    print(f"sha256: {digest} ({len(written)} chars)")


if __name__ == "__main__":
    main()
