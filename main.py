"""3 A.M. cat text: the neighbour complained, so the human takes the blame."""

import os
import stat
from pathlib import Path

LINE = "awake? the downstairs neighbour just texted ME about the 3:12 vase, so I'm telling her you were running laps again."

assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
assert len(LINE) <= 120, f"entry is {len(LINE)} characters, over the 120 limit"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
entry_path = output_dir / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
entry_path.chmod(0o644)

written = entry_path.read_text(encoding="utf-8").rstrip("\n")
assert written == LINE, "read-back does not match LINE"
assert stat.S_IMODE(entry_path.stat().st_mode) == 0o644
print(written)
