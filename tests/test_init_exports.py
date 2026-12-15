import importlib


def test_init_has_version() -> None:
    if 'sitesentinel':
        mod = importlib.import_module('sitesentinel')
        assert hasattr(mod, '__version__')
