import psycopg2
from config import DBConfig


def get_connection():
    try:
        if DBConfig.database_url:
            return psycopg2.connect(DBConfig.database_url)

        return psycopg2.connect(
            host=DBConfig.host,
            port=DBConfig.port,
            dbname=DBConfig.dbname,
            user=DBConfig.user,
            password=DBConfig.password,
        )
    except psycopg2.OperationalError as error:
        raise RuntimeError(
            "Falha ao conectar ao PostgreSQL. Verifique se o servidor está em execução e se as variáveis DATABASE_URL ou DB_HOST, DB_PORT, DB_NAME, DB_USER e DB_PASSWORD estão corretas."
        ) from error
