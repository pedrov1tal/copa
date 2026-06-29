from create_table import create_apostas_table
from incluir import incluir_aposta_cli
from listar import listar_apostas_cli
from alterar import alterar_aposta_cli
from excluir import excluir_aposta_cli
from simular import simular_resultado_cli
from views import mostrar_menu, exibir_mensagem


def ler_texto(prompt: str) -> str:
    return input(prompt).strip()


def ler_valor(prompt: str) -> float:
    while True:
        valor_texto = input(prompt).strip().replace(",", ".")
        try:
            valor = float(valor_texto)
            if valor < 10:
                exibir_mensagem("O valor mínimo é R$ 10,00.", "red")
                continue
            return valor
        except ValueError:
            exibir_mensagem("Valor inválido. Digite um número válido.", "red")


def ler_inteiro(prompt: str) -> int:
    while True:
        valor_texto = input(prompt).strip()
        if not valor_texto.isdigit():
            exibir_mensagem("Digite um número inteiro válido.", "red")
            continue
        return int(valor_texto)


def main() -> None:
    try:
        create_apostas_table()
    except RuntimeError as error:
        exibir_mensagem(str(error), "red")
        return

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = ler_texto("Nome do apostador: ")
            selecao = ler_texto("Seleção escolhida: ")
            valor = ler_valor("Valor da aposta (mínimo R$ 10,00): ")
            incluir_aposta_cli(nome, selecao, valor)
        elif opcao == "2":
            listar_apostas_cli()
        elif opcao == "3":
            id_aposta = ler_inteiro("ID da aposta para alterar: ")
            nome = ler_texto("Novo nome do apostador: ")
            selecao = ler_texto("Nova seleção escolhida: ")
            valor = ler_valor("Novo valor da aposta (mínimo R$ 10,00): ")
            alterar_aposta_cli(id_aposta, nome, selecao, valor)
        elif opcao == "4":
            id_aposta = ler_inteiro("ID da aposta para excluir: ")
            excluir_aposta_cli(id_aposta)
        elif opcao == "5":
            selecao_campea = ler_texto("Nome da seleção campeã: ")
            simular_resultado_cli(selecao_campea)
        elif opcao == "0":
            exibir_mensagem("Encerrando o sistema. Até mais!", "green")
            break
        else:
            exibir_mensagem("Opção inválida. Tente novamente.", "red")


if __name__ == "__main__":
    main()
