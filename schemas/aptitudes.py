from typing import Optional
from pydantic import BaseModel, Field


class CrearAptitudRequest(BaseModel):
    id_usuario_registrado: str = Field(description="ID del usuario registrado")
    nombre_usuario_registrado: str = Field(description="Nombre del usuario registrado")
    apellido_usuario_registrado: str = Field(description="Apellido del usuario registrado")
    titulo: str = Field(description="Título de la aptitud")
    descripcion: str = Field(description="Descripción de la aptitud")


class EliminarAptitudRequest(BaseModel):
    id_aptitud: int = Field(description="ID de la aptitud a eliminar")


class ListarAptitudesRequest(BaseModel):
    id_usuario_registrado: Optional[str] = Field(default=None, description="ID del usuario registrado (opcional)")


class ListarAptitudesPersonalesRequest(BaseModel):
    pass
