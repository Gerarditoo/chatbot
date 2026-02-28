from sqlalchemy.orm import Session
from models import ChatbotIntencion


def obtener_respuesta_chatbot(mensaje: str, db: Session):

    mensaje = mensaje.lower()

    intenciones = db.query(ChatbotIntencion).filter(
        ChatbotIntencion.estado == "activo"
    ).all()

    for intencion in intenciones:
        palabras = intencion.palabras_clave.split(",")

        for palabra in palabras:
            if palabra.strip().lower() in mensaje:
                return {
                    "respuesta": intencion.respuesta
                }

    return {
        "respuesta": "Lo siento, no entendí tu mensaje."
    }