# O que aparece no ecrã: boas-vindas, menu e dados da conta.

import config as c
from modelos.conta import Conta


# Mostra a mensagem de entrada no banco.
def boas_vindas() -> None:
    print("Bem-vindo ao nosso Banco!")
    print("\nPara utilizar os nossos serviços,")
    print("necessita de criar uma conta.")


# Mostra as opções de OPCOES (config.py) e devolve a que a pessoa escolheu.
def menu() -> str:
    print("\nMENU:")

    for numero, descricao in c.OPCOES.items():
        print(f"{numero} - {descricao}")

    return input("\nEscolha uma opção: ").strip()


# Mostra o menu, faz a opção escolhida e devolve-a.
# O main usa a opção devolvida para saber quando sair ("0").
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


# Mostra o titular, a idade, o saldo e o estado da conta.
def mostrar_dados(conta: Conta) -> None:
    print(f"Titular: {conta.titular.nome}")
    print(f"Idade: {conta.titular.idade}")
    print(f"Saldo: {conta.saldo:.2f}€")
    print("Estado da conta: Ativa")
