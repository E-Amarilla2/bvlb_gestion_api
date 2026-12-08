from sqlalchemy import Column, Integer, String, DateTime
from config.db import Base
from core.timezone import get_argentina_time


class Licencias(Base):
    __tablename__ = "licencias"

    id_licencia = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_usuario_solicitante = Column(String(255), nullable=False)
    nombre_usuario_solicitante = Column(String(255), nullable=False)
    apellido_usuario_solicitante = Column(String(255), nullable=False)
    estado = Column(String(50), nullable=False)  # EN REVISION, APROBADA, RECHAZADA
    motivo = Column(String(50), nullable=False)
    fecha_inicio = Column(DateTime, nullable=False)
    fecha_fin = Column(DateTime, nullable=False)
    fecha_solicitud = Column(DateTime, nullable=False, default=get_argentina_time)
    id_usuario_aprobante = Column(String(255), nullable=True)
    nombre_usuario_aprobante = Column(String(255), nullable=True)
    apellido_usuario_aprobante = Column(String(255), nullable=True)
