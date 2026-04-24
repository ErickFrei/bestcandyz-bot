from app.intents import detectar_atacado, detectar_humano, detectar_saudacao
from app.responses import (
    menu,
    menu_produtos,
    resposta_pedido,
    resposta_falar_humano,
    resposta_parcerias,
    resposta_promocoes,
    resposta_estoque,
    resposta_lojas,
    resposta_produtos_pedido,
    resposta_produtos_duvida,
    resposta_produtos_disponibilidade,
    resposta_atacado,
    resposta_link_loja,
    fallback,
)
from app.states import (
    MENU,
    PEDIDO,
    PRODUTOS_MENU,
    PRODUTOS_PEDIDO,
    PRODUTOS_DUVIDA,
    PRODUTOS_DISPONIBILIDADE,
    ATACADO,
    HUMANO,
    PARCERIAS,
    PROMOCOES,
    ESTOQUE,
    LOJAS,
)

from database.db import buscar_conversa, criar_conversa, atualizar_conversa


def process_message(telefone: str, mensagem: str) -> str:
    mensagem = mensagem.strip()

    conversa = buscar_conversa(telefone)

    if not conversa:
        criar_conversa(telefone, MENU, False)
        return menu()

    estado = conversa["estado"]
    humano = conversa["humano"]

    # comando para voltar ao bot
    if mensagem.lower() == "#bot":
        atualizar_conversa(telefone, MENU, False)
        return "Automação reativada 💜\n\n" + menu()

    # se atendimento humano estiver ativo, bot fica quieto
    if humano:
        return None

    # Regras prioritárias
    if estado != HUMANO:
        if detectar_atacado(mensagem):
            atualizar_conversa(telefone, ATACADO)
            return resposta_atacado()

        if detectar_humano(mensagem):
            atualizar_conversa(telefone, HUMANO, True)
            return resposta_falar_humano()

        if detectar_saudacao(mensagem):
            atualizar_conversa(telefone, MENU)
            return menu()

    # Menu principal
    if estado == MENU:
        if mensagem == "1":
            atualizar_conversa(telefone, PEDIDO)
            return resposta_pedido()

        elif mensagem == "2":
            atualizar_conversa(telefone, PRODUTOS_MENU)
            return menu_produtos()

        elif mensagem == "3":
            atualizar_conversa(telefone, HUMANO, True)
            return resposta_falar_humano()

        elif mensagem == "4":
            atualizar_conversa(telefone, PARCERIAS)
            return resposta_parcerias()

        elif mensagem == "5":
            atualizar_conversa(telefone, PROMOCOES)
            return resposta_promocoes()

        elif mensagem == "6":
            atualizar_conversa(telefone, ESTOQUE)
            return resposta_estoque()

        elif mensagem == "7":
            atualizar_conversa(telefone, LOJAS)
            return resposta_lojas()

        return fallback()

    # Pedido
    elif estado == PEDIDO:
        atualizar_conversa(telefone, HUMANO, True)
        return """Recebi seus dados 💜

Vou verificar seu pedido com o atendimento e já seguimos por aqui 😊
"""

    # Produtos menu
    elif estado == PRODUTOS_MENU:
        if mensagem == "1":
            atualizar_conversa(telefone, PRODUTOS_PEDIDO)
            return resposta_produtos_pedido()

        elif mensagem == "2":
            atualizar_conversa(telefone, PRODUTOS_DUVIDA)
            return resposta_produtos_duvida()

        elif mensagem == "3":
            atualizar_conversa(telefone, PRODUTOS_DISPONIBILIDADE)
            return resposta_produtos_disponibilidade()

        elif mensagem == "4":
            atualizar_conversa(telefone, ATACADO)
            return resposta_atacado()

        return menu_produtos()

    elif estado == PRODUTOS_PEDIDO:
        atualizar_conversa(telefone, HUMANO, True)
        return """Perfeito 💜

Já vou deixar seu atendimento mais adiantado por aqui. Um atendente vai seguir com você 😊
"""

    elif estado == PRODUTOS_DUVIDA:
        atualizar_conversa(telefone, HUMANO, True)
        return """Perfeito 💜

Já deixei sua dúvida encaminhada para o atendimento 😊
"""

    elif estado == PRODUTOS_DISPONIBILIDADE:
        atualizar_conversa(telefone, HUMANO, True)
        return """Perfeito 💜

Vou deixar a consulta de disponibilidade encaminhada para o atendimento 😊
"""

    elif estado == HUMANO:
        return None

    elif estado == PARCERIAS:
        atualizar_conversa(telefone, MENU)
        return resposta_parcerias()

    elif estado == PROMOCOES:
        if mensagem == "1":
            atualizar_conversa(telefone, MENU)
            return resposta_link_loja()

        elif mensagem == "2":
            atualizar_conversa(telefone, HUMANO, True)
            return """Perfeito 💜

Vou te encaminhar para um atendimento humano para te mostrar algumas sugestões ✨
"""
        return resposta_promocoes()

    elif estado == ESTOQUE:
        atualizar_conversa(telefone, HUMANO, True)
        return """Perfeito 💜

Vou encaminhar para o atendimento confirmar a disponibilidade. Um atendente vai seguir com você 😊
"""

    elif estado == LOJAS:
        atualizar_conversa(telefone, MENU)
        return resposta_lojas()

    elif estado == ATACADO:
        if mensagem == "1":
            atualizar_conversa(telefone, MENU)
            return resposta_link_loja()

        elif mensagem == "2":
            atualizar_conversa(telefone, HUMANO, True)
            return resposta_falar_humano()

        return resposta_atacado()

    atualizar_conversa(telefone, MENU)
    return menu()