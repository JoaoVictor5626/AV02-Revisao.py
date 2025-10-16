"""
Crie uma função que:
a. Recebe como parâmetros Email e Senha
b. Retorna True se o email=’admin’ e senha=’admin’
"""
def login(email: str, senha: str) -> str:
    return email == 'admin' and senha == 'admin'
email = input("Digite seu email: ")
senha = input("Digite sua senha: ")
print(login(email, senha))
