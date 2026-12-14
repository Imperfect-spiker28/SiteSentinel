from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_changelog_has_unreleased_and_initial_release() -> None:
    text = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
    assert '## [Unreleased]' in text
    assert '## [0.1.0]' in text
