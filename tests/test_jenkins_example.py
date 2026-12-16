from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_jenkins_example_nonempty() -> None:
    assert 'pipeline' in (ROOT / 'examples' / 'ci-jenkins.groovy').read_text(encoding='utf-8')
