from datetime import datetime

data_nascimento_str = input("Digite sua data de nascimento (ano-mes-dia): ")

data_nascimento = datetime.strptime(data_nascimento_str, "%Y-%m-%d")

data_atual = datetime.now()

idade = data_atual.year - data_nascimento.year - (
    (data_atual.month, data_atual.day) < (data_nascimento.month, data_nascimento.day)
)

print("Sua idade é:", idade)