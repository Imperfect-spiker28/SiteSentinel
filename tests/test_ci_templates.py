from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ci_templates_exist() -> None:
    assert (ROOT / 'docs' / 'ci.yml').is_file()
    assert (ROOT / 'examples' / 'ci-gitlab.yml').is_file()
