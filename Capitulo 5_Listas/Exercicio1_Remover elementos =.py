from numpy.ma.core import append

numeros = [1,2,2,3,4,4,5,6]
print(numeros)

numeros_sem_repeticoes = []
for i in numeros:
    if i not in numeros_sem_repeticoes:
       numeros_sem_repeticoes.append(i)

print(numeros_sem_repeticoes)

#numeros[2] = 3 _ para colocar um número 3 na posição 2
#nummeros.insert(8, 7) _ para adicionar na posição 8 o número 7
#numeros.remove(3) _ para deletar o numero 3 da lista
#numeros = len(numeros) _ para ler quantos itens ha na lista


