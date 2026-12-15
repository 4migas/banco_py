# A conta bancária e as operações que mexem no saldo.

from decimal import Decimal, InvalidOperation

import config as c
from modelos.utilizador import Utilizador


# Conta bancária de um utilizador.
# O saldo usa Decimal (e não float) para as contas com dinheiro serem exatas:
# com float, 0.1 + 0.2 dá 0.30000000000000004.
class Conta:
    # Cria a conta com o seu titular e o saldo inicial.
    def __init__(self, titular: Utilizador, saldo: Decimal):
        self.titular = titular
        self.saldo = saldo

    # Pede um valor e soma-o ao saldo, se for válido.
    # Aceita vírgula ou ponto (10,50 ou 10.50).
    def depositar(self) -> None:
        texto = input("Quanto deseja depositar? ").strip().replace(",", ".")

        # Se não for um número (ex: "abc"), o Decimal dá erro e apanhamo-lo aqui.
        try:
            valor = Decimal(texto)
        except InvalidOperation:
            print("Valor inválido.")
            return

        # Tem de ser um número normal (não infinito), maior que 0,
        # até DEPOSITO_MAXIMO e com no máximo 2 casas decimais (cêntimos).
        if (
            valor.is_finite()
            and 0 < valor <= c.DEPOSITO_MAXIMO
            and valor.as_tuple().exponent >= -2
        ):
            self.saldo += valor
            print(f"Depositou {valor:.2f}€. Novo saldo: {self.saldo:.2f}€")
            return

        print(f"Valor inválido (máximo {c.DEPOSITO_MAXIMO}€ por depósito).")

    # Mostra os valores de VALORES, pede um e tira-o do saldo.
    # Não deixa levantar mais do que o saldo disponível.
    def levantar(self) -> None:
        for numero, quantia in enumerate(c.VALORES, start=1):
            print(f"{numero} - {quantia}€")

        escolha = input("Escolha um valor: ").strip()
        if not escolha.isdecimal() or not 1 <= int(escolha) <= len(c.VALORES):
            print("Opção inválida.")
            return

        # A lista começa em 0, por isso a opção 1 é VALORES[0].
        quantia = c.VALORES[int(escolha) - 1]
        if quantia > self.saldo:
            print(f"Saldo insuficiente. Saldo disponível: {self.saldo:.2f}€")
            return

        self.saldo -= quantia
        print(f"Levantou {quantia:.2f}€. Novo saldo: {self.saldo:.2f}€")
