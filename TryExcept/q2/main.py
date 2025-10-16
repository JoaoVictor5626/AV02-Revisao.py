"""
q2
Peça ao usuário para digitar um número. Use try ... except para tratar a
exceção caso ele digite algo que não seja número (ex: texto).
"""
try:
    numero = int(input("Digite um número: "))
    print(numero)
except ValueError:
    print("Erro: Digite um número!")
