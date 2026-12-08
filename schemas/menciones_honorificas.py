from typing import Optional
from pydantic import BaseModel, Field


class CrearMencionRequest(BaseModel):
    id_usuario_mencionado: str = Field(description="ID del usuario mencionado")
    nombre_usuario_mencionado: str = Field(description="Nombre del usuario mencionado")
    apellido_usuario_mencionado: str = Field(description="Apellido del usuario mencionado")
    titulo: str = Field(description="Título de la mención")
    descripcion: str = Field(description="Descripción de la mención")


class EliminarMencionRequest(BaseModel):
    id_mencion: int = Field(description="ID de la mención a eliminar")


class ListarMencionesRequest(BaseModel):
    id_usuario_mencionado: Optional[str] = Field(default=None, description="ID del usuario mencionado (opcional)")


class ListarMencionesPersonalesRequest(BaseModel):
    pass
