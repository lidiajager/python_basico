nota_alunos = {}

nota_alunos['Pedro'] = 6.7, 8.5, 10.0
nota_alunos['Tiago'] = 8.5, 6.5, 7.5
nota_alunos['João'] = 9.0, 8.0, 8.0

print(nota_alunos)

def calcular_media():
    for aluno, notas in nota_alunos.items():
        media = sum(notas) / 3
        print(f"Média de {aluno}: {round(media, 2)}")

calcular_media()