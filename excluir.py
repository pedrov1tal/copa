from repository import excluir_aposta
from views import exibir_mensagem


def excluir_aposta_cli(id_aposta: int) -> bool:
    success = excluir_aposta(id_aposta)
    if success:
        exibir_mensagem("Aposta excluída com sucesso.", "green")
    else:
        exibir_mensagem("Nenhuma aposta encontrada para exclusão.", "red")
    return success
