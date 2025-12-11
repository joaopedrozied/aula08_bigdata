alunos = []

for n in range(2):
    print(f'\n-------- Aluno {n + 1} --------')
    nome = input('Informe o nome do aluno: ')

    notas = []
    for i in range(2):
        nota = float(input(f'Informe a nota{i + 1}: '))
        notas.append(nota)
    
    media = sum(notas) / len(notas)
    print(media)

    aluno = {
        'Nome': nome,
        'Notas': notas,
        'Media': round(media, 2)
    }

    alunos.append(aluno)

# Exibindo os dados
for estudante in alunos:
    print(f'Nome: {estudante["Nome"]} - Notas: {estudante["Notas"]}    ')
    print(f'')
    print(f'Média: {estudante["Media"]}\n')
    print(estudante)