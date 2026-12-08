from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime


class CrearFichadaIngresoRequest(BaseModel):
    id_usuario_fichante: str = Field(description="ID del usuario fichante")
    nombre_usuario_fichante: str = Field(description="Nombre del usuario fichante")
    apellido_usuario_fichante: str = Field(description="Apellido del usuario fichante")
    hora_fichada: datetime = Field(description="Hora de la fichada")


class CrearFichadaEgresoRequest(BaseModel):
    id_usuario_fichante: str = Field(description="ID del usuario fichante")
    nombre_usuario_fichante: str = Field(description="Nombre del usuario fichante")
    apellido_usuario_fichante: str = Field(description="Apellido del usuario fichante")
    hora_fichada: datetime = Field(description="Hora de la fichada")


class EliminarFichadaRequest(BaseModel):
    id_fichada: int = Field(description="ID de la fichada a eliminar")


class ListarFichadasPorDiaRequest(BaseModel):
    fecha: str = Field(description="Fecha en formato YYYY-MM-DD")
    id_usuario: Optional[str] = Field(default=None, description="ID del usuario (opcional)")
