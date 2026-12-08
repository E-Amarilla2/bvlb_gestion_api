from sqlalchemy import Column, Integer, String, Text
from config.db import Base


class MencionesHonorificas(Base):
    __tablename__ = "menciones_honorificas"

    id_mencion = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario_mencionado = Column(String(255), nullable=False)
    nombre_usuario_mencionado = Column(String(255), nullable=False)
    apellido_usuario_mencionado = Column(String(255), nullable=False)
    titulo = Column(String(255), nullable=False)
    descripcion = Column(Text, nullable=False)
