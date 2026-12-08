from pydantic import BaseModel, Field


class CrearNovedadRequest(BaseModel):
    titulo: str = Field(description="Título de la novedad")
    descripcion: str = Field(description="Descripción de la novedad")


class EliminarNovedadRequest(BaseModel):
    id_novedad: int = Field(description="ID de la novedad a eliminar")
