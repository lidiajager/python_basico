nome_arquivo = (input("Digite o nome do arquivo de texto: "))

with open('Texte_importacao.txt','r') as arquivo:
    texto = arquivo.read()
    print(texto)

texto_separado = texto.split()


print(len(texto_separado))