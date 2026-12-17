"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny bug-report subject line to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, not only white space.
"""

import os

LINE = (
    "URGENT: App deleted my thesis after I clicked "
    "'Yes, delete my thesis' three times just to make the popups go away"
)


def main() -> None:
    text = LINE.strip()
    # Explicit gate validation: 1-200 characters, not only white space.
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1..200"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one subject line"
    text.encode("utf-8")  # must be valid UTF-8 text
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
