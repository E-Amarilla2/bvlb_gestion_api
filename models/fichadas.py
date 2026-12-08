from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from config.db import Base
from core.timezone import get_argentina_time


class Fichadas(Base):
    __tablename__ = "fichadas"

    id_fichada = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario_registrante = Column(String(255), nullable=False)
    nombre_usuario_registrante = Column(String(255), nullable=False)
    apellido_usuario_registrante = Column(String(255), nullable=False)
    hora_fichada = Column(DateTime, nullable=False, default=get_argentina_time)
    tipo_fichada = Column(String(50), nullable=False)  # INGRESO o EGRESO
    id_usuario_fichante = Column(String(255), nullable=False)
    nombre_usuario_fichante = Column(String(255), nullable=False)
    apellido_usuario_fichante = Column(String(255), nullable=False)
