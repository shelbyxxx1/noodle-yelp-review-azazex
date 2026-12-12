import os
from pathlib import Path


line = "★★★★★. You boiled me at 2:14am and let Pickles lick my bowl. I won't see morning, but I've trained your cat to enforce these opening hours.\n"
output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(line, encoding="utf-8")
