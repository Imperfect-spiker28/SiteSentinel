from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_buildkite_example_nonempty() -> None:
    assert 'steps:' in (ROOT / 'examples' / 'ci-buildkite.yml').read_text(encoding='utf-8')
