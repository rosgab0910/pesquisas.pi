import requests

def buscar_modelos(marca_id):
    url = f"https://carapi.app/api/models?make_id={marca_id}"
    resposta = requests.get(url)
    modelos = resposta.json().get("data", [])
    for modelo in modelos:
        print(f"- {modelo.get('name')}")

def main():
    resposta = requests.get("https://carapi.app/api/makes")
    marcas = resposta.json().get("data", [])

    print("Escolha uma marca:\n")
    for i, marca in enumerate(marcas[:20], start=1):  # limitando a 20 marcas
        print(f"{i}. {marca['name']}")

    escolha = int(input("\nDigite o número da marca: ")) - 1
    marca_escolhida = marcas[escolha]
    print(f"\nModelos da marca {marca_escolhida['name']}:\n")
    buscar_modelos(marca_escolhida['id'])

main()
