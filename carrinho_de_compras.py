class CarrinhoCompras:
    """Sistema de carrinho de compras com adição, remoção, total e desconto."""

    DESCONTO_MAXIMO = 20

    def __init__(self):
        self._itens = {}

    def adicionar_item(self, nome, preco, quantidade=1):
        if preco < 0 or quantidade <= 0:
            raise ValueError("Preço e quantidade devem ser valores positivos.")

        if nome in self._itens:
            self._itens[nome]["quantidade"] += quantidade
        else:
            self._itens[nome] = {"preco": preco, "quantidade": quantidade}

    def remover_item(self, nome, quantidade=None):
        if nome not in self._itens:
            raise KeyError(f"Item '{nome}' não encontrado no carrinho.")

        if quantidade is None or quantidade >= self._itens[nome]["quantidade"]:
            del self._itens[nome]
        else:
            self._itens[nome]["quantidade"] -= quantidade

    def calcular_total(self):
        if not self._itens:
            return 0.0

        return sum(item["preco"] * item["quantidade"] for item in self._itens.values())

    def aplicar_desconto(self, percentual):
        if percentual < 0:
            raise ValueError("O desconto não pode ser negativo.")

        percentual_aplicado = min(percentual, self.DESCONTO_MAXIMO)
        total = self.calcular_total()
        return total * (1 - percentual_aplicado / 100)
