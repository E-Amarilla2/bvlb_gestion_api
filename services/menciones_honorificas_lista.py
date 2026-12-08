from typing import Optional
from config.db import SessionLocal
from models.menciones_honorificas import MencionesHonorificas
from sqlalchemy.exc import SQLAlchemyError


def listar_menciones_honorificas_service(id_usuario_mencionado: Optional[str] = None):
    """
    Obtiene el listado de todas las menciones honoríficas.
    Si se proporciona id_usuario_mencionado, filtra por ese id.
    """
    db = SessionLocal()
    try:
        query = db.query(MencionesHonorificas)
        
        if id_usuario_mencionado:
            query = query.filter(MencionesHonorificas.id_usuario_mencionado == id_usuario_mencionado)
        
        menciones = query.all()

        if not menciones:
            return {
                "success": True,
                "detail": "No hay menciones honoríficas registradas.",
                "data": []
            }

        menciones_list = [
            {
                "id_mencion": mencion.id_mencion,
                "id_usuario_mencionado": mencion.id_usuario_mencionado,
                "nombre_usuario_mencionado": mencion.nombre_usuario_mencionado,
                "apellido_usuario_mencionado": mencion.apellido_usuario_mencionado,
                "titulo": mencion.titulo,
                "descripcion": mencion.descripcion
            }
            for mencion in menciones
        ]

        return {
            "success": True,
            "detail": "Menciones honoríficas obtenidas correctamente.",
            "data": menciones_list
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
