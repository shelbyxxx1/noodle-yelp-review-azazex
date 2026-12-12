"""Write a noodle pack's five-star review of its owner's cat-training mistake."""

import os
from pathlib import Path


line = "★★★★★. You boiled me at 2:14am and let Pickles lick my bowl. I won't see morning, but I've trained your cat to enforce these opening hours.\n"
output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(line, encoding="utf-8")
written = output_path.read_text(encoding="utf-8")
assert written == line
assert written.endswith("\n") and written.count("\n") == 1
assert len(written.splitlines()) == 1
assert 1 <= len(written) <= 199 and written.strip()
