import re

def validar_senha(senha):
    padrao = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d]{8,}$"
    if re.match(padrao, senha):
        return True
    return False
senha = input("Digite sua senha: ")
if validar_senha(senha):
    print("Senha valida!")
else:
    print("Senha invalida!")

