from decimal import Decimal

# Utilizador
IDADE_MINIMA = 18
IDADE_MAXIMA = 120
TAMANHO_SENHA = 9
TAMANHO_PIN = 4
TENTATIVAS_MAX = 3

# Conta
SALDO_INICIAL = 800
DEPOSITO_MAXIMO = 10000
VALORES = [20, 40, 60, 100, 200]

# Ainda não usados
LIMITE_DE_LEVANTAMENTO = 400
LIMITE_DE_LEVANTAMENTO_POR_SESSAO = 600
COMISSAO_DE_TRANSFERENCIA = Decimal("1.5")

# Menu
OPCOES = {
    "1": "Depositar dinheiro",
    "2": "Levantar dinheiro",
    "3": "Transferir dinheiro",
    "4": "Consultar saldo",
    "5": "Dados da conta",
    "6": "Histórico de operações",
    "7": "Estatísticas da conta",
    "0": "Sair",
}
