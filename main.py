#!/usr/bin/env python3
"""Copy the entry picture to /output/entry.png."""
import pathlib, shutil

def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    out = pathlib.Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.jpg", out)

if __name__ == "__main__":
    main()
