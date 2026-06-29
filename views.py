from rich.console import Console
from rich.table import Table

console = Console()


def mostrar_menu():
    console.print("[bold green]=== Apostas Copa do Mundo 2026 ===[/bold green]")
    console.print("1. Incluir aposta")
    console.print("2. Listar apostas")
    console.print("3. Alterar aposta")
    console.print("4. Excluir aposta")
    console.print("5. Simular resultado")
    console.print("0. Sair")


def exibir_apostas(apostas: list[tuple]) -> None:
    table = Table(title="Apostas")
    table.add_column("ID", justify="right")
    table.add_column("Nome")
    table.add_column("Seleção")
    table.add_column("Valor", justify="right")

    for aposta in apostas:
        table.add_row(str(aposta[0]), aposta[1], aposta[2], f"R$ {float(aposta[3]):.2f}")

    console.print(table)


def exibir_vencedores(vencedores: list[tuple], selecao_campea: str) -> None:
    table = Table(title=f"Vencedores: {selecao_campea}")
    table.add_column("ID", justify="right")
    table.add_column("Nome")
    table.add_column("Valor", justify="right")
    table.add_column("Recebe", justify="right")

    for vencedor in vencedores:
        table.add_row(
            str(vencedor[0]),
            vencedor[1],
            f"R$ {float(vencedor[2]):.2f}",
            f"R$ {float(vencedor[3]):.2f}"
        )

    console.print(table)


def exibir_mensagem(texto: str, estilo: str = "green") -> None:
    console.print(f"[{estilo}]{texto}[/{estilo}]")
