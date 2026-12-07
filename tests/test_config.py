"""Unit tests for configuration and project structure."""

from __future__ import annotations

from src.utils.config import DATA_RAW_DIR, PROJECT_ROOT, DatabaseConfig


def test_project_paths_exist() -> None:
    assert PROJECT_ROOT.exists()
    assert (PROJECT_ROOT / "sql" / "queries").exists()
    assert DATA_RAW_DIR.parent.exists()


def test_database_config_defaults(monkeypatch) -> None:
    monkeypatch.setenv("POSTGRES_HOST", "127.0.0.1")
    monkeypatch.setenv("POSTGRES_PORT", "5433")
    monkeypatch.setenv("POSTGRES_DB", "test_dw")
    monkeypatch.setenv("POSTGRES_USER", "tester")
    monkeypatch.setenv("POSTGRES_PASSWORD", "secret")

    cfg = DatabaseConfig.from_env()
    assert cfg.host == "127.0.0.1"
    assert cfg.port == 5433
    assert cfg.dbname == "test_dw"
    assert "dbname=test_dw" in cfg.dsn
