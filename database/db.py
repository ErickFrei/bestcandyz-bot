import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bot.db"


def conectar():
    return sqlite3.connect(DB_PATH)


def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversas (
            telefone TEXT PRIMARY KEY,
            estado TEXT NOT NULL,
            humano INTEGER NOT NULL DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


def buscar_conversa(telefone: str):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT telefone, estado, humano FROM conversas WHERE telefone = ?",
        (telefone,)
    )

    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "telefone": row[0],
        "estado": row[1],
        "humano": bool(row[2]),
    }


def criar_conversa(telefone: str, estado: str, humano: bool = False):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT OR REPLACE INTO conversas (telefone, estado, humano)
        VALUES (?, ?, ?)
        """,
        (telefone, estado, int(humano))
    )

    conn.commit()
    conn.close()


def atualizar_conversa(telefone: str, estado: str = None, humano: bool = None):
    conversa = buscar_conversa(telefone)

    if not conversa:
        return

    novo_estado = estado if estado is not None else conversa["estado"]
    novo_humano = humano if humano is not None else conversa["humano"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE conversas
        SET estado = ?, humano = ?
        WHERE telefone = ?
        """,
        (novo_estado, int(novo_humano), telefone)
    )

    conn.commit()
    conn.close()