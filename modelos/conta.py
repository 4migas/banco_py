import re
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation

import config as c
from formatar import euros
from modelos.utilizador import Utilizador


# Conta
@dataclass(eq=False)
class Conta:
    titular: Utilizador
    saldo: Decimal
    levantado_sessao: Decimal = field(default=Decimal("0"), repr=False)

    # Verificar dados
    def __post_init__(self) -> None:
        if not isinstance(self.titular, Utilizador):
            raise TypeError("O titular tem de ser um Utilizador.")

        try:
            self.saldo = Decimal(str(self.saldo))
        except InvalidOperation:
            raise ValueError(f"Saldo inválido: {self.saldo!r}") from None

        if not self.saldo.is_finite() or self.saldo < 0:
            raise ValueError(f"Saldo inválido: {self.saldo!r}")

    # Depositar
    def depositar(self) -> None:
        texto = input("Quanto deseja depositar? ").strip().removesuffix("€").strip()

        if not re.fullmatch(r"[0-9]+([.,][0-9]{1,2})?", texto):
            print("Valor inválido. Escreva só o número, sem pontos de milhar.")
            print("Exemplos: 50 ou 1000,25")
            return

        valor = Decimal(texto.replace(",", "."))

        if valor == 0:
            print("O valor tem de ser maior que 0.")
            return
        if valor > c.DEPOSITO_MAXIMO:
            print(f"O máximo por depósito é {euros(c.DEPOSITO_MAXIMO)}.")
            return

        self.saldo += valor
        print(f"Depositou {euros(valor)}. Novo saldo: {euros(self.saldo)}")

    # Levantar
    def levantar(self) -> None:
        restante = c.LIMITE_DE_LEVANTAMENTO_POR_SESSAO - self.levantado_sessao
        disponiveis = [
            quantia
            for quantia in c.VALORES
            if quantia <= self.saldo
            and quantia <= restante
            and quantia <= c.LIMITE_DE_LEVANTAMENTO
        ]

        if not disponiveis:
            if restante < min(c.VALORES):
                print("Atingiu o limite de levantamentos desta sessão.")
            else:
                print(f"Saldo insuficiente. Saldo disponível: {euros(self.saldo)}")
            return

        opcoes = {str(numero): quantia for numero, quantia in enumerate(disponiveis, start=1)}

        print(f"Ainda pode levantar {euros(restante)} nesta sessão.")
        for numero, quantia in opcoes.items():
            print(f"{numero} - {euros(quantia)}")
        print("0 - Cancelar")

        escolha = input("Escolha um valor: ").strip()
        if escolha == "0":
            print("Levantamento cancelado.")
            return
        if escolha not in opcoes:
            print("Opção inválida.")
            return

        quantia = opcoes[escolha]
        self.saldo -= quantia
        self.levantado_sessao += quantia
        print(f"Levantou {euros(quantia)}. Novo saldo: {euros(self.saldo)}")
