"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message -- the line an AI agent leaves after a
refactor nobody asked for -- to /output/entry.txt.
"""

import os

LINE = "Replaced the login screen with one button that says trust me at 3 a.m., and somehow sign-ins are up 40% while security has filed for emotional leave."


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
