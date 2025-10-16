"""
Seu sistema deverá ser composto por 2 arquivos (main.py e 
funcoes_bolsa.py)
a. Em funcoes_bolsa deverá existir uma função que verifique se o valor recebido nesta é > que 
150.99. Caso positivo retorne: “Ação está cara! Compre com cuidado.”. Caso negativo: “Ação 
está barata!”
b. No main.py permita que o usuário digite o valor da ação e envie para função que você criou 
para validar se está cara ou barata
"""
from funcoes_bolsa import bolsa

valor_acao = float(input("Digite o valor da ação: "))
mensagem = bolsa(valor_acao)
print(mensagem)