'''4. Desenvolver um programa para verificar a nota dos alunos em uma prova com 10
questões. O programa deve seguir os seguintes passos:
• Perguntar ao aluno a resposta de cada uma das 10 questões.
• Comparar as respostas fornecidas pelo aluno com o gabarito da prova.
• Calcular o total de acertos, atribuindo 1 ponto para cada resposta correta.
• Após cada aluno utilizar o sistema, perguntar se outro aluno deseja fazer a prova.
Após todos os alunos terem respondido, o programa deve informar:
• O maior e o menor número de acertos entre os alunos.
• O total de alunos que utilizaram o sistema.
• A média das notas da turma.'''

gabarito = ['A', 'B', 'C', 'D', 'E', 'A', 'B', 'C', 'D', 'E']

notas = []

continuar = "S"
while continuar == "S" or continuar == "s":
    print('\nProva de multipla escolha de A até E')
    print("Informe as alternativas da prova:")

    acertos = 0

    for i in range(10):
        resposta = input(f"Resposta da questão {i + 1}: ")
        if resposta == gabarito[i]:
            acertos += 1

    print(f"Você acertou {acertos} questões).")
    notas.append(acertos)

    continuar = input("Outro aluno vai fazer a prova? (S/N): ")

total_alunos = len(notas)
maior_nota = max(notas)
menor_nota = min(notas)
media_turma = sum(notas) / total_alunos

print("\n=== Estatísticas da Turma ===")
print(f"Total de alunos: {total_alunos}")
print(f"Maior nota: {maior_nota}")
print(f"Menor nota: {menor_nota}")
print(f"Média da turma: {media_turma:.2f}")

