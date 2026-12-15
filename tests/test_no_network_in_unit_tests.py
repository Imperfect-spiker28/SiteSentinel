from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_privacy_doc_declares_offline_operation() -> None:
    text = (ROOT / 'docs' / 'DATA_PRIVACY.md').read_text(encoding='utf-8').lower()
    assert 'offline' in text or 'telemetry' in text
