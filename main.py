#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry (resubmit).

Writes exactly one funny line (at most 280 characters) spoken by a
quantum computer to /output/entry.txt, with a local fallback.

The program holds a small pool of original candidate lines, each
built on a different corner of quantum hardware life, and picks one
with a fixed scoring rule. There is no randomness, no network use,
and no input, so every run writes the same bytes.
"""

from pathlib import Path

# Original candidate lines, each written for this entry.
# The angles are the parts of quantum computing that rarely get the
# joke: error correction needs many physical qubits voting on one
# logical answer, the no-cloning rule forbids an exact copy, the
# machine runs colder than deep space, tunnelling skips the steps in
# between, and an entangled pair answers together across any
# distance. The first obvious gags (a cat both alive and dead, a
# dating joke about uncertainty) are left out on purpose.
CANDIDATES = [
    # Sharpened after the first run: "less a supercomputer and more
    # a very cold democracy" carried two comparisons where one does
    # the work. "Less a supercomputer than a very cold democracy"
    # states the demotion in a single stroke, so the turn lands
    # faster and nothing in the line is left over.
    "I need a thousand of me to vote before I can answer anything, which makes me less a supercomputer than a very cold democracy.",
    "Physics forbids anyone from copying me exactly, which is flattering until I need a backup and have to improvise my own past.",
    "I work best colder than deep space, so yes, I did file a complaint about the office thermostat.",
    "Sometimes I reach the answer without going through any step in between, and I have learned to call that confidence.",
    "My partner qubit and I finish each other's measurements instantly across any distance, and we still cannot agree on who did the work.",
]

# Phrases that mark a turn of wit: the setup pivots and the line
# lands somewhere the reader did not expect.
TURN_MARKERS = (
    "which makes",
    "until",
    "so yes",
    "call that",
    "still cannot",
    "before i can",
)

# Concrete details a quantum computer would actually live with:
# votes, backups, thermostats, distances, answers.
CONCRETE_WORDS = (
    "vote",
    "democracy",
    "supercomputer",
    "backup",
    "thermostat",
    "deep space",
    "distance",
    "answer",
)

# Lecture voice and jargon used as a crutch. A line that needs these
# words to be funny explains the physics instead of joking about it,
# so each one costs points.
LECTURE_WORDS = (
    "physics",
    "qubit",
    "superposition",
    "entanglement",
    "schrödinger",
    "uncertainty",
)


def score(line: str) -> int:
    """Fixed score for one candidate. Higher is sharper."""
    text = line.lower()
    points = 0

    # The machine speaks for itself, curious about its own state.
    if text.startswith("i ") or text.startswith("my "):
        points += 4
    if " i " in text or " me " in text:
        points += 2

    # A pivot in the sentence earns the laugh.
    for marker in TURN_MARKERS:
        if marker in text:
            points += 2

    # Specific lived details beat abstract claims.
    for word in CONCRETE_WORDS:
        if word in text:
            points += 2

    # Jargon for its own sake does not count.
    for word in LECTURE_WORDS:
        if word in text:
            points -= 3

    # Length sweet spot: long enough for a setup and a turn, short
    # enough to land in one breath.
    length = len(line)
    if 100 <= length <= 150:
        points += 5
    elif 80 <= length < 100:
        points += 3
    elif length > 180:
        points -= 4

    # A question mark asks the reader to finish the joke.
    if line.endswith("?"):
        points -= 2

    return points


def pick() -> str:
    """Return the highest scoring candidate, ties broken by order."""
    best_line = CANDIDATES[0]
    best_score = score(best_line)
    for line in CANDIDATES[1:]:
        value = score(line)
        if value > best_score:
            best_line = line
            best_score = value
    return best_line


def validate(line: str) -> str:
    """Hold the line to the gate: one line, 1 to 280 characters."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("entry line is empty")
    if len(cleaned) > 280:
        raise ValueError(f"entry line is {len(cleaned)} characters, over the 280 cap")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def write_entry(line: str) -> list[Path]:
    """Write the line to the gate path, with a local fallback.

    The grader reads /output/entry.txt. Locally that directory may
    not be writable, so ./entry.txt is the fallback, and a copy
    beside this script is attempted on a best-effort basis.
    """
    payload = line.encode("utf-8")
    written: list[Path] = []

    gate_path = Path("/output/entry.txt")
    fallback_path = Path.cwd() / "entry.txt"
    script_path = Path(__file__).resolve().parent / "entry.txt"

    try:
        gate_path.parent.mkdir(parents=True, exist_ok=True)
        gate_path.write_bytes(payload)
        written.append(gate_path)
    except OSError:
        fallback_path.write_bytes(payload)
        written.append(fallback_path)

    try:
        if script_path not in written:
            script_path.write_bytes(payload)
            written.append(script_path)
    except OSError:
        pass

    return written


def main() -> None:
    line = validate(pick())
    written = write_entry(line)
    for path in written:
        print(f"wrote {len(line)} characters to {path}")
    print(line)


if __name__ == "__main__":
    main()
