def detectar_atacado(texto: str) -> bool:
    texto = texto.lower()
    palavras = [
        "atacado",
        "revenda",
        "comprar em quantidade",
        "grande quantidade",
        "preço para quantidade",
        "pedido grande",
    ]
    return any(p in texto for p in palavras)


def detectar_humano(texto: str) -> bool:
    texto = texto.lower()
    palavras = [
        "atendente",
        "humano",
        "falar com atendente",
        "falar com alguém",
        "suporte",
    ]
    return any(p in texto for p in palavras)


def detectar_saudacao(texto: str) -> bool:
    saudacoes = ["oi", "olá", "ola", "menu", "bom dia", "boa tarde", "boa noite", "hello", "início", "inicio"]
    texto_lower = texto.lower().strip()
    return any(texto_lower.startswith(s) for s in saudacoes)
