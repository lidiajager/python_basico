palavra = str(input("Digite uma palavra: "))
vogais = ["a","e","i","o","u"]
contador = 0

for letra in palavra:
    if letra in vogais:
        contador += 1

print(f"A palavra '{palavra}' tem {contador} vogais.")

# f = f-string (tem função de concatenar strings = +) mas tem q usar {}


