"""
Crie uma função que receba a idade de uma pessoa e retorne: "Maior de 
idade" se for 18 anos ou mais. "Menor de idade" caso contrário.
"""
def idade_pessoa(idade: float) -> str:
    if idade >= 18:
        return "Maior de idade"
    else:
        return "Menor de idade"
idade = int(input("Digite sua idade: "))
print(idade_pessoa(idade))