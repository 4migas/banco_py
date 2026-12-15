from decimal import Decimal

# Utilizador
NOME_MINIMO = 3
NOME_MAXIMO = 60
IDADE_MINIMA = 18
IDADE_MAXIMA = 120
TAMANHO_SENHA = 9
TAMANHO_SENHA_MAXIMO = 64
TAMANHO_PIN = 4
TENTATIVAS_MAX = 3

# Segurança
ITERACOES = 600_000

# Conta
SALDO_INICIAL = 0
DEPOSITO_MAXIMO = 10000
VALORES = [20, 40, 60, 100, 200]
LIMITE_DE_LEVANTAMENTO = 400
LIMITE_DE_LEVANTAMENTO_POR_SESSAO = 600

# Ainda não usados
COMISSAO_DE_TRANSFERENCIA = Decimal("1.5")

# Menu
OPCOES = {
    "1": "Depositar dinheiro",
    "2": "Levantar dinheiro",
    "3": "Consultar saldo",
    "4": "Dados da conta",
    "0": "Sair",
}
