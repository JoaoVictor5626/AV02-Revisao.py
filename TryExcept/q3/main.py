"""
q3
Crie um código que possa gerar dois tipos de erro diferentes (ex: ValueError
e ZeroDivisionError) e trate cada um de forma separada.
"""
try:
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    divisao = numero1 / numero2
    print(f"Resultado da divisão: {divisao:.2f}")
except ValueError:
    print("Erro: Digite apenas números!")
except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero!")
