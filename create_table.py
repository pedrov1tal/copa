from db_connection import get_connection


def create_apostas_table():
    sql = """
    CREATE TABLE IF NOT EXISTS apostas (
        id SERIAL PRIMARY KEY,
        nome TEXT NOT NULL,
        selecao TEXT NOT NULL,
        valor NUMERIC(10,2) NOT NULL CHECK (valor >= 10)
    );
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            conn.commit()
