# Banco em Python: ponto de entrada do programa.
# Para correr: py banco.py
#
# Ficheiros do projeto:
#   config.py              configurações (idades, limites, opções do menu)
#   ecra.py                o que aparece no ecrã (menu, dados da conta)
#   modelos/utilizador.py  o utilizador, o registo e o login
#   modelos/conta.py       a conta e as operações (depositar, levantar)

from decimal import Decimal

import config as c
from ecra import boas_vindas, mostrar_dados, opcao_menu
from modelos.conta import Conta
from modelos.utilizador import criar_utilizador, login


# Regista o utilizador, cria a conta, faz o login e mostra o menu.
def main() -> None:
    boas_vindas()

    utilizador = criar_utilizador()
    conta = Conta(utilizador, Decimal(c.SALDO_INICIAL))

    print("\nConta criada com sucesso.")
    mostrar_dados(conta)

    if not login(utilizador.senha, utilizador.pin):
        return

    # Repete o menu até a pessoa escolher "0" (Sair).
    while True:
        opcao = opcao_menu(conta)
        if opcao == "0":
            break


# Só corre quando se faz "py banco.py" (e não quando outro ficheiro o importa).
if __name__ == "__main__":
    # Ctrl+C (KeyboardInterrupt) ou Ctrl+Z (EOFError) terminam sem mostrar erro.
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nPrograma terminado. Até breve!")
