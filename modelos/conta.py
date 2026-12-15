from decimal import Decimal, InvalidOperation

import config as c
from modelos.utilizador import Utilizador


# Conta
class Conta:
    # Criar conta
    def __init__(self, titular: Utilizador, saldo: Decimal):
        self.titular = titular
        self.saldo = saldo

    # Depositar
    def depositar(self) -> None:
        texto = input("Quanto deseja depositar? ").strip().replace(",", ".")

        try:
            valor = Decimal(texto)
        except InvalidOperation:
            print("Valor inválido.")
            return

        if (
            valor.is_finite()
            and 0 < valor <= c.DEPOSITO_MAXIMO
            and valor.as_tuple().exponent >= -2
        ):
            self.saldo += valor
            print(f"Depositou {valor:.2f}€. Novo saldo: {self.saldo:.2f}€")
            return

        print(f"Valor inválido (máximo {c.DEPOSITO_MAXIMO}€ por depósito).")

    # Levantar
    def levantar(self) -> None:
        for numero, quantia in enumerate(c.VALORES, start=1):
            print(f"{numero} - {quantia}€")

        escolha = input("Escolha um valor: ").strip()
        if not escolha.isdecimal() or not 1 <= int(escolha) <= len(c.VALORES):
            print("Opção inválida.")
            return

        quantia = c.VALORES[int(escolha) - 1]
        if quantia > self.saldo:
            print(f"Saldo insuficiente. Saldo disponível: {self.saldo:.2f}€")
            return

        self.saldo -= quantia
        print(f"Levantou {quantia:.2f}€. Novo saldo: {self.saldo:.2f}€")
