from repository import incluir_aposta
from views import exibir_mensagem


def incluir_aposta_cli(nome: str, selecao: str, valor: float) -> None:
    incluir_aposta(nome.strip(), selecao.strip(), valor)
    exibir_mensagem("Aposta incluída com sucesso.", "green")
