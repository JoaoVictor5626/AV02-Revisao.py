"""
q4
Crie uma função chamada dividir(a, b) que: Retorne o resultado de a / b Use
try...except para evitar erro de divisão por zero Retorne uma mensagem de
erro se isso acontecer
"""
def dividir(a: float, b: float) -> str:
    try:
        resultado = a / b
        print(f"Resultado da divisão: {resultado}")
    except ZeroDivisionError:
        print("Erro: Não é possível dividir por zero!")

a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
dividir(a, b)