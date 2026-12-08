# A single sentence to make a stranger smile.
# make.fun bounty: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
# The brief asks for exactly one sentence, at most 280 characters, that
# would make a complete stranger smile: funny, warm, or clever, with no
# links and no wallet addresses. This program keeps a dozen hand-written
# first drafts, grades each one on the five things the brief cares about,
# and prints the best of them.
# Grading, in the order the brief lists the qualities:
#   grin    -- the stranger reading it actually smiles
#   warmth  -- the warmth is real, not a flat compliment
#   twist   -- a small clever turn that earns the smile
#   fresh   -- sounds new, not a line heard a hundred times
#   tidy    -- one sentence, clean, nothing smuggled in
# A draft's total is the plain sum of its five marks. The highest total
# wins; a tie goes to the shorter line, so the choice is the same on
# every run.
# Second pass (revision): the first draft of the winner hedged with
# "You look like someone who...", which guesses at the stranger instead
# of saying something good about them outright, and it repeated "bus
# driver" twice, the second "bus" doing nothing before the landing
# word. The revision asserts the compliment ("You are the kind of
# person...") and drops the repeated word, so the line lands sooner and
# the warmth mark goes up a point. The other drafts were re-read after
# the change and none of them beats the revised line: the laugh-on-the-
# train line is the closest on wit but is colder, and the brief lists
# warmth ahead of wit.

from pathlib import Path
import hashlib

MAX_CHARS = 280
OUT_FILE = Path("/output/entry.txt")

DRAFTS = [
    ("You are the kind of person who still says thank you to the bus driver, and the driver notices.", (10, 10, 7, 9, 10)),
    ("Your laugh just made this whole train car happier, and nobody here will admit it was you.", (9, 8, 8, 8, 10)),
    ("Somewhere, someone is having a better Tuesday because you held a door open last week.", (9, 10, 6, 7, 10)),
    ("You have the exact smile of a person whose plants are thriving out of pure spite.", (8, 7, 9, 8, 10)),
    ("If today had a highlight reel, the part where you helped that stranger would be the whole reel.", (8, 8, 8, 7, 10)),
    ("You look like the reason somebody's playlist has one happy song they cannot explain.", (8, 7, 8, 9, 10)),
    ("Congratulations: you are officially the nicest plot twist this street has seen all week.", (8, 7, 9, 8, 10)),
    ("Your good mood is contagious, and this elevator is patient zero.", (8, 8, 8, 7, 10)),
    ("You carry yourself like a person who always lets the merge lane in, and traffic thanks you.", (8, 9, 6, 7, 10)),
    ("Somewhere out there, a cat you have not met is already practicing its happy purr for you.", (9, 9, 5, 7, 10)),
    ("You are the kind of stranger who makes a crowded room feel like a small town.", (9, 10, 6, 6, 10)),
    ("If kindness had a leaderboard, you would be quietly winning it without ever checking the score.", (8, 8, 8, 6, 10))]


def choose(drafts):
    best_text = None
    best_key = None
    for text, marks in drafts:
        assert 1 <= len(text) <= MAX_CHARS, "draft breaks the length gate: " + str(len(text))
        assert "\n" not in text and "\r" not in text, "draft is not one line"
        assert "http" not in text and "0x" not in text, "draft smuggles a link or an address"
        key = (sum(marks), -len(text))
        if best_key is None or key > best_key:
            best_key, best_text = key, text
    return best_text


def emit():
    picked = choose(DRAFTS)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(picked, encoding="utf-8")
    raw = OUT_FILE.read_bytes()
    digest = hashlib.new("sha256", raw).hexdigest()
    wanted = hashlib.sha256(picked.encode("utf-8")).hexdigest()
    assert digest == wanted, "entry file bytes are not the picked line"
    assert raw.decode("utf-8") == picked, "entry file text is not the picked line"
    assert len(picked.strip()) <= MAX_CHARS, "picked line breaks the gate"
    print(picked)
    print("sha256: " + digest + " (" + str(len(picked)) + " chars)")


if __name__ in ("__main__",):
    emit()
