from sqlalchemy import Column, Integer, String, DateTime, Text
from config.db import Base
from core.timezone import get_argentina_time


class Novedades(Base):
    __tablename__ = "novedades"

    id_novedad = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario_creador = Column(String(255), nullable=False)
    nombre_usuario_creador = Column(String(255), nullable=False)
    apellido_usuario_creador = Column(String(255), nullable=False)
    titulo = Column(String(255), nullable=False)
    fecha = Column(DateTime, nullable=False, default=get_argentina_time)
    descripcion = Column(Text, nullable=False)
