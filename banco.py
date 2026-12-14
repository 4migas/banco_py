from decimal import Decimal
import config as c
from modelos.conta import Conta
from ecra import opcao_menu
from modelos.utilizador import (
    Utilizador,
    pedir_nome,
    pedir_idade,
    criar_senha,
    criar_pin,
    confirmar_credenciais,
    login
)


# Programa Principal------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def main() -> None:

    print("Bem-vindo ao nosso Banco")
    print("\nPara utilizar os nossos serviços,")
    print("necessita de criar uma conta.")

    # Criar conta
    nome = pedir_nome()
    idade = pedir_idade(nome)

    # Criar e confirmar palavra-passe
    senha = criar_senha()
    confirmar_credenciais(senha, "Confirme a Palavra Passe: ")
    print("Palavra Passe Criada")

    # Criar e confirmar PIN
    pin = criar_pin()
    confirmar_credenciais(pin, "Confirme o PIN: ")
    print("PIN Confirmado")
    
    utilizador = Utilizador(nome, idade, senha, pin)
    conta = Conta(utilizador, Decimal(c.SALDO_INICIAL))
    # Dados da conta

    is_success = login(utilizador.senha, utilizador.pin)

    if not is_success:
        exit()
    
    
 
    print("\nConta criada com sucesso")
    print(f"Titular: {utilizador.nome}")
    print(f"Idade: {utilizador.idade}")
    print(f"Saldo Inicial: {conta.saldo:.2f}€")
    print("Estado da conta: Ativa")



    while True:
        opcao = opcao_menu(conta)
        if opcao == "0":
            break


if __name__ == "__main__":
    main()
