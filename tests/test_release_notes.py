"""Release notes in docs/release-notes/: the release workflow publishes them as they are.

Pushing a tag vX.Y.Z makes .github/workflows/release-asset.yml create the
release with the text of docs/release-notes/vX.Y.Z.md. HACS shows that text in
the update entity, English first, German below (CLAUDE.md, "Release-Notes").

Copies: eilwacht/tests/test_release_notes.py,
einspeisewacht/tests/test_release_notes.py,
speicherwacht/tests/test_release_notes.py,
tarifwacht/tests/test_release_notes.py,
waermewacht/tests/test_release_notes.py (all verbatim).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
NOTES = ROOT / "docs" / "release-notes"
FIRST_LINE = "*(German version below · Deutsche Fassung weiter unten)*"


def changelog_sections() -> dict[str, str]:
    """Body of each version section of CHANGELOG.md ("## 0.10.0 - date")."""
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    sections = {}
    for part in re.split(r"^## ", text, flags=re.MULTILINE)[1:]:
        heading, _, body = part.partition("\n")
        sections[heading.split(" – ")[0].strip()] = body.strip()
    return sections


def notes_files() -> list[Path]:
    return sorted(NOTES.glob("*.md")) if NOTES.is_dir() else []


def test_changelog_sections_found() -> None:
    sections = changelog_sections()
    assert "Unveröffentlicht" in sections
    assert any(re.fullmatch(r"\d+\.\d+\.\d+(b\d+)?", key) for key in sections)


@pytest.mark.parametrize("path", notes_files(), ids=lambda p: p.name)
def test_release_notes(path: Path) -> None:
    assert re.fullmatch(r"v\d+\.\d+\.\d+(b\d+)?\.md", path.name), path.name
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    assert lines[0] == FIRST_LINE
    # HACS puts "---" between the notes of several releases itself.
    assert "---" not in (line.strip() for line in lines)
    assert lines.count("## English") == 1
    assert lines.count("## Deutsch") == 1
    english = lines.index("## English")
    german = lines.index("## Deutsch")
    assert 0 < english < german
    assert "\n".join(lines[english + 1 : german]).strip(), "English part is empty"
    # The German part is the CHANGELOG section of that version, word for word.
    version = path.stem.removeprefix("v")
    assert version in changelog_sections(), f"CHANGELOG.md has no section {version}"
    assert "\n".join(lines[german + 1 :]).strip() == changelog_sections()[version]
