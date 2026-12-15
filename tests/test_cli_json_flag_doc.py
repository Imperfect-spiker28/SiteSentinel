from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_logging_policy_mentions_json() -> None:
    assert '--format json' in (ROOT / 'docs' / 'LOGGING_POLICY.md').read_text(encoding='utf-8')
