"""
Crie uma função que:
- receba peso e altura, calcule o IMC e retorne o valor. (peso/(altura**2))
- Depois, outra função deve classificar o IMC: Abaixo de 18.5 → “Abaixo do 
peso” Entre 18.5 e 24.9 → “Peso normal” 25 ou mais → “Acima do peso”
"""
def IMC(peso: float, altura: float) -> str:
    imc = peso / (altura ** 2)
    if imc >= 25:
        return "Acima do peso"
    elif 18.5 <= imc < 25:
        return "Peso normal"
    else:
        return "Abaixo do peso"

peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura: "))
print(IMC(peso, altura))
