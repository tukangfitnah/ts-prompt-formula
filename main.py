#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
Deterministic, no network, no input files: the text below is the entry.
"""

# Review note (2026-12-08): bracketed [APP]/[FLOW]/[STACK] tokens are the
# formula's parameters; the RULES ban covers placeholder code shipped in the
# app, not the formula's own parameters.

import os

FORMULA = """You are a senior TypeScript engineer. Build [APP: name + one-line purpose] for [USERS]; core flows: [FLOW 1, FLOW 2]. Stack: [STACK].

RULES (non-negotiable): tsconfig strict on; no `any`, no `as`, no `!`, no @ts-ignore, no eslint-disable; every function and export fully typed; every error handled explicitly \u2014 typed Result or try/catch with a user-safe message, never swallowed, never silent; no TODO, stub, placeholder, or mock data.

TESTS: unit tests for every public function, including edge cases and failure paths; `npm run build && npm test && npm run lint` must pass with zero errors and zero warnings. A failing gate means not done \u2014 never ship around it.

VERIFY before you say shipped: run the full gate, exercise every core flow end to end, then report the commands run, their pass/fail output, and every bug found and fixed. Only then call it shipped.

VARIANT: to add [FEATURE], repeat this prompt with the new flow listed; to shrink scope, delete a flow, never a rule."""


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
