import re
from app.services.catalog import CATALOGO


def extrair_preco_maximo(texto: str):
    texto = texto.lower().replace(",", ".")

    numeros = re.findall(r"\d+(?:\.\d+)?", texto)
    if not numeros:
        return None

    try:
        return float(numeros[0])
    except ValueError:
        return None


def recomendar_presente(texto: str):
    preco_maximo = extrair_preco_maximo(texto)

    produtos_presente = [p for p in CATALOGO if p["tipo"] == "presente"]

    if preco_maximo is not None:
        candidatos = [p for p in produtos_presente if p["preco"] <= preco_maximo]

        if candidatos:
            # escolhe o produto mais caro dentro do orçamento
            melhor = max(candidatos, key=lambda p: p["preco"])
            return melhor, preco_maximo

    # fallback: se não encontrou dentro do preço, manda a opção mais barata
    mais_barato = min(produtos_presente, key=lambda p: p["preco"])
    return mais_barato, preco_maximo