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
        case "5":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            mostrar_dados(conta)
        
        case "3" | "6" | "7":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            print("Esta opção ainda não está disponível.")
        case "0":
            print(f"Escolheu: {c.OPCOES[opcao]}")
            print("Obrigado por usar o nosso Banco. Até breve!")
        case _:
            print("Opção Invalida")

    return opcao

def mostrar_dados(conta: Conta) -> None:
    print(f"Titular: {conta.titular.nome}")
    print(f"Idade: {conta.titular.idade}")
    print(f"Saldo Inicial: {conta.saldo:.2f}€")
    print("Estado da conta: Ativa")

def wellcome():
    print("Bem-vindo ao nosso Banco")
    print("\nPara utilizar os nossos serviços,")
    print("necessita de criar uma conta.")
