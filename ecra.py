import config as c
from modelos.conta import Conta

# MENU-------------------------------------------------------------------------------------------------------------------------------------------------

def menu() -> str:
    print("\nMENU:")

    for numero, descricao in c.OPCOES.items():
        print(f"{numero} - {descricao}")

    return input("\nEscolha uma Opção: ").strip()


# Escolher Opção-------------------------------------------------------------------------------------------------------------------------------------------

def opcao_menu(conta: Conta) -> str:
    opcao = menu()

    match opcao:
        case "1":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            conta.depositar()
        case "2":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            conta.levantar_dinheiro()
        case "4":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            print(f"Saldo disponível: {conta.saldo:.2f}€")
        case "3" | "5" | "6" | "7":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            print("Esta opção ainda não está disponível.")
        case "0":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            print("Obrigado por usar o nosso Banco. Até breve!")
        case _:
            print("Opção Invalida")

    return opcao
