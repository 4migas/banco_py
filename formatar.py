from decimal import Decimal


# Euros (formato português: 1 234,50 €)
def euros(valor: Decimal | int) -> str:
    texto = f"{valor:,.2f}"
    return texto.replace(",", " ").replace(".", ",") + " €"
