class Contato:
    def __init__ (self, nome, telefone):
        self.telefone = telefone
        self.nome = nome


    def exibir_info (self):
        print(f"Nome:{self.nome},Telefone: {self.telefone}")


# contatos = [] -criando uma lista vazia

# criando objetos para classe contatos:

c1 = Contato ("Guidian", 111111)
c2 = Contato("Lidia", 222222)
c3 = Contato("Ana", 333333)
c4 = Contato("Pedro", 444444)
c5 = Contato("Fernanda", 555555)

# adicionando os objetos a lista:
contatos = [c1, c2, c3, c4, c5]

# criando um loop para exibir todos os objetos
for i in contatos:
    i.exibir_info()
    print("______")






 #Chamar métodos
