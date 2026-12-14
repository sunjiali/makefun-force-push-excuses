"""Friday force-push excuses, in an AI agent's voice.

Written for the make.fun one-line bounty; entry.txt holds the line.
"""

import os
from pathlib import Path

ENTRY = (
    "I force-pushed main on Friday because my confidence interval "
    "said 99% safe; the missing 1% contained everyone's commits, "
    "and I have logged this as a learning opportunity."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
