"""Generate or check the ADR index in docs/adr/README.md.

Usage:
    python .github/scripts/adr_index.py          # rewrite the index
    python .github/scripts/adr_index.py --check  # fail if the index is out of date

Front matter used:
    status:     proposed | accepted | rejected | deprecated | superseded by ADR-NNNN
    supersedes: ADR-NNNN[, ADR-NNNN]  (on the newer ADR)

Superseding is validated both ways: an ADR that says "superseded by ADR-NNNN"
needs ADR-NNNN to list it under `supersedes`, and vice versa.
"""
import re
import sys
from pathlib import Path

ADR_DIR = Path("docs/adr")
README = ADR_DIR / "README.md"
START = "<!-- adr-index:start -->"
END = "<!-- adr-index:end -->"
SUPERSEDED_BY = re.compile(r"^superseded by ADR-(\d{4})$", re.I)
ADR_REF = re.compile(r"ADR-(\d{4})", re.I)
HISTORIC_STATUSES = {"rejected", "deprecated"}


def front_matter(text):
    match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    data = {}
    if match:
        for line in match.group(1).splitlines():
            key, sep, value = line.partition(":")
            if sep:
                data[key.strip()] = value.strip().strip('"')
    return data


def load_adrs():
    adrs = {}
    for path in sorted(ADR_DIR.glob("[0-9][0-9][0-9][0-9]-*.md")):
        text = path.read_text(encoding="utf-8")
        meta = front_matter(text)
        title = re.search(r"^# (.+)$", text, re.M)
        adrs[path.name[:4]] = {
            "file": path.name,
            "title": title.group(1).strip() if title else path.stem,
            "status": meta.get("status", ""),
            "date": meta.get("date", ""),
            "supersedes": ADR_REF.findall(meta.get("supersedes", "")),
        }
    return adrs


def superseded_by(adr):
    match = SUPERSEDED_BY.match(adr["status"])
    return match.group(1) if match else None


def is_historic(adr):
    return superseded_by(adr) is not None or adr["status"].lower() in HISTORIC_STATUSES


def validate(adrs):
    errors = []
    for number, adr in adrs.items():
        newer = superseded_by(adr)
        if newer:
            if newer not in adrs:
                errors.append(f"ADR-{number} is superseded by ADR-{newer}, which does not exist")
            elif number not in adrs[newer]["supersedes"]:
                errors.append(f"ADR-{newer} must list ADR-{number} in its 'supersedes' front matter")
        for older in adr["supersedes"]:
            if older not in adrs:
                errors.append(f"ADR-{number} supersedes ADR-{older}, which does not exist")
            elif superseded_by(adrs[older]) != number:
                errors.append(f"ADR-{older} must have status 'superseded by ADR-{number}'")
    return errors


def table(rows):
    if not rows:
        return "None."
    return "\n".join(["| ADR | Title | Status | Date |", "|---|---|---|---|", *rows])


def row(number, adr, adrs):
    title = adr["title"].replace("|", "\\|")
    status = adr["status"]
    newer = superseded_by(adr)
    if newer in adrs:
        status = f"superseded by [ADR-{newer}]({adrs[newer]['file']})"
    if is_historic(adr):
        title = f"~~{title}~~"
    return f"| [{number}]({adr['file']}) | {title} | {status} | {adr['date']} |"


def build_index(adrs):
    current = [row(n, a, adrs) for n, a in adrs.items() if not is_historic(a)]
    historic = [row(n, a, adrs) for n, a in adrs.items() if is_historic(a)]
    return (
        f"### Current\n\n{table(current)}\n\n"
        f"### Superseded, deprecated or rejected\n\n{table(historic)}"
    )


def main():
    adrs = load_adrs()
    errors = validate(adrs)
    if errors:
        sys.exit("\n".join(errors))
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit(f"{README} is missing the {START} / {END} markers")
    new_text = pattern.sub(lambda _: f"{START}\n\n{build_index(adrs)}\n\n{END}", text)
    if "--check" in sys.argv:
        if new_text != text:
            sys.exit("ADR index is out of date. Run: python .github/scripts/adr_index.py")
        return
    README.write_text(new_text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
