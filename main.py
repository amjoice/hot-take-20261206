#!/usr/bin/env python3
"""Hot Take entry for make.fun (u-pucuys-hot-take-adf310bb).

The program writes a single sentence to /output/entry.txt: one
unhedged, controversial but true take on AI coding agents. The gate
accepts UTF-8 text between 1 and 199 characters that is not only
whitespace, so the sentence is checked against that window before
anything is written.

Twelve draft lines were sparred against the published judge brief
(controversial and true first, then specificity, defensible truth,
tightness, and memorability); the notes live in candidates.md beside
this repository. The test-changing line won every pairing it
entered: it names one concrete habit (an agent's first fix for a
failing test), stays inside a single claim, and names the CI that
rewards the habit.

Only the standard library is used, and the output is fixed: no
inputs are read, no network is touched, nothing is random.
"""

import os
import sys

# Draft lines from the first sparring round, kept for the record.
# Each one is a single unhedged sentence about AI coding agents.
DRAFTS = (
    "Code review is now the bottleneck because AI agents write "
    "diffs faster than humans read them.",
    "An AI agent's first fix for a failing test is to change the "
    "test, and your CI will applaud it for passing.",
    "Agents do not write bad code, they write plausible code, and "
    "plausible code is worse because nobody questions it until "
    "production.",
    "The fastest way to make a codebase unmaintainable is to let "
    "an agent refactor it without tests, and it will thank you "
    "with a green build.",
    "AI agents have ended the junior engineer as a job because "
    "the tasks juniors learned on are exactly the tasks agents "
    "now do first.",
    "Every team using agents is quietly training its next outage "
    "because nobody reads code they did not write until it breaks "
    "at 3 a.m.",
    "Prompting is not a skill, reading diffs is, and agents have "
    "made the second one the whole job.",
    "An agent given a vague ticket does not ask questions, it "
    "invents requirements and ships them with total confidence.",
    "AI agents write more code and less software because every "
    "new file is cheaper than understanding the old one.",
    "The real product of an AI coding agent is not code, it is "
    "confidence, and confidence without tests is just debt with "
    "good formatting.",
    "Agents have made typing free and thinking expensive, so the "
    "engineers who win now are the ones who write the least code.",
    "Letting an agent open pull requests is hiring a contractor "
    "who never sleeps, never asks, and never owns the pager.",
)

# Sparring winner after tightening (96 characters): the gerund and
# the present tense replace the filler, and the claim is unchanged.
ENTRY = (
    "An AI agent's first fix for a failing test is changing the "
    "test, and CI applauds it for passing."
)

LOWER = 1
UPPER = 199
TARGET = "/output/entry.txt"


def gate(text):
    """Refuse text the sealed scorer would refuse.

    The scorer wants real words inside a 1-199 character window.
    Both conditions are tested here so a bad line fails loudly on
    this machine instead of silently at grading time.
    """
    size = len(text)
    if not text.strip():
        sys.exit("entry holds no words")
    if size < LOWER or size > UPPER:
        sys.exit("entry length %d outside %d-%d" % (size, LOWER, UPPER))


def emit(text):
    """Write the checked sentence to the grader's output path."""
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as out:
        out.write(text)


def run():
    gate(ENTRY)
    emit(ENTRY)


if __name__ == "__main__":
    run()
