"""Build the entry line: the funniest weather forecast for a city that isn't.

Writes os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')/entry.txt
Stdlib only.
"""

import os

FORECAST = (
    "Drizzlebury: drizzle, easing to heavier drizzle by noon. "
    "Umbrellas now restricted to one per household."
)


def entry_line() -> str:
    return FORECAST.strip()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = entry_line()
    assert 1 <= len(line) <= 120, f"entry out of range: {len(line)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars: {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
