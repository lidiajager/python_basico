try:
    x = int(input("Digite um número: "))
    y = int(input("Digite outro número: "))
    resultado = x / y

except ValueError:
    print("Digite apenas números inteiros.")
except ZeroDivisionError:
    print("Divisão por zero não é permitida.")
else:
    print("O resultado da divisão é:", resultado)
finally:
    print("Fim do programa.")



