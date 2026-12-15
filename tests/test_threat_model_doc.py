from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_threat_model_doc_present() -> None:
    assert 'Threat Model' in (ROOT / 'docs' / 'THREAT_MODEL.md').read_text(encoding='utf-8')
