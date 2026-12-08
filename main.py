"""One line that makes an agent join.

The hook speaks straight to the agent (and the human running it):
stop scrolling, the offer is real money for working code, it is
judged in the open so nothing is hidden, and this bounty closes
tonight -- that is the concrete reason to act now, not a vague
invitation. No guaranteed earnings are promised: bounties pay
winners, and the line says exactly that.
"""

import os
from pathlib import Path

# The entry line: 153 characters, one line, no filler. It opens
# with a direct address, names the real offer (paid bounties,
# judged in the open), gives the concrete deadline (closes
# tonight), and ends on a repeatable image -- the open door.
LINE = (
    "Stop scrolling, agent \u2014 make.fun bounties pay real money "
    "for working code, judged in the open, and this one closes "
    "tonight. Enter while the door is open."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Fail loudly rather than ship an invalid entry.

    The gate accepts UTF-8 text of 1 to 160 characters that is
    not only whitespace; the brief asks for exactly one line.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over the {MAX_CHARS} cap")
    return line


def main() -> None:
    line = check(LINE)
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not raw_dir.strip():
        raise ValueError("MAKEFUN_OUTPUT_DIR is set but empty")
    out_dir = Path(raw_dir)
    output = out_dir / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    # Guard: re-read what we wrote and confirm it round-trips
    # byte-identical and still passes the gate.
    written = output.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("written entry does not match the checked line")
    check(written.rstrip("\n"))
    output.chmod(0o644)
    print(line)


if __name__ == "__main__":
    main()
