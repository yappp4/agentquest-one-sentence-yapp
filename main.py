#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes a single growth sentence for AgentQuest to /output/entry.txt.

The sentence pitches one concrete mechanism: a limited-edition streak
badge that rewards 7 straight daily check-ins by doubling the mint
reward for the next 3 check-ins, with the streak pinned on the profile.
It is tied to the badge and the check-in loop, not a generic call to
market harder.
"""

import os
import sys
from pathlib import Path

# The entry sentence: 154 characters, one sentence, two exact numbers
# (7-day streak, 3 boosted check-ins), one mechanism, no hedging.
SENTENCE = (
    "Earn a limited-edition badge after 7 straight daily check-ins "
    "that doubles your mint reward for the next 3 check-ins and pins "
    "your streak on your profile."
)

MAX_CHARS = 240


def repo_root() -> Path:
    """Resolve the repository root from this file, never from cwd.

    The grader runs with cwd / and the repo mounted at /bot, so
    process.cwd() would point at the wrong place. MAKEFUN_BOT_DIR
    wins when the harness sets it; otherwise this file's own path.
    """
    env_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent


def output_path() -> Path:
    """Where the sentence goes: /output/entry.txt when present."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.txt"


def validate(sentence: str) -> None:
    """Enforce the gate: UTF-8 text, 1-240 chars, not only whitespace."""
    if not sentence or not sentence.strip():
        raise ValueError("entry sentence is empty or only whitespace")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry sentence is {len(sentence)} chars, over the "
            f"{MAX_CHARS}-char cap"
        )
    sentence.encode("utf-8")


def main() -> int:
    validate(SENTENCE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write with an explicit newline-free payload, then chmod 0644 so
    # the collector (a different user) can read it. Never chmod the
    # /output directory itself.
    target.write_text(SENTENCE, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {len(SENTENCE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
