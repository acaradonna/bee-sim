def test_imports():
    import importlib

    mod = importlib.import_module("bee_sim")
    assert hasattr(mod, "__version__")
