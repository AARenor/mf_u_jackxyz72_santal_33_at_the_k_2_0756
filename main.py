import os
import sys
from pathlib import Path

TEXT = "100g is weight, not volume; use a scale. Sandalwood 20g, cardamom 2g, iris 8g, violet 1g, ambrox 4g, leather 6g, papyrus 2g, cedar 5g, jojoba 52g. Stir; macerate 7 days dark; cure 14 days. Patch-test a small skin area for 24h before wider use."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
