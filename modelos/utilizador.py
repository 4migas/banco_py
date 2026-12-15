import hashlib
import hmac
import os
import re
import string
from dataclasses import dataclass, field
from getpass import getpass

import config as c

# Palavra do nome (letras, com hífen ou apóstrofo no meio)
PALAVRA = re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*")

# Palavras que ficam em minúsculas
PARTICULAS = {"de", "da", "do", "das", "dos", "e"}


# Utilizador
@dataclass(eq=False)
class Utilizador:
    nome: str
    idade: int
    senha_hash: bytes = field(repr=False)
    pin_hash: bytes = field(repr=False)
    sal: bytes = field(repr=False)
    bloqueado: bool = field(default=False, repr=False)

    # Verificar dados
    def __post_init__(self) -> None:
        if not isinstance(self.nome, str) or not Utilizador.validar_nome(self.nome):
            raise ValueError(f"Nome inválido: {self.nome!r}")
        if (
            type(self.idade) is not int
            or not c.IDADE_MINIMA <= self.idade <= c.IDADE_MAXIMA
        ):
            raise ValueError(f"Idade inválida: {self.idade!r}")

    # Criar utilizador
    @staticmethod
    def criar_utilizador() -> "Utilizador":
        nome = Utilizador.pedir_nome()
        idade = Utilizador.pedir_idade(nome)

        while True:
            senha = Utilizador.criar_senha()
            if Utilizador.confirmar_credenciais(senha, "Confirme a palavra-passe: "):
                break
        print("Palavra-passe criada.")

        while True:
            pin = Utilizador.criar_pin()
            if Utilizador.confirmar_credenciais(pin, "Confirme o PIN: "):
                break
        print("PIN confirmado.")

        sal = os.urandom(16)
        senha_hash = Utilizador.cifrar(senha, sal)
        pin_hash = Utilizador.cifrar(pin, sal)

        return Utilizador(nome, idade, senha_hash, pin_hash, sal)

    # Cifrar
    @staticmethod
    def cifrar(texto: str, sal: bytes) -> bytes:
        return hashlib.pbkdf2_hmac("sha256", texto.encode(), sal, c.ITERACOES)

    # Validar nome
    @staticmethod
    def validar_nome(nome: str) -> bool:
        palavras = nome.split()

        return (
            c.NOME_MINIMO <= len(nome) <= c.NOME_MAXIMO
            and all(PALAVRA.fullmatch(palavra) for palavra in palavras)
            and all(
                len(palavra) >= 2 or palavra.lower() in PARTICULAS
                for palavra in palavras
            )
        )

    # Arrumar nome
    @staticmethod
    def arrumar_nome(nome: str) -> str:
        palavras = nome.lower().split()

        return " ".join(
            palavra if numero > 0 and palavra in PARTICULAS else palavra.title()
            for numero, palavra in enumerate(palavras)
        )

    # Nome
    @staticmethod
    def pedir_nome() -> str:
        while True:
            nome = Utilizador.arrumar_nome(input("\nInsira o seu nome: "))

            if Utilizador.validar_nome(nome):
                return nome
            print(
                f"Nome inválido. Use só letras (pode ter - ou '), "
                f"entre {c.NOME_MINIMO} e {c.NOME_MAXIMO} caracteres."
            )

    # Idade
    @staticmethod
    def pedir_idade(nome: str) -> int:
        while True:
            idade = input(f"Qual é a sua idade, {nome}? ").strip()

            if re.fullmatch(r"[1-9][0-9]{0,2}", idade):
                idade = int(idade)

                if c.IDADE_MINIMA <= idade <= c.IDADE_MAXIMA:
                    return idade

            print(
                f"Idade inválida (tem de ter entre {c.IDADE_MINIMA} "
                f"e {c.IDADE_MAXIMA} anos)."
            )

    # Validar palavra-passe
    @staticmethod
    def validar_senha(senha: str) -> bool:
        tem_maiuscula = any(caracter.isupper() for caracter in senha)
        tem_minuscula = any(caracter.islower() for caracter in senha)
        tem_numero = any(caracter in string.digits for caracter in senha)
        tem_espacos = any(caracter.isspace() for caracter in senha)

        return (
            c.TAMANHO_SENHA <= len(senha) <= c.TAMANHO_SENHA_MAXIMO
            and tem_maiuscula
            and tem_minuscula
            and tem_numero
            and not tem_espacos
        )

    # Criar palavra-passe
    @staticmethod
    def criar_senha() -> str:
        print("\nVamos criar uma palavra-passe. Tem de ter:")
        print(f"- entre {c.TAMANHO_SENHA} e {c.TAMANHO_SENHA_MAXIMO} caracteres")
        print("- uma letra MAIÚSCULA e uma minúscula")
        print("- um número (0 a 9)")
        print("- nenhum espaço")

        while True:
            senha = getpass("\nInsira uma palavra-passe: ")

            if Utilizador.validar_senha(senha):
                print("Palavra-passe válida.")
                return senha
            print("Palavra-passe inválida.")

    # Validar PIN
    @staticmethod
    def validar_pin(pin: str) -> bool:
        return (
            len(pin) == c.TAMANHO_PIN
            and pin.isascii()
            and pin.isdecimal()
            and len(set(pin)) > 1
            and pin not in "0123456789"
            and pin not in "9876543210"
        )

    # PIN
    @staticmethod
    def criar_pin() -> str:
        while True:
            pin = getpass(f"\nInsira um PIN de {c.TAMANHO_PIN} algarismos: ")

            if Utilizador.validar_pin(pin):
                print("PIN válido.")
                return pin
            print("PIN inválido (não pode ter algarismos todos iguais nem seguidos, como 1234).")

    # Confirmar credenciais
    @staticmethod
    def confirmar_credenciais(valor: str, mensagem: str) -> bool:
        for tentativa in range(1, c.TENTATIVAS_MAX + 1):
            if getpass(mensagem) == valor:
                return True

            restantes = c.TENTATIVAS_MAX - tentativa
            if restantes > 0:
                print(f"Não coincide. Tentativas restantes: {restantes}")

        print("Não coincide. Vamos escolher outra vez.")
        return False

    # Login
    def login(self) -> bool:
        if self.bloqueado:
            print("Conta bloqueada. Contacte o banco.")
            return False

        print("\nFaça login para continuar.")
        tentativas_login = 0

        while tentativas_login < c.TENTATIVAS_MAX:
            senha_login = getpass("Insira a palavra-passe: ")
            pin_login = getpass("Insira o PIN: ")

            senha_certa = hmac.compare_digest(
                Utilizador.cifrar(senha_login, self.sal), self.senha_hash
            )
            pin_certo = hmac.compare_digest(
                Utilizador.cifrar(pin_login, self.sal), self.pin_hash
            )

            if senha_certa and pin_certo:
                print("Login efetuado com sucesso.")
                return True

            tentativas_login += 1
            restantes = c.TENTATIVAS_MAX - tentativas_login

            print("Credenciais incorretas.")
            if restantes > 0:
                print(f"Tentativas restantes: {restantes}")

        self.bloqueado = True
        print("Conta bloqueada.")
        return False
