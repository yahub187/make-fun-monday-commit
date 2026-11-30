"""Entry program for make.fun: The Monday Morning Commit Message.

Writes one single-sentence git commit message to /output/entry.txt:
the funniest plausible explanation of why production broke on Monday
morning. The line is a conventional-commit style message whose "fix"
is the confession itself -- the deploy that shipped on Friday was
pointed at the production database instead of staging, and the whole
weekend's signups landed in a table that gets wiped every Monday.
"""

import os

ENTRY_FILENAME = "entry.txt"

ENTRY_TEXT = (
    "fix: point the Friday deploy back at staging, where it was supposed "
    "to land -- prod spent the weekend taking signups into a table named "
    "test_users that the Monday cron deletes"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
