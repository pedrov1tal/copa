from repository import listar_apostas, obter_vencedores
from views import exibir_vencedores, exibir_mensagem


def simular_resultado_cli(selecao_campea: str) -> None:
    apostas = listar_apostas()
    if not apostas:
        exibir_mensagem("Não há apostas cadastradas.", "yellow")
        return

    vencedores = obter_vencedores(selecao_campea.strip())
    if not vencedores:
        exibir_mensagem(f"Nenhum vencedor para a seleção '{selecao_campea}'.", "yellow")
        return

    total_geral = sum(float(aposta[3]) for aposta in apostas)
    total_vencedores = sum(float(vencedor[3]) for vencedor in vencedores)

    resultado = []
    for vencedor in vencedores:
        valor = float(vencedor[3])
        recebe = (valor / total_vencedores) * total_geral if total_vencedores else 0.0
        resultado.append((vencedor[0], vencedor[1], valor, recebe))

    exibir_vencedores(resultado, selecao_campea.strip())
