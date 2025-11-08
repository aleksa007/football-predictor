# tests/test_smoke.py
import importlib

def test_hello_has_main():
    mod = importlib.import_module("src.cli.hello")
    assert hasattr(mod, "main")

def test_db_init_imports():
    mod = importlib.import_module("src.db.init_duckdb")
    assert hasattr(mod, "init_db")
