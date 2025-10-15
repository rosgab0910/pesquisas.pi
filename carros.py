import requests

response = requests.get("https://carapi.app/api/makes")
data = response.json()

print("data:", data)

# Tentar diferentes chaves possíveis
if isinstance(data, dict):
    # se tiver “data”
    if "data" in data and isinstance(data["data"], list):
        makes_list = data["data"]
    elif "makes" in data and isinstance(data["makes"], list):
        makes_list = data["makes"]
    else:
        # se `data` for só uma lista
        if isinstance(data, list):
            makes_list = data
        else:
            raise ValueError("Formato de resposta inesperado: " + str(data))
else:
    raise ValueError("Resposta JSON não é um objeto dict: " + str(data))

# Agora iterar
for make in makes_list:
    if isinstance(make, dict):
        # pegar a chave que parece nome da marca
        # tentar keys comuns
        for key in ("make", "name", "marca"):
            if key in make:
                print(make[key])
                break
        else:
            print("Dicionário sem campo esperado:", make)
    else:
        # make é string (ex: "Toyota")
        print(make)
