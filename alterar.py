from repository import obter_aposta, alterar_aposta
from views import exibir_mensagem


def alterar_aposta_cli(id_aposta: int, nome: str, selecao: str, valor: float) -> bool:
    aposta = obter_aposta(id_aposta)
    if not aposta:
        exibir_mensagem("Aposta não encontrada.", "red")
        return False

    success = alterar_aposta(id_aposta, nome.strip(), selecao.strip(), valor)
    if success:
        exibir_mensagem("Aposta alterada com sucesso.", "green")
    else:
        exibir_mensagem("Falha ao alterar a aposta.", "red")
    return success
