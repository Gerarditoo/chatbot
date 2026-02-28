from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import get_db
from chatbot_service import obtener_respuesta_chatbot

app = FastAPI()


class MensajeSchema(BaseModel):
    mensaje: str


@app.get("/")
def root():
    return {"mensaje": "API funcionando correctamente"}


@app.post("/chatbot")
def chatbot(data: MensajeSchema, db: Session = Depends(get_db)):
    return obtener_respuesta_chatbot(data.mensaje, db)