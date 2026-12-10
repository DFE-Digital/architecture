"""Generate or check the ADR index table in docs/adr/README.md.

Usage:
    python .github/scripts/adr_index.py          # rewrite the index
    python .github/scripts/adr_index.py --check  # fail if the index is out of date
"""
import re
import sys
from pathlib import Path

ADR_DIR = Path("docs/adr")
README = ADR_DIR / "README.md"
START = "<!-- adr-index:start -->"
END = "<!-- adr-index:end -->"


def front_matter(text):
    match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    data = {}
    if match:
        for line in match.group(1).splitlines():
            key, sep, value = line.partition(":")
            if sep:
                data[key.strip()] = value.strip().strip('"')
    return data


def build_table():
    rows = ["| ADR | Title | Status | Date |", "|---|---|---|---|"]
    for path in sorted(ADR_DIR.glob("[0-9][0-9][0-9][0-9]-*.md")):
        text = path.read_text(encoding="utf-8")
        meta = front_matter(text)
        title = re.search(r"^# (.+)$", text, re.M)
        rows.append(
            f"| [{path.name[:4]}]({path.name}) | {title.group(1).strip() if title else path.stem}"
            f" | {meta.get('status', '')} | {meta.get('date', '')} |"
        )
    return "\n".join(rows)


def main():
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit(f"{README} is missing the {START} / {END} markers")
    new_text = pattern.sub(lambda _: f"{START}\n{build_table()}\n{END}", text)
    if "--check" in sys.argv:
        if new_text != text:
            sys.exit("ADR index is out of date. Run: python .github/scripts/adr_index.py")
        return
    README.write_text(new_text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
