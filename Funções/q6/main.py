"""
Crie uma função que receba o preço de um produto:
- adicione 15% de imposto. Retorne o valor final com imposto.
"""
def compra(preco_produto: float) -> str:
    imposto = preco_produto + (preco_produto * 0.15)
    return imposto
preco_produto = float(input("Digite o preço do produto: "))
print(compra(preco_produto))
