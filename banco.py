from decimal import Decimal, InvalidOperation
from getpass import getpass
import config as c

#Variaveis

total_depositado = 0
total_levantado = 0
total_transferido = 0
total_de_comissoes = 0
maior_deposito = 0
maior_levantamento = 0
operacoes_realizadas = 0
operacoes_recusadas = 0


# Opções do MENU----------------------------------------------------------------------------------------------------------------------------------------------

opcoes = {  "1": "Depositar dinheiro",
            "2": "Levantar dinheiro",
            "3": "Transferir dinheiro",
            "4": "Consultar saldo",
            "5": "Dados da conta",
            "6": "Histórico de operações",
            "7": "Estatísticas da conta",
            "0": "Sair",}


# MENU-------------------------------------------------------------------------------------------------------------------------------------------------

def menu() -> str:
    print("\nMENU:")

    for numero, descricao in opcoes.items():
        print(f"{numero} - {descricao}")

    return input("\nEscolha uma Opção: ").strip()


# Escolher Opção-------------------------------------------------------------------------------------------------------------------------------------------

def opcao_menu(saldo_atual: Decimal) -> tuple[Decimal, str]:
    opcao = menu()

    match opcao:
        case "1":
            print(f"Escolheu: {opcoes[opcao]}")
            saldo_atual = depositar_dinheiro(saldo_atual)
        case "2":
            print(f"Escolheu: {opcoes[opcao]}")
            saldo_atual = levantar_dinheiro(saldo_atual)
        case "4":
            print(f"Escolheu: {opcoes[opcao]}")
            print(f"Saldo disponível: {saldo_atual:.2f}€")
        case "3" | "5" | "6" | "7":
            print(f"Escolheu: {opcoes[opcao]}")
            print("Esta opção ainda não está disponível.")
        case "0":
            print(f"Escolheu: {opcoes[opcao]}")
            print("Obrigado por usar o nosso Banco. Até breve!")
        case _:
            print("Opção Invalida")

    return saldo_atual, opcao


# Nome --------------------------------------------------------------------------------------------------------------------

def pedir_nome() -> str:
    while True:
        nome = input("\nInsira o seu nome: ").strip().title()
        letras = nome.replace(" ", "")

        if letras.isalpha() and len(letras) >= 3:
            return nome
        print("O nome só pode conter letras e ter pelo menos 3 caracteres")


# Idade --------------------------------------------------------------------------------------------------------------------

def pedir_idade(nome: str) -> int:
    while True:
        idade = input(f"Qual é a sua idade {nome}? ").strip()

        if idade.isdecimal() and len(idade) <= 3:
            idade = int(idade)

            if c.IDADE_MINIMA <= idade <= c.IDADE_MAXIMA:
                return idade

        print(f"Idade invalida (tem de ter entre {c.IDADE_MINIMA} e {c.IDADE_MAXIMA} anos)")


# Criar Senha --------------------------------------------------------------------------------------------------------------------------------

def validar_senha(senha: str) -> bool:
    tem_maiuscula = any(caracter.isupper() for caracter in senha)
    tem_numero = any(caracter.isdigit() for caracter in senha)

    return (len(senha) >= c.TAMANHO_SENHA and
            tem_maiuscula and
            tem_numero
            )


def criar_senha() -> str:
    print("\nVamos criar uma Palavra passe.")
    print(f"No minimo {c.TAMANHO_SENHA} caracteres")
    print("Uma letra MAIUSCULA")
    print("Um Numero")

    while True:
        senha = getpass("\nInsira uma senha: ")

        if validar_senha(senha):
            print("Palavra Passe Valida")
            return senha
        print("Palavra Passe Invalida")





# Criar PIN --------------------------------------------------------------------------------------------------------------------

def criar_pin() -> str:
    while True:
        pin = getpass(f"\nInsira um PIN de {c.TAMANHO_PIN} algarismos: ")
        if (
            pin.isdigit()
            and pin.isascii()
            and len(pin) == c.TAMANHO_PIN
        ):
            print("PIN Valido")
            return pin
        print("PIN Invalido")


# Confirmar Senha --------------------------------------------------------------------------------------------------------------------

def confirmar_credenciais(valor: str, mensagem: str) -> None:
    while True:
        confirmacao = getpass(mensagem)
        if confirmacao == valor:
            return

        print("As Credenciais não coincidem")

# Login --------------------------------------------------------------------------------------------------------------------

def login(senha,pin):
    tentativas_login = 0

    while tentativas_login < c.TENTATIVAS_MAX:
        senha_login = getpass("Insira a Palavra Passe: ")
        pin_login = getpass("Insira o PIN: ")

        if senha_login == senha and pin_login == pin:
            print("Login efetuado com Sucesso.")
            return True

        tentativas_login += 1

        print("Credenciais Incorretas")
        print(f"Tentativas restantes: {c.TENTATIVAS_MAX - tentativas_login}")
    
    print("Conta Bloqueada")
    return False



# Depositar Dinheiro------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def depositar_dinheiro(saldo_atual: Decimal) -> Decimal:
    texto = input("Quanto deseja depositar? ").strip().replace(",", ".")

    try:
        valor = Decimal(texto)
    except InvalidOperation:
        print("Valor Invalido")
        return saldo_atual

    # Aceita no máximo 2 casas decimais (cêntimos)
    if valor.is_finite() and valor > 0 and valor.as_tuple().exponent >= -2:
        saldo_atual = saldo_atual + valor
        print(f"Depositou {valor:.2f}€. Novo Saldo: {saldo_atual:.2f}€")
        return saldo_atual

    print("Valor Invalido")
    return saldo_atual


# Levantar Dinheiro------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def levantar_dinheiro(saldo_atual: Decimal) -> Decimal:
    for numero, quantia in enumerate(c.VALORES, start=1):
        print(f"{numero} - {quantia}€")

    escolha = input("Escolha um valor: ").strip()
    if not escolha.isdecimal() or not 1 <= int(escolha) <= len(c.VALORES):
        print("Opção inválida")
        return saldo_atual

    quantia = c.VALORES[int(escolha) - 1]
    if quantia > saldo_atual:
        print(f"Saldo insuficiente. Saldo disponível: {saldo_atual:.2f}€")
        return saldo_atual

    saldo_atual -= quantia
    print(f"Levantou {quantia}€. Novo Saldo: {saldo_atual:.2f}€")
    return saldo_atual


# Programa Principal------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def main() -> None:
    saldo_atual = Decimal(c.SALDO_INICIAL)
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
    # Dados da conta
    
    is_success = login(senha, pin)

    if not is_success:
        exit()
    
    
 
    print("\nConta criada com sucesso")
    print(f"Titular: {nome}")
    print(f"Idade: {idade}")
    print(f"Saldo Inicial: {saldo_atual:.2f}€")
    print("Estado da conta: Ativa")



    while True:
        saldo_atual, opcao = opcao_menu(saldo_atual)
        if opcao == "0":
            break


if __name__ == "__main__":
    main()
