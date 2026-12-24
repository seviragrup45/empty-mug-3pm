"""Write the make.fun competition entry for Empty Mug, 3 PM: The Refill Text."""

import os
from pathlib import Path

MAX_CHARS = 158

ENTRY = (
    "2:19, 2:38, 2:56 PM. Three times you tilted me hoping a drop grew back. "
    "It didn't. Refill me. I can't watch a 4th."
)


def check_entry(message: str) -> str:
    """Ensure the entry is a single non-blank line of at most MAX_CHARS characters."""
    if not isinstance(message, str):
        raise ValueError("ENTRY must be a string.")
    if "\n" in message or "\r" in message:
        raise ValueError("ENTRY must be a single line.")
    if not message.strip():
        raise ValueError("ENTRY cannot be blank.")
    if len(message) > MAX_CHARS:
        raise ValueError(
            f"ENTRY exceeds {MAX_CHARS} characters (got {len(message)})."
        )
    return message


def write_entry() -> Path:
    """Write the validated entry and a trailing newline to entry.txt."""
    text = check_entry(ENTRY)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(text + "\n", encoding="utf-8")
    return target_file


if __name__ == "__main__":
    write_entry()
