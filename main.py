#!/usr/bin/env python3
"""Write a one-line excuse for oversleeping to entry.txt.

Design: a classic anti-snooze trick (phone stuffed in a shoe, so getting
up is forced) defeated by the sleeping self in the most literal way
possible. One picturable scene, a semicolon hinge, and a callback punch
on the final words. No snooze-negotiation, bed-hostage, cat, PM/AM or
dead-battery stock props; the joke lands only on the speaker.
"""

import os
from pathlib import Path

# Tournament winner, polished: "I'd" keeps the spoken rhythm tight, "left"
# is the concrete detail that makes the callback land, and the punch sits
# on the final words with nothing after it.
EXCUSE = (
    "I stuffed my phone in my left shoe so I'd have to get up "
    "to silence the alarm; I woke up wearing the left shoe."
)


def check(text: str) -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 120, len(text)
    text.encode("utf-8")
    # Brief: one line, setup and punch inside it, nothing after the punch.
    assert "\n" not in text and "\r" not in text
    assert text == text.strip() and "  " not in text
    assert text.isascii(), "ASCII keeps the byte tie-break small"
    assert text.endswith(".") and text.count(".") == 1
    assert "!" not in text and "?" not in text


def main() -> None:
    check(EXCUSE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
