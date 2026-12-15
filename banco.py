from decimal import Decimal
import config as c
from modelos.conta import Conta
from modelos.utilizador import criar_utilizador, login
from ecra import opcao_menu, mostrar_dados, wellcome


# Programa Principal------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def main() -> None:

    wellcome()

    utilizador = criar_utilizador()
    conta = Conta(utilizador, Decimal(c.SALDO_INICIAL))


    print("\nConta criada com sucesso")
    mostrar_dados(conta)
    
    if not login(utilizador.senha, utilizador.pin):
        return
    
    while True:
        opcao = opcao_menu(conta)
        if opcao == "0":
            break


if __name__ == "__main__":
    main()
