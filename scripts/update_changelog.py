"""Move manually written release notes into a versioned changelog section."""

import re
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path


def update_changelog(tag: str) -> None:
    """Release the pending changelog entries for a matching project version."""
    with Path("pyproject.toml").open("rb") as project_file:
        version = tomllib.load(project_file)["project"]["version"]
    if tag != f"v{version}":
        raise ValueError(f"Tag {tag!r} does not match project version {version!r}.")

    changelog = Path("CHANGELOG.md")
    text = changelog.read_text(encoding="utf-8")
    pending_headings = list(re.finditer(r"^## Julkaisemattomat$", text, re.MULTILINE))
    if len(pending_headings) != 1:
        raise ValueError("CHANGELOG.md must contain exactly one '## Julkaisemattomat' heading.")
    if re.search(rf"^## \[?{re.escape(version)}\]?(?:\s|$)", text, re.MULTILINE):
        raise ValueError(f"Version {version} already exists in CHANGELOG.md.")

    start = pending_headings[0].end()
    next_heading = re.search(r"^## ", text[start:], re.MULTILINE)
    end = start + next_heading.start() if next_heading else len(text)
    notes = text[start:end].strip()
    if not any(line.strip() and not line.lstrip().startswith("#") for line in notes.splitlines()):
        raise ValueError("No unpublished changes found in CHANGELOG.md.")

    date = datetime.now(timezone.utc).date().isoformat()
    released = (
        "\n\n### Ominaisuudet\n\n### Muutokset\n\n### Laadunvarmistus"
        f"\n\n## {version} - {date}\n\n{notes}\n\n"
    )
    changelog.write_text(text[:start] + released + text[end:].lstrip("\n"), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python scripts/update_changelog.py v<version>")
    try:
        update_changelog(sys.argv[1])
    except ValueError as error:
        sys.exit(str(error))
