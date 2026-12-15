import config as c
from modelos.conta import Conta


# Boas-vindas
def boas_vindas() -> None:
    print("Bem-vindo ao nosso Banco!")
    print("\nPara utilizar os nossos serviços,")
    print("necessita de criar uma conta.")


# Menu
def menu() -> str:
    print("\nMENU:")

    for numero, descricao in c.OPCOES.items():
        print(f"{numero} - {descricao}")

    return input("\nEscolha uma opção: ").strip()


# Escolher opção
def opcao_menu(conta: Conta) -> str:
    opcao = menu()

    if opcao in c.OPCOES:
        print(f"Escolheu: {c.OPCOES[opcao]}")

    match opcao:
        case "1":
            conta.depositar()
        case "2":
            conta.levantar()
        case "4":
            print(f"Saldo disponível: {conta.saldo:.2f}€")
        case "5":
            mostrar_dados(conta)
        case "3" | "6" | "7":
            print("Esta opção ainda não está disponível.")
        case "0":
            print("Obrigado por usar o nosso Banco. Até breve!")
        case _:
            print("Opção inválida.")

    return opcao


# Dados da conta
def mostrar_dados(conta: Conta) -> None:
    print(f"Titular: {conta.titular.nome}")
    print(f"Idade: {conta.titular.idade}")
    print(f"Saldo: {conta.saldo:.2f}€")
    print("Estado da conta: Ativa")
