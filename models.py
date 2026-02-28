from sqlalchemy import Column, Integer, String, Text
from database import Base

class ChatbotIntencion(Base):
    __tablename__ = "chatbot_intencion"

    id_intencion = Column(Integer, primary_key=True, index=True)
    nombre_intencion = Column(String(100))
    palabras_clave = Column(Text)
    respuesta = Column(Text)
    estado = Column(String(20))