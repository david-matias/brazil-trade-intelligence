"""Shared configuration and database connection utilities."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_RAW_DIR = PROJECT_ROOT / "data" / "raw"


@dataclass(frozen=True)
class DatabaseConfig:
    """PostgreSQL connection settings loaded from environment variables."""

    host: str
    port: int
    dbname: str
    user: str
    password: str

    @classmethod
    def from_env(cls, env_file: Path | None = None) -> DatabaseConfig:
        load_dotenv(dotenv_path=env_file or (PROJECT_ROOT / ".env"), override=False)
        return cls(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", "5432")),
            dbname=os.getenv("POSTGRES_DB", "comex_dw"),
            user=os.getenv("POSTGRES_USER", "comex_admin"),
            password=os.getenv("POSTGRES_PASSWORD", "comex_local_pwd"),
        )

    @property
    def dsn(self) -> str:
        """Return a libpq/psycopg3 compatible connection string."""
        return (
            f"host={self.host} port={self.port} dbname={self.dbname} "
            f"user={self.user} password={self.password}"
        )
