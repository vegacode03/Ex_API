'''7. Faça um programa que leia um número indeterminado de valores numéricos, encerrando
a entrada de dados quando for informado um valor igual a −1 (que não deve ser
armazenado). Após esta entrada de dados, faça:
• Mostre a quantidade de valores que foram lidos;
• Exiba todos os valores na ordem em que foram informados, um ao lado do outro;
• Exiba todos os valores na ordem inversa à que foram informados, um ao lado do outro;
• Calcule e mostre a soma dos valores;
• Calcule e mostre a média dos valores;
• Calcule e mostre a quantidade de valores acima da média calculada;'''

valores = []

print("Digite os números (digite -1 para encerrar):")
while True:
    numero = int(input("Número: "))
    if numero == -1:
        break
    valores.append(numero)

if len(valores) == 0:
    print("Nenhum valor foi inserido.")
else:
    quantidade = len(valores)

    print("\nValores na ordem informada:")
    for v in valores:
        print(v, end=" ")

    print("\nValores na ordem inversa:")
    for i in range(len(valores) - 1, -1, -1):
        print(valores[i], end=" ")

    soma = 0
    for v in valores:
        soma

    media = soma / quantidade

    acima_media = 0
    for v in valores:
        if v > media:
            acima_media += 1

    print(f"\n\nQuantidade de valores lidos: {quantidade}")
    print(f"Soma dos valores: {soma}")
    print(f"Média dos valores: {media:.2f}")
    print(f"Quantidade de valores acima da média: {acima_media}")