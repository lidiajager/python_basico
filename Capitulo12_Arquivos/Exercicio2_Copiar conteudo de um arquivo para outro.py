with open('Texte_importacao.txt', 'r') as arquivo:
    texto = arquivo.read()
    print(texto)

with open('Texte_importacao.txt', 'w') as arquivo:
    arquivo.write(texto)
    print(f"Sua mensagem foi copiada com sucesso")
    
