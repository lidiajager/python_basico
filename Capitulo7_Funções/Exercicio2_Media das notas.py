def calcular_media(n1, n2, n3, n4):
    media = (n1 + n2 + n3 + n4) / 4
    return media

# Entrada de dados
nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))
nota3 = float(input("Digite sua terceira nota: "))
nota4 = float(input("Digite sua quarta nota: "))

# Chamando a função e guardando o resultado
resultado = calcular_media(nota1, nota2, nota3, nota4)

print(f"A sua média é: {resultado}")