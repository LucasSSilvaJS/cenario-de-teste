import pytest

from carrinho_de_compras import CarrinhoCompras


def test_carrinho_vazio_retorna_total_zero():
    carrinho = CarrinhoCompras()

    assert carrinho.calcular_total() == 0


def test_soma_correta_dos_itens():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Camiseta", 50.0, 2)
    carrinho.adicionar_item("Calça", 120.0, 1)

    assert carrinho.calcular_total() == 220.0


def test_adicionar_mesmo_item_incrementa_quantidade():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Livro", 30.0, 1)
    carrinho.adicionar_item("Livro", 30.0, 2)

    assert carrinho.calcular_total() == 90.0


def test_remocao_de_item():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Tênis", 200.0, 1)
    carrinho.adicionar_item("Meia", 20.0, 3)
    carrinho.remover_item("Meia")

    assert carrinho.calcular_total() == 200.0


def test_remocao_parcial_de_item():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Caneta", 5.0, 5)
    carrinho.remover_item("Caneta", 2)

    assert carrinho.calcular_total() == 15.0


def test_aplicacao_de_desconto():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Notebook", 1000.0, 1)

    total_com_desconto = carrinho.aplicar_desconto(10)

    assert total_com_desconto == 900.0


def test_desconto_maximo_de_vinte_porcento():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Monitor", 500.0, 1)

    total_com_desconto = carrinho.aplicar_desconto(30)

    assert total_com_desconto == 400.0


def test_desconto_em_carrinho_vazio():
    carrinho = CarrinhoCompras()

    assert carrinho.aplicar_desconto(10) == 0


def test_adicionar_item_com_valores_invalidos():
    carrinho = CarrinhoCompras()

    with pytest.raises(ValueError):
        carrinho.adicionar_item("Produto", -10.0, 1)

    with pytest.raises(ValueError):
        carrinho.adicionar_item("Produto", 10.0, 0)


def test_remover_item_inexistente():
    carrinho = CarrinhoCompras()

    with pytest.raises(KeyError):
        carrinho.remover_item("Inexistente")
