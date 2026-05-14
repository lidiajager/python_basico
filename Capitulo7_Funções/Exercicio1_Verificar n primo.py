def eh_primo(n):
    divisores = 0
    for i in range(1, n + 1):
        if n % i == 0:
            divisores += 1

    if divisores == 2:
        return True
    else:
        return False


# Agora usamos a função:
numero = int(input("Digite um número: "))

if eh_primo(numero):
    print(f"{numero} é primo!")
else:
    print(f"{numero} não é primo.")
