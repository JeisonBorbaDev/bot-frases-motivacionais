"""Bot de frases motivacionais."""
import json
from urllib.error import URLError
from urllib.request import urlopen

API = "https://api.quotable.io/random"


def buscar():
    with urlopen(API, timeout=5) as resposta:
        dados = json.load(resposta)
    return f'{dados["content"]} -- {dados["author"]}'


if __name__ == "__main__":
    try:
        print(buscar())
    except (URLError, TimeoutError, json.JSONDecodeError, KeyError) as erro:
        print("Erro:", erro)
