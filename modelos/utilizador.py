# Tudo o que é do utilizador: os dados, o registo e o login.

from dataclasses import dataclass, field
from getpass import getpass

import config as c


# Dados de uma pessoa registada no banco.
# A senha e o PIN têm repr=False para não aparecerem quando se faz print(utilizador).
@dataclass
class Utilizador:
    nome: str
    idade: int
    senha: str = field(repr=False)
    pin: str = field(repr=False)


# Faz o registo completo e devolve o utilizador criado.
# Pede o nome, a idade, a palavra-passe e o PIN, e pede para confirmar os dois últimos.
def criar_utilizador() -> Utilizador:
    nome = pedir_nome()
    idade = pedir_idade(nome)

    senha = criar_senha()
    confirmar_credenciais(senha, "Confirme a palavra-passe: ")
    print("Palavra-passe criada.")

    pin = criar_pin()
    confirmar_credenciais(pin, "Confirme o PIN: ")
    print("PIN confirmado.")

    return Utilizador(nome, idade, senha, pin)


# Pede o nome até ser válido: só letras e espaços, no mínimo 3 letras.
# Devolve o nome com a primeira letra de cada palavra em maiúscula.
def pedir_nome() -> str:
    while True:
        nome = input("\nInsira o seu nome: ").strip().title()
        letras = nome.replace(" ", "")

        if letras.isalpha() and len(letras) >= 3:
            return nome
        print("O nome só pode conter letras e ter pelo menos 3 caracteres.")


# Pede a idade até estar entre IDADE_MINIMA e IDADE_MAXIMA (config.py).
# O nome serve só para personalizar a pergunta.
def pedir_idade(nome: str) -> int:
    while True:
        idade = input(f"Qual é a sua idade, {nome}? ").strip()

        if idade.isdecimal() and len(idade) <= 3:
            idade = int(idade)

            if c.IDADE_MINIMA <= idade <= c.IDADE_MAXIMA:
                return idade

        print(
            f"Idade inválida (tem de ter entre {c.IDADE_MINIMA} "
            f"e {c.IDADE_MAXIMA} anos)."
        )


# Diz se a palavra-passe cumpre as regras:
# no mínimo TAMANHO_SENHA caracteres, uma maiúscula e um número.
def validar_senha(senha: str) -> bool:
    tem_maiuscula = any(caracter.isupper() for caracter in senha)
    tem_numero = any(caracter.isdigit() for caracter in senha)

    return len(senha) >= c.TAMANHO_SENHA and tem_maiuscula and tem_numero


# Mostra as regras e pede a palavra-passe até ser válida.
# Usa getpass para o que se escreve não aparecer no ecrã.
def criar_senha() -> str:
    print("\nVamos criar uma palavra-passe. Tem de ter:")
    print(f"- no mínimo {c.TAMANHO_SENHA} caracteres")
    print("- uma letra MAIÚSCULA")
    print("- um número")

    while True:
        senha = getpass("\nInsira uma palavra-passe: ")

        if validar_senha(senha):
            print("Palavra-passe válida.")
            return senha
        print("Palavra-passe inválida.")


# Pede o PIN até ter exatamente TAMANHO_PIN algarismos (0 a 9).
def criar_pin() -> str:
    while True:
        pin = getpass(f"\nInsira um PIN de {c.TAMANHO_PIN} algarismos: ")
        if (
            pin.isdigit()
            and pin.isascii()
            and len(pin) == c.TAMANHO_PIN
        ):
            print("PIN válido.")
            return pin
        print("PIN inválido.")


# Pede para repetir a palavra-passe ou o PIN até ser igual a "valor".
# Serve para os dois: a "mensagem" é o que aparece no ecrã.
def confirmar_credenciais(valor: str, mensagem: str) -> None:
    while True:
        confirmacao = getpass(mensagem)
        if confirmacao == valor:
            return

        print("Não coincide. Tente outra vez.")


# Pede a palavra-passe e o PIN e compara-os com os certos.
# Dá TENTATIVAS_MAX tentativas. Devolve True se o login correr bem
# e False se a conta ficar bloqueada.
def login(senha: str, pin: str) -> bool:
    print("\nFaça login para continuar.")
    tentativas_login = 0

    while tentativas_login < c.TENTATIVAS_MAX:
        senha_login = getpass("Insira a palavra-passe: ")
        pin_login = getpass("Insira o PIN: ")

        if senha_login == senha and pin_login == pin:
            print("Login efetuado com sucesso.")
            return True

        tentativas_login += 1
        restantes = c.TENTATIVAS_MAX - tentativas_login

        print("Credenciais incorretas.")
        if restantes > 0:
            print(f"Tentativas restantes: {restantes}")

    print("Conta bloqueada.")
    return False
