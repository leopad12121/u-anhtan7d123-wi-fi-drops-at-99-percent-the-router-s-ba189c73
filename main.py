#!/usr/bin/env python3
"""Write the router's one-line excuse to /output/entry.txt.

The competition asks for the router's funniest one-line
excuse for dropping the Wi-Fi at 99 percent. Eight
candidates were drafted (see CANDIDATES.md); the winner
has the router carry 4,812,906 packets through 99% of a
6.4 GB update, recognise the last megabyte as the ex's
wedding video, and drop the connection out of mercy.
The wedding video is the named detail: it turns a
technical failure into an act of kindness.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory
for local tests; by default the entry is written to
/output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "I carried 4,812,906 packets through 99% of your 6.4 GB "
    "update, then saw the last megabyte was your ex's wedding "
    "video. I chose mercy, and dropped."
)


def main() -> None:
    assert TEXT.strip(), "entry must not be only white space"
    assert 1 <= len(TEXT) <= 200, f"length {len(TEXT)} outside 1-200"
    assert "\n" not in TEXT, "entry must be one line"
    assert "99%" in TEXT, "the excuse must name the 99 percent"
    assert "mercy" in TEXT, "the mercy twist must stay"
    assert "wedding video" in TEXT, "the named detail must stay"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(TEXT)} chars to {entry_path}")


if __name__ == "__main__":
    main()
