from sqlalchemy import Column, Integer, String, Text
from config.db import Base


class Aptitudes(Base):
    __tablename__ = "aptitudes"

    id_aptitud = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario_registrado = Column(String(255), nullable=False)
    nombre_usuario_registrado = Column(String(255), nullable=False)
    apellido_usuario_registrado = Column(String(255), nullable=False)
    titulo = Column(String(255), nullable=False)
    descripcion = Column(Text, nullable=False)
