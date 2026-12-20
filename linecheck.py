"""Check a file for carriage returns."""
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    path = parser.parse_args().file
    try:
        with path.open("rb") as stream:
            count = sum(chunk.count(b"\r") for chunk in iter(lambda: stream.read(65536), b""))
    except OSError as exc:
        parser.exit(2, f"{exc}\n")
    print(f"{count} carriage return(s)")
    return int(count > 0)

if __name__ == "__main__":
    raise SystemExit(main())
