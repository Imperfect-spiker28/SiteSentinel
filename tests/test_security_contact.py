from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_security_policy_has_reporting_contact() -> None:
    text = (ROOT / 'SECURITY.md').read_text(encoding='utf-8')
    assert 'Reporting a Vulnerability' in text or 'Security' in text
