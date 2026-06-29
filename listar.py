from repository import listar_apostas
from views import exibir_apostas, exibir_mensagem


def listar_apostas_cli() -> None:
    apostas = listar_apostas()
    if apostas:
        exibir_apostas(apostas)
    else:
        exibir_mensagem("Nenhuma aposta encontrada.", "yellow")
