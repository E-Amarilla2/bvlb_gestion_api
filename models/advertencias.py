from sqlalchemy import Column, Integer, String, DateTime, Text
from config.db import Base
from core.timezone import get_argentina_time


class Advertencias(Base):
    __tablename__ = "advertencias"

    id_advertencia = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario_advertido = Column(String(255), nullable=False)
    nombre_usuario_advertido = Column(String(255), nullable=False)
    apellido_usuario_advertido = Column(String(255), nullable=False)
    fecha = Column(DateTime, nullable=False, default=get_argentina_time)
    motivo = Column(String(255), nullable=False)
    detalles = Column(Text, nullable=False)
    id_usuario_advirtiente = Column(String(255), nullable=False)
    nombre_usuario_advirtiente = Column(String(255), nullable=False)
    apellido_usuario_advirtiente = Column(String(255), nullable=False)
