from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_api_stability_mentions_semver() -> None:
    assert 'Semantic Versioning' in (ROOT / 'docs' / 'API_STABILITY.md').read_text(encoding='utf-8')
