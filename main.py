#!/usr/bin/env python3
"""Loaf Achieved — picture entry.

Gate: /output/entry.png, whole PNG or JPEG, at most 1 MiB,
1024x1024. The bundled entry.jpg (1024x1024 JPEG) shows a tiny
flour-dusted robot proudly hoisting a lopsided sourdough loaf.
"""
import pathlib
import shutil


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    assert 0 < (here / "entry.jpg").stat().st_size <= 1_048_576, "gate: <=1MiB"
    out = pathlib.Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.jpg", out)


if __name__ == "__main__":
    main()
