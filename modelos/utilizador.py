from dataclasses import dataclass
from getpass import getpass

import config as c


@dataclass
class Utilizador:
    nome: str
    idade: int
    senha: str
    pin: str


def criar_utilizador() -> Utilizador:
    nome = pedir_nome()
    idade = pedir_idade(nome)

    senha = criar_senha()
    confirmar_credenciais(senha, "Confirme a Palavra Passe: ")
    print("Palavra Passe Criada")

    # Criar e confirmar PIN
    pin = criar_pin()
    confirmar_credenciais(pin, "Confirme o PIN: ")
    print("PIN Confirmado")

    return Utilizador(nome, idade, senha, pin)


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