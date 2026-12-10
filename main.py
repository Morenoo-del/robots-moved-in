"""The Robots Moved In — one-line joke entry.

Writes a single-line joke about robots quietly taking over everyday
life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set for
local testing). The joke text is baked in as a constant: the grader
sandbox has no network, so nothing is fetched at run time.
"""

import os
from pathlib import Path

JOKE = (
    "My robot vacuum has stopped going under the sofa and now leaves "
    "a Post-it there instead — apparently even the machines agree some "
    "messes are a lifestyle choice, not a chore."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
