import Meu_programa

a = int(input("Digite o primeiro numero: "))
b = int(input("Digite o segundo numero: "))

#Sempre cria-se uma variável = chamapasta.chamafunção(dado)
soma = Meu_programa.somar(a,b)
subtracao = Meu_programa.subtrair(a,b)
divisao = Meu_programa.dividir(a,b)
multiplicacao = Meu_programa.multiplicar(a,b)

print(f"{a}+{b}={soma}, {a}-{b}={subtracao}, {a}/{b}={divisao}, {a}*{b}={multiplicacao}")
