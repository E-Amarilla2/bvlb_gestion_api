from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime


class CrearLicenciaRequest(BaseModel):
    motivo: str = Field(description="Motivo de la licencia (máx 50 caracteres)")
    fecha_inicio: datetime = Field(description="Fecha de inicio de la licencia")
    fecha_fin: datetime = Field(description="Fecha de fin de la licencia")


class AprobarLicenciaRequest(BaseModel):
    id_licencia: int = Field(description="ID de la licencia a aprobar")


class DesaprobarLicenciaRequest(BaseModel):
    id_licencia: int = Field(description="ID de la licencia a desaprobar")


class EliminarLicenciaRequest(BaseModel):
    id_licencia: int = Field(description="ID de la licencia a eliminar")


class ListarLicenciasRequest(BaseModel):
    anio: Optional[int] = Field(default=None, description="Año de filtro (opcional)")
    id_usuario_solicitante: Optional[str] = Field(default=None, description="ID del usuario solicitante (opcional)")
    estado: Optional[str] = Field(default=None, description="Estado de filtro (opcional)")


class ListarLicenciasPersonalesRequest(BaseModel):
    pass
