from typing import Optional
from pydantic import BaseModel, Field


class CrearAdvertenciaRequest(BaseModel):
    id_usuario_advertido: str = Field(description="ID del usuario advertido")
    nombre_usuario_advertido: str = Field(description="Nombre del usuario advertido")
    apellido_usuario_advertido: str = Field(description="Apellido del usuario advertido")
    motivo: str = Field(description="Motivo de la advertencia")
    detalles: str = Field(description="Detalles de la advertencia")


class EditarAdvertenciaRequest(BaseModel):
    id_advertencia: int = Field(description="ID de la advertencia a editar")
    motivo: Optional[str] = Field(default=None, description="Nuevo motivo")
    detalles: Optional[str] = Field(default=None, description="Nuevos detalles")


class ListarAdvertenciasRequest(BaseModel):
    id_usuario_advertido: Optional[str] = Field(default=None, description="ID de la persona para filtrar (opcional)")
    anio: Optional[int] = Field(default=None, description="Año de filtro (opcional)")


class ListarAdvertenciasPersonalesRequest(BaseModel):
    pass


class EliminarAdvertenciaRequest(BaseModel):
    id_advertencia: int = Field(description="ID de la advertencia a eliminar")
