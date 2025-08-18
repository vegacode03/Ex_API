'''9. Neste exercício, você irá criar um programa que solicita ao usuário a sigla de uma moeda
e exibe a cotação do Real (BRL) em relação a essa moeda. O objetivo é fazer uma
requisição à API de cotações de moedas, tratar a resposta e apresentar o valor do Real
em face da moeda escolhida. Você deve usar essa API: https://api.exchangerate-api.
com/v4/latest/BRL onde BRL é a sigla da moeda alvo (Real).
• Solicite ao usuário que insira a sigla da moeda desejada (por exemplo, “USD” para Dólar
Americano, “EUR” para Euro, “GBP” para Libra Esterlina, etc.).
• Faça uma requisição à API de cotações de moedas para obter a taxa de câmbio do Real
em relação à moeda informada pelo usuário.
• Extraia o valor da cotação do Real em relação à moeda solicitada.
• Exiba uma mensagem clara e informativa, como “O Real vale X [nome da moeda]”, onde
X é o valor da cotação. Ex: O Real vale 5.42 dólares americanos, traduzindo a sigla da
moeda para o nome completo (USD para dólares americanos).'''

import requests

nomes_moedas = {
    "USD": "dólares americanos",
    "EUR": "euros",
    "GBP": "libras esterlinas",
    "JPY": "iene japonês",
    "CAD": "dólares canadenses",
}

def obter_cotacao(moeda):
    url = f"https://api.exchangerate-api.com/v4/latest/BRL"
    try:
        resp = requests.get(url)
        data = resp.json()
        rates = data.get("rates", {})
        return rates.get(moeda.upper())
    except Exception:
        return None

def main():
    sigla = input("Digite a sigla da moeda (ex: USD, EUR, GBP): ")
    cotacao = obter_cotacao(sigla)

    if cotacao is None:
        print("Não foi possível obter a cotação para essa moeda.")
    else:
        nome = nomes_moedas.get(sigla.upper(), sigla)
        print(f"O Real vale {cotacao:.4f} {nome}.")

if __name__ == "__main__":
    main()
