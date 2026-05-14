class ContaBancaria:

    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self):
        valor = float(input("Digite o valor do depósito: "))
        self.saldo += valor
        print(f"Depósito de {valor} realizado.")
        print(f"Saldo atual: {self.saldo}")

    def sacar(self):
        saque = float(input("Digite o valor do saque: "))

        if saque <= self.saldo:
            self.saldo -= saque
            print(f"Saque realizado.")
            print(f"Saldo atual: {self.saldo}")
        else:
            print("Você não tem saldo suficiente.")


# Criando a conta
conta = ContaBancaria(100)

# Chamando os métodos
conta.depositar()
conta.sacar()