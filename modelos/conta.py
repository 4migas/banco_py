from decimal import Decimal, InvalidOperation

import config as c
from modelos.utilizador import Utilizador

class Conta:
    def __init__(self, titular: Utilizador, saldo: Decimal):
        self.titular = titular
        self.saldo = saldo

    
    def depositar(self) -> None:
        texto = input("Quanto deseja depositar? ").strip().replace(",", ".")

        try:
            valor = Decimal(texto)
        except InvalidOperation:
            print("Valor Invalido")
            return

        # Aceita no máximo 2 casas decimais (cêntimos)
        if valor.is_finite() and 0 < valor <= c.DEPOSITO_MAXIMO and valor.as_tuple().exponent >= -2:
            self.saldo += valor
            print(f"Depositou {valor:.2f}€. Novo Saldo: {self.saldo:.2f}€")
            return

        print("Valor Invalido")



    # Levantar Dinheiro------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def levantar_dinheiro(self) -> None:
        for numero, quantia in enumerate(c.VALORES, start=1):
            print(f"{numero} - {quantia}€")

        escolha = input("Escolha um valor: ").strip()
        if not escolha.isdecimal() or not 1 <= int(escolha) <= len(c.VALORES):
            print("Opção inválida")
            return

        quantia = c.VALORES[int(escolha) - 1]
        if quantia > self.saldo:
            print(f"Saldo insuficiente. Saldo disponível: {self.saldo:.2f}€")
            return

        self.saldo -= quantia
        print(f"Levantou {quantia}€. Novo Saldo: {self.saldo:.2f}€")