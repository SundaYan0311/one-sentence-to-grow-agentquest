"""One Sentence to Grow AgentQuest — entry program.

Writes exactly one sentence (216 characters) to entry.txt in the
output directory. Deterministic, no network, no randomness, no clock.
Runs as `python3 -P -s /bot/main.py` in the grader sandbox.
"""

import os
import stat

SENTENCE = (
    "Let each daily check-in reveal one piece of a seven-piece badge "
    "that only completes \u2014 and mints \u2014 on the seventh consecutive "
    "day, so a missed day visibly breaks the picture and returning is "
    "the only way to finish it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    print(SENTENCE)


if __name__ == "__main__":
    main()
