from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_contribution_flow_mentions_pytest() -> None:
    assert 'pytest' in (ROOT / 'docs' / 'CONTRIBUTION_FLOW.md').read_text(encoding='utf-8')
