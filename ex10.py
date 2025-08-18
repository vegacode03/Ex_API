'''10. Faça um programa para motoristas do Uber que, ao inserir o CEP do endereço do
destino do passageiro ele retorne qual região de São Paulo aquele CEP é. Utilize a
documentação: https://viacep.com.br/
Exemplo: ao inserir o CEP 02122-050 o resultado deve ser a mensagem: Bairro: Vila Maria
Alta, Zona Norte de São Paulo.
As zonas de São Paulo são: Norte, Sul, Leste, Oeste e Centro (indique também quando o
destino da corrida é pra fora da grande são paulo, em cidades vizinhas). 
Esse programa será muito útil em relação à segurança dos motoristas, e com ele eles irão 
poder escolher pra qual destino querem ou não aceitar corridas.'''

import requests

def obter_dados_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resp = requests.get(url)
    if resp.status_code != 200 or resp.json().get("erro"):
        return None
    return resp.json()

def determinar_zona_sp(cep):
    cep_num = ''.join(filter(str.isdigit, cep))
    if len(cep_num) < 2:
        return None
    inicio = cep_num[:3]
    n = int(inicio)

    if 1 <= n <= 15:
        return "Centro"
    if 20 <= n < 30:
        return "Zona Norte"
    if 30 <= n < 40:
        return "Zona Leste"
    if 40 <= n < 50:
        return "Zona Sul"
    if 50 <= n < 60:
        return "Zona Oeste"
    if 60 <= n < 80 or 80 <= n < 100:
        return "Grande São Paulo (fora da capital)"
    return None

def main():
    cep = input("Digite o CEP (somente números ou com hífen): ")
    dados = obter_dados_cep(cep)
    if not dados:
        print("CEP inválido ou não encontrado.")
        return

    bairro = dados.get("bairro", "N/A")
    localidade = dados.get("localidade", "")
    uf = dados.get("uf", "")
    zona = determinar_zona_sp(cep)

    if localidade != "São Paulo" or uf != "SP" or not zona:
        print(f"Bairro: {bairro}, cidade: {localidade}. Local fora da capital de São Paulo.")
    else:
        print(f"Bairro: {bairro}, {zona} de São Paulo.")

if __name__ == "__main__":
    main()
