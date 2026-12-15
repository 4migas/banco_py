from decimal import Decimal

import config as c
from ecra import boas_vindas, mostrar_dados, opcao_menu, titulo
from modelos.conta import Conta
from modelos.utilizador import Utilizador


# Programa principal
def main() -> None:
    boas_vindas()

    utilizador = Utilizador.criar_utilizador()
    conta = Conta(utilizador, Decimal(c.SALDO_INICIAL))
    print("\nConta criada com sucesso.")

    if not utilizador.login():
        print("\nPrograma terminado. Até breve!")
        return

    titulo("Dados da conta")
    mostrar_dados(conta)

    while True:
        opcao = opcao_menu(conta)
        if opcao == "0":
            break


# Iniciar programa
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nPrograma terminado. Até breve!")
