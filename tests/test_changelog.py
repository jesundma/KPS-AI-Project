"""Tests for preparing versioned changelog entries."""

import subprocess
import sys
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "update_changelog.py"
PENDING_TEMPLATE = (
    "## Julkaisemattomat\n\n"
    "### Ominaisuudet\n\n### Muutokset\n\n### Laadunvarmistus\n\n"
)


def run_update(tmp_path, tag, notes, version="0.2.0"):
    """Run the release script against an isolated project."""
    (tmp_path / "pyproject.toml").write_text(
        f'[project]\nversion = "{version}"\n', encoding="utf-8"
    )
    changelog = tmp_path / "CHANGELOG.md"
    changelog.write_text(notes, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), tag],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    return result, changelog.read_text(encoding="utf-8")


def test_release_moves_notes_and_preserves_previous_versions(tmp_path):
    """Release notes move to the version while a fresh template remains."""
    result, output = run_update(
        tmp_path,
        "v0.2.0",
        "# Muutosloki\n\n## Julkaisemattomat\n\n"
        "### Ominaisuudet\n\n- Uusi ominaisuus\n\n"
        "### Muutokset\n\n- Korjaus\n\n### Laadunvarmistus\n\n- Testi\n\n"
        "## 0.1.0 - 2026-01-01\n\n- Aiempi muutos\n",
    )
    assert result.returncode == 0, result.stderr
    assert output.startswith(f"# Muutosloki\n\n{PENDING_TEMPLATE}## 0.2.0 - ")
    assert (
        "\n\n### Ominaisuudet\n\n- Uusi ominaisuus\n\n### Muutokset\n\n"
        "- Korjaus\n\n### Laadunvarmistus\n\n- Testi\n\n"
        "## 0.1.0 - 2026-01-01\n\n- Aiempi muutos\n"
    ) in output


def test_first_release_handles_heading_mentioned_in_prose(tmp_path):
    """Only the actual pending heading identifies the release notes."""
    result, output = run_update(
        tmp_path, "v0.2.0", "# Muutosloki\n\nKirjaa ## Julkaisemattomat tähän.\n\n"
        "## Julkaisemattomat\n\n- Ensimmäinen muutos\n"
    )
    assert result.returncode == 0, result.stderr
    assert f"Kirjaa ## Julkaisemattomat tähän.\n\n{PENDING_TEMPLATE}## 0.2.0 - " in output
    assert output.endswith("\n\n- Ensimmäinen muutos\n\n")


@pytest.mark.parametrize(
    ("tag", "notes", "error"),
    [
        ("v0.3.0", "## Julkaisemattomat\n\n- Muutos\n", "does not match"),
        ("v0.2.0", "## Julkaisemattomat\n\n### Lisätty\n", "No unpublished changes"),
        ("v0.2.0", PENDING_TEMPLATE, "No unpublished changes"),
        ("v0.2.0", "## Muu\n\n- Muutos\n", "exactly one"),
        (
            "v0.2.0",
            "## Julkaisemattomat\n\n- Muutos\n\n## 0.2.0 - 2026-01-01\n",
            "already exists",
        ),
    ],
)
def test_invalid_release_does_not_change_changelog(tmp_path, tag, notes, error):
    """Reject invalid releases without overwriting the notes."""
    result, output = run_update(tmp_path, tag, notes)
    assert result.returncode != 0
    assert error in result.stderr
    assert output == notes
