"""Check local Markdown links and JSON examples without network access."""
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
count = 0
for page in root.rglob("*.md"):
    if {".git", ".venv", "target", "node_modules", "bin", "obj"} & set(page.relative_to(root).parts):
        continue
    text = page.read_text(encoding="utf-8")
    for link in re.findall(r'\]\(([^)]+)\)|<img src="([^"]+)"', text):
        href = "".join(link)
        if href.startswith(("https://", "#")):
            continue
        destination = (page.parent / href.split("#")[0]).resolve()
        if not destination.is_relative_to(root) or not destination.exists():
            raise SystemExit(f"Broken local link in {page.name}: {href}")
        count += 1
    for block in re.findall(r"```json\n(.*?)\n```", text, re.S):
        json.loads(block)
print(f"Checked {count} local references and all fenced JSON examples")
