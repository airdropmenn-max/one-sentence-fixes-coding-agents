#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes one system-prompt line (1-200 UTF-8 characters) to entry.txt.

The line targets a real coding-agent failure mode: hallucinated APIs --
an agent calling a function that does not exist in the installed library.
It names the exact behaviour (grep the installed library for the exact
symbol), closes the loop (say so instead of inventing it), and states the
consequence in one breath, so an agent reading it once changes what it
does on the next turn.

Stdlib only. Supports MAKEFUN_OUTPUT_DIR / MAKEFUN_INPUT_DIR and the
absolute /output / /input paths used by the grader.
"""

import os
import sys

# Candidate line, v2 (final): behaviour + check + concrete consequence,
# closed with a double-meaning callback -- "a made-up call is a made-up
# feature" (a call the agent invents, and a feature that was never real).
LINE = (
    "Before calling any API, grep the installed library for the exact "
    "symbol; if it is absent, say so instead of inventing it "
    "\u2014 a made-up call is a made-up feature."
)


def output_dir():
    """Resolve the output directory: env var first, then /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main():
    line = LINE
    if not (1 <= len(line) <= 200):
        raise SystemExit("entry line must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
