from db_connection import get_connection


def incluir_aposta(nome: str, selecao: str, valor: float) -> None:
    sql = "INSERT INTO apostas (nome, selecao, valor) VALUES (%s, %s, %s)"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (nome, selecao, valor))
            conn.commit()


def listar_apostas() -> list[tuple]:
    sql = "SELECT id, nome, selecao, valor FROM apostas ORDER BY nome"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()


def obter_aposta(id_aposta: int) -> tuple | None:
    sql = "SELECT id, nome, selecao, valor FROM apostas WHERE id = %s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (id_aposta,))
            return cur.fetchone()


def alterar_aposta(id_aposta: int, nome: str, selecao: str, valor: float) -> bool:
    sql = "UPDATE apostas SET nome = %s, selecao = %s, valor = %s WHERE id = %s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (nome, selecao, valor, id_aposta))
            updated = cur.rowcount
            conn.commit()
            return updated > 0


def excluir_aposta(id_aposta: int) -> bool:
    sql = "DELETE FROM apostas WHERE id = %s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (id_aposta,))
            deleted = cur.rowcount
            conn.commit()
            return deleted > 0


def obter_vencedores(selecao_campea: str) -> list[tuple]:
    sql = "SELECT id, nome, selecao, valor FROM apostas WHERE selecao = %s ORDER BY nome"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (selecao_campea,))
            return cur.fetchall()
