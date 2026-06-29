import os
from urllib.parse import urlparse


class DBConfig:
    database_url = os.environ.get("DATABASE_URL")

    if database_url:
        parsed = urlparse(database_url)
        host = parsed.hostname
        port = parsed.port or 5432
        dbname = parsed.path.lstrip("/")
        user = parsed.username
        password = parsed.password
    else:
        host = os.environ.get("DB_HOST", "localhost")
        port = int(os.environ.get("DB_PORT", 5432))
        dbname = os.environ.get("DB_NAME", "copa2026")
        user = os.environ.get("DB_USER", "postgres")
        password = os.environ.get("DB_PASSWORD", "postgres")
