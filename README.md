# Sistema de Carrinho de Compras

## Missão

Implementar um carrinho de compras em Python com testes unitários (`pytest`), validando regras de negócio de forma automática.

Funcionalidades:
- Adicionar e remover itens
- Calcular o total do carrinho
- Aplicar desconto (máximo de 20%)

Regras:
- Carrinho vazio retorna total `0`
- Desconto acima de 20% é limitado a 20%

## Estrutura

```text
cenario de teste/
├── carrinho_de_compras.py       # Classe CarrinhoCompras
├── test_carrinho_de_compras.py  # Testes unitários
├── requirements.txt             # Dependências
└── README.md
```

## Execução

**Requisitos:** Python 3.10+

1. Instalar dependências:

```bash
pip install -r requirements.txt
```

2. Rodar os testes:

```bash
pytest -v
```

3. (Opcional) Gerar relatório HTML:

```bash
pip install pytest-html
pytest --html=relatorio.html --self-contained-html
```

## Classe principal

`CarrinhoCompras` (`carrinho_de_compras.py`):

| Método | Descrição |
|--------|-----------|
| `adicionar_item(nome, preco, quantidade=1)` | Adiciona ou incrementa um item |
| `remover_item(nome, quantidade=None)` | Remove item total ou parcialmente |
| `calcular_total()` | Retorna a soma dos itens |
| `aplicar_desconto(percentual)` | Retorna o total com desconto aplicado |
