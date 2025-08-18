'''5. O cardápio de uma lanchonete é o seguinte:
Especificação Código Preço
Cachorro Quente 100 R$ 1,20
Bauru Simples 101 R$ 1,30
Bauru com ovo 102 R$ 1,50
Hambúrguer 103 R$ 1,20
Cheeseburguer 104 R$ 1,30
Refrigerante 105 R$ 1,00
Faça um programa que leia o código dos itens pedidos e as quantidades desejadas. Calcule
e mostre o valor a ser pago por item (preço * quantidade) e o total geral do pedido.
Considere que o cliente deve informar quando o pedido deve ser encerrado.'''

cardapio = {
    100: ("Cachorro Quente", 1.20),
    101: ("Bauru Simples", 1.30),
    102: ("Bauru com ovo", 1.50),
    103: ("Hambúrguer", 1.20),
    104: ("Cheeseburguer", 1.30),
    105: ("Refrigerante", 1.00)
}

print("CARDÁPIO")
for codigo in cardapio:
    nome, preco = cardapio[codigo]
    print(f"{codigo} - {nome} - R$ {preco:.2f}")

total_geral = 0

while True:
    print("\nDigite o código do item que deseja (ou 0 para encerrar):")
    codigo = int(input("Código: "))

    if codigo == 0:
        break

    if codigo in cardapio:
        quantidade = int(input("Quantidade: "))
        nome, preco = cardapio[codigo]
        total_item = preco * quantidade
        total_geral += total_item
        print(f"{quantidade} x {nome} = R$ {total_item:.2f}")
    else:
        print("Código inválido.")


print(f"\nTotal a pagar: R$ {total_geral:.2f}")
