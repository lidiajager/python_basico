numeros = [10, 20, 30, 40, 50]

try:
    indice = int(input("Digite o índice que deseja acessar (0 a 4): "))

    elemento = numeros[indice]
    print(f"O elemento no índice {indice} é: {elemento}")

except IndexError:
    print("Erro: O índice informado é inválido (fora dos limites da lista).")

except ValueError:
    print("Erro: Por favor, digite apenas números inteiros.")

print("Fim da verificação.")

#Tipos de erros:
#except ValueError:
    #print("Número inválido")

#except TypeError:
    #print("Este indice nao existe")

#except Exception as e:
    #print("Erro inesperado",e)

#finally:
    #print("fim")
