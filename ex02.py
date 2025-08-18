'''2. Faça um programa para um caixa eletrônico. O programa deverá perguntar ao usuário a
valor do saque e depois informar quantas notas de cada valor serão fornecidas. As notas
disponíveis serão as de 1, 5, 10, 50 e 100 reais. O valor mínimo é de 10 reais e o máximo
de 600 reais. O programa não deve se preocupar com a quantidade de notas existentes
na máquina.
• Exemplo 1: Para sacar a quantia de 256 reais, o programa fornece duas notas de 100,
uma nota de 50, uma nota de 5 e uma nota de 1;
• Exemplo 2: Para sacar a quantia de 399 reais, o programa fornece três notas de 100, uma
nota de 50, quatro notas de 10, uma nota de 5 e quatro notas de 1.'''

valor = float(input('Digite o valor do saque (entre 10 e 600 reais): '))

if valor < 10 or valor > 600:
    print('Valor inválido! O saque deve ser entre 10 e 600 reais!')
else:
    notas_100 = valor // 100
    valor = valor % 100

    notas_50 = valor // 50
    valor = valor % 50

    notas_10 = valor // 10
    valor = valor % 10

    notas_5 = valor // 5
    valor = valor % 5

    notas_1 = valor

    print('Notas fornecidas:')
    if notas_100 > 0:
        print(f'{notas_100:.0f} nota(s) de 100')
    if notas_50 > 0:
        print(f'{notas_50:.0f} nota(s) de 50')
    if notas_10 > 0:
        print(f'{notas_10:.0f} nota(s) de 10')
    if notas_5 > 0:
        print(f'{notas_5:.0f} nota(s) de 5')
    if notas_1 > 0:
        print(f'{notas_1:.0f} nota(s) de 1')
