'''8. Faça chamada à API restcountries, que retorna informações sobre países, extraia essas
informações para as manipular conforme orientações abaixo. Por exemplo, ao acessar

https://restcountries.com/v3.1/name/brazil, onde brazil é o país escolhido, é retor-
nado em JSON vários dados sobre o Brasil, em posse disso você deve exibir no programa

que criará:
• Nome do país (Brasil), linguagem(s) (“Portuguese”...), região (“Americas”), subregião
(“South America”) com a capital (“Brasilia”)
• Sigla da moeda (BRL), nome (“Brazilian real”) e símbolo da moeda (“R$”)
• Países que fazem fronteira com o Brasil: “ARG”, “BOL”, “COL”, “GUF”, “GUY” ...
Permita que o usuário insira o nome do país (ex: italy, zambia, japan, canada, germany) e
são retornados esses dados.'''

import requests

def buscar_pais(nome):
    url = f"https://restcountries.com/v3.1/name/{nome}"
    resp = requests.get(url, params={"fields":"name,capital,region,subregion,languages,currencies,borders"})
    if resp.status_code != 200:
        print("País não encontrado ou erro na API.")
        return

    data = resp.json()[0]
    nome_comum = data["name"]["common"]
    capital = data.get("capital", ["N/A"])[0]
    regiao = data.get("region", "N/A")
    sub = data.get("subregion", "N/A")

    idiomas = list(data.get("languages", {}).values())

    moedas = data.get("currencies", {})
    if moedas:
        codigo, info = next(iter(moedas.items()))
        nome_moeda = info.get("name", "")
        simbolo = info.get("symbol", "")
    else:
        codigo, nome_moeda, simbolo = "N/A", "N/A", ""

    fronteiras = data.get("borders", [])

    print(f"País: {nome_comum}")
    print(f"Capital: {capital} — Região: {regiao}, Sub-região: {sub}")
    print(f"Idiomas: {', '.join(idiomas)}")
    print(f"Moeda: {codigo} — {nome_moeda} ({simbolo})")
    print(f"Fronteira com: {', '.join(fronteiras) if fronteiras else 'Nenhuma'}")

if __name__ == "__main__":
    nome = input("Digite o nome do país: ")
    buscar_pais(nome)
