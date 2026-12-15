import config as c
from formatar import euros
from modelos.conta import Conta

LARGURA = 40


# Título
def titulo(texto: str) -> None:
    print("\n" + "=" * LARGURA)
    print(texto.center(LARGURA))
    print("=" * LARGURA)


# Pausa
def pausa() -> None:
    input("\nPrima Enter para continuar...")


# Boas-vindas
def boas_vindas() -> None:
    titulo("Bem-vindo ao nosso Banco!")
    print("Para utilizar os nossos serviços,")
    print("necessita de criar uma conta.")


# Menu
def menu() -> str:
    titulo("MENU")

    for numero, descricao in c.OPCOES.items():
        print(f"{numero} - {descricao}")

    return input("\nEscolha uma opção: ").strip()


# Escolher opção
def opcao_menu(conta: Conta) -> str:
    opcao = menu()

    if opcao in c.OPCOES:
        titulo(c.OPCOES[opcao])

    match opcao:
        case "1":
            conta.depositar()
        case "2":
            conta.levantar()
        case "3":
            print(f"Saldo disponível: {euros(conta.saldo)}")
        case "4":
            mostrar_dados(conta)
        case "0":
            print("Obrigado por usar o nosso Banco. Até breve!")
            return opcao
        case _:
            print("Opção inválida.")

    pausa()
    return opcao


# Dados da conta
def mostrar_dados(conta: Conta) -> None:
    estado = "Bloqueada" if conta.titular.bloqueado else "Ativa"

    print(f"Titular: {conta.titular.nome}")
    print(f"Idade: {conta.titular.idade}")
    print(f"Saldo: {euros(conta.saldo)}")
    print(f"Estado da conta: {estado}")
