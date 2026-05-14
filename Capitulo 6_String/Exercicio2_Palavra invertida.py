palavra = str(input("Digite uma palavra: "))
palavra_invertida = palavra[::-1]
print(palavra_invertida)

#Comando	O que o Python entende	Resultado para
# "Python"
#[0]	"Me dê apenas a primeira letra."	"P"
#[-1]	"Me dê apenas a última letra."	"n"
#[::2]	"Pegue tudo, mas pulando de 2 em 2."	"Pto"
#[::-1]	"Pegue tudo, começando do fim para o início."	"nohtyP"

# : começo, : meio e -1 fim (::-1)