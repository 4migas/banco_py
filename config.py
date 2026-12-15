# Configurações do banco. Para mudar uma regra, muda-se só aqui.

from decimal import Decimal

# Utilizador
IDADE_MINIMA = 18  # anos
IDADE_MAXIMA = 120  # anos
TAMANHO_SENHA = 9  # mínimo de caracteres da palavra-passe
TAMANHO_PIN = 4  # algarismos exatos do PIN
TENTATIVAS_MAX = 3  # tentativas de login antes de bloquear a conta

# Conta (valores em euros)
SALDO_INICIAL = 800
DEPOSITO_MAXIMO = 10000  # máximo por cada depósito
VALORES = [20, 40, 60, 100, 200]  # quantias que se podem levantar

# Ainda não usados (para as opções que faltam)
LIMITE_DE_LEVANTAMENTO = 400
LIMITE_DE_LEVANTAMENTO_POR_SESSAO = 600
COMISSAO_DE_TRANSFERENCIA = Decimal("1.5")  # com aspas, para ser exato

# Menu: número da opção -> texto que aparece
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
