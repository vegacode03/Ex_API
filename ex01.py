'''1. Um posto está vendendo combustíveis com a seguinte tabela de descontos:
Álcool:
• até 20 litros: desconto de 3% por litro
• acima de 20 litros: desconto de 5% por litro
Gasolina:
• até 20 litros: desconto de 4% por litro
• acima de 20 litros: desconto de 6% por litro
Escreva um algoritmo que leia o número de litros vendidos, o tipo de combustível (codificado
da seguinte forma: A-álcool, G-gasolina), calcule e imprima o valor a ser pago pelo cliente
sabendo-se que o preço do litro da gasolina é R$ 2,50 o preço do litro do álcool é R$ 1,90.'''

litros = float(input('Quantos litros abastecido? R:'))
tipo = input('Tipo do combustivel abastecido, A ou G? R:')
preco_alcool = 1.90
preco_gasolina = 2.50

if tipo == 'A' or tipo == 'a':
    preco_litro = preco_alcool
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05

elif tipo == 'G' or tipo == 'g':
    preco_litro = preco_gasolina
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06

else:
    print('Tipo de combustivel inválido')

valor_litros = litros * preco_litro
valor_desconto = valor_litros * desconto
valor_total = valor_litros - valor_desconto

print(f'Valor a ser pago: R$ {valor_total:.2f}')