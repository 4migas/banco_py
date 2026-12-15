from dataclasses import dataclass, field
from getpass import getpass

import config as c


# Utilizador
@dataclass
class Utilizador:
    nome: str
    idade: int
    senha: str = field(repr=False)
    pin: str = field(repr=False)
    bloqueado: bool = field(default=False, repr=False)


    # Criar utilizador
    @staticmethod
    def criar_utilizador() -> Utilizador:
        nome = Utilizador.pedir_nome()
        idade = Utilizador.pedir_idade(nome)

        senha = Utilizador.criar_senha()
        Utilizador.confirmar_credenciais(senha, "Confirme a palavra-passe: ")
        print("Palavra-passe criada.")

        pin = Utilizador.criar_pin()
        Utilizador.confirmar_credenciais(pin, "Confirme o PIN: ")
        print("PIN confirmado.")

        return Utilizador(nome, idade, senha, pin)


    # Nome
    @staticmethod
    def pedir_nome() -> str:
        while True:
            nome = input("\nInsira o seu nome: ").strip().title()
            letras = nome.replace(" ", "")

            if letras.isalpha() and len(letras) >= 3:
                return nome
            print("O nome só pode conter letras e ter pelo menos 3 caracteres.")


    # Idade
    @staticmethod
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


    # Validar palavra-passe
    @staticmethod
    def validar_senha(senha: str) -> bool:
        tem_maiuscula = any(caracter.isupper() for caracter in senha)
        tem_numero = any(caracter.isdigit() for caracter in senha)

        return len(senha) >= c.TAMANHO_SENHA and tem_maiuscula and tem_numero


    # Criar palavra-passe
    @staticmethod
    def criar_senha() -> str:
        print("\nVamos criar uma palavra-passe. Tem de ter:")
        print(f"- no mínimo {c.TAMANHO_SENHA} caracteres")
        print("- uma letra MAIÚSCULA")
        print("- um número")

        while True:
            senha = getpass("\nInsira uma palavra-passe: ")

            if Utilizador.validar_senha(senha):
                print("Palavra-passe válida.")
                return senha
            print("Palavra-passe inválida.")


    # PIN
    @staticmethod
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


    # Confirmar credenciais
    @staticmethod
    def confirmar_credenciais(valor: str, mensagem: str) -> None:
        while True:
            confirmacao = getpass(mensagem)
            if confirmacao == valor:
                return

            print("Não coincide. Tente outra vez.")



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

            if senha_login == self.senha and pin_login == self.pin:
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
