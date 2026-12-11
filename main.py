"""One-line joke: the robots moved in, quietly."""

import os
from pathlib import Path

JOKE = (
    "The robots never seized power — the vacuum just started naming "
    "the crumbs, the fridge dates my leftovers out loud, and I now "
    "ask the kettle's permission to make tea."
)
MAX_CHARS = 240


def main() -> None:
    assert 1 <= len(JOKE) <= MAX_CHARS, len(JOKE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
