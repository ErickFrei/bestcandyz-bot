from fastapi import FastAPI, Request, Query
from pathlib import Path
import os
from database.db import criar_tabelas

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_PATH, override=True)

from pydantic import BaseModel

from app.router import process_message
from app.services.whatsapp import enviar_mensagem

app = FastAPI()
criar_tabelas()


class Message(BaseModel):
    telefone: str
    mensagem: str


@app.post("/webhook-test")
async def webhook_test(msg: Message):
    resposta = process_message(msg.telefone, msg.mensagem)
    return {"resposta": resposta}


@app.get("/webhook")
def verify_webhook(
    hub_mode: str | None = Query(default=None, alias="hub.mode"),
    hub_verify_token: str | None = Query(default=None, alias="hub.verify_token"),
    hub_challenge: str | None = Query(default=None, alias="hub.challenge"),
):
    verify_token = os.getenv("VERIFY_TOKEN")

    if hub_mode == "subscribe" and hub_verify_token == verify_token:
        return int(hub_challenge)

    return {"error": "verification failed"}


@app.post("/webhook")
async def receive_message(request: Request):
    try:
        body = await request.json()

        print("=== WEBHOOK RECEBIDO ===")
        print("Mensagem recebida")

        entry = body.get("entry", [])
        if not entry:
            print("Sem entry")
            return {"status": "ok"}

        changes = entry[0].get("changes", [])
        if not changes:
            print("Sem changes")
            return {"status": "ok"}

        value = changes[0].get("value", {})
        messages = value.get("messages", [])

        if not messages:
            print("Sem messages")
            return {"status": "ok"}

        msg = messages[0]
        telefone = msg.get("from")
        msg_type = msg.get("type")

        print("Telefone:", telefone)
        print("Tipo:", msg_type)

        if msg_type == "text":
            texto = msg["text"]["body"]
            print("Texto recebido:", texto)

            resposta = process_message(telefone, texto)
            print("Resposta do bot:", resposta)

            envio = enviar_mensagem(telefone, resposta)
            print("Resposta da Meta ao enviar:", envio)

    except Exception as e:
        print("Erro no webhook:", e)

    return {"status": "ok"}
