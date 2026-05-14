entrada = input("Digite uma frase: ")

contagem = {}

for caracter in entrada:
    contagem[caracter] = contagem.get(caracter, 0) + 1

for caractere, quantidade in contagem.items():
    print(f"{caractere}: {quantidade}")