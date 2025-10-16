"""
q1
Peça ao usuário dois números e mostre o resultado da divisão. Use try ... 
except para tratar o caso em que o usuário digite zero no divisor.
"""
try:
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    divisao = numero1 / numero2
    print(f"Resultado da divisão: {divisao:.2f}")
except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero!")
