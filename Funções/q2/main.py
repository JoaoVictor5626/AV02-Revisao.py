""""
Crie uma função que recebe o preço do produto e aplica um desconto de
10% (retorna o valor com desconto)
"""
def compra(preco_produto: float) -> float:
    desconto = preco_produto - (preco_produto * 0.10)
    return desconto
preco_produto = float(input("Digite o preço do produto: "))
print(f"Preço com desconto: R${compra(preco_produto):.2f}")