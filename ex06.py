'''6. Um funcionário de uma empresa recebe aumento salarial anualmente: Sabe-se que:
• Esse funcionário foi contratado em 1995, com salário inicial de R$ 1.000,00;
• Em 1996 recebeu aumento de 1,5% sobre seu salário inicial;
• A partir de 1997 (inclusive), os aumentos salariais sempre correspondem ao dobro do
percentual do ano anterior.
Faça um programa que determine o salário atual desse funcionário. Após concluir isto, altere
o programa permitindo que o usuário digite o salário inicial do funcionário.'''

salario = 1000.00
ano_contratacao = 1995
ano_atual = 2025
percentual = 1.5 / 100  

for ano in range(1996, ano_atual + 1):
    aumento = salario * percentual
    salario += aumento
    percentual *= 2  

print(f"Salário atual em {ano_atual}: R$ {salario:.2f}")


salario = float(input("Digite o salário inicial do funcionário: "))
ano_contratacao = 1995
ano_atual = 2025
percentual = 1.5 / 100

for ano in range(1996, ano_atual + 1):
    aumento = salario * percentual
    salario += aumento
    percentual *= 2

print(f"Salário atual em {ano_atual}: R$ {salario:.2f}")

