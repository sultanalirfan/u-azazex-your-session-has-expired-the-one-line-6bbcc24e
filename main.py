"""One line, at most 199 characters: the expired-session notice, rewritten.

Technique: cookie-consent asymmetry. The punchline lands on the final word,
"none" — the site keeps your cookie preferences for 13 months and your work
for none of them. 101 characters, deterministic, stdlib only, no network.
"""

import os

LINE = (
    "Session expired. Log in again. We saved your cookie preferences "
    "for 13 months and your work for none."
)


def main() -> None:
    # Gate: exactly one line, 1..199 characters, never only whitespace.
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or not LINE.strip():
        raise ValueError("line breaks the 199-character one-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
