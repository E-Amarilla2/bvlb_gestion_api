from typing import Optional
from config.db import SessionLocal
from models.aptitudes import Aptitudes
from sqlalchemy.exc import SQLAlchemyError


def listar_aptitudes_service(id_usuario_registrado: Optional[str] = None):
    """
    Obtiene el listado de todas las aptitudes.
    Si se proporciona id_usuario_registrado, filtra por ese id.
    """
    db = SessionLocal()
    try:
        query = db.query(Aptitudes)
        
        if id_usuario_registrado:
            query = query.filter(Aptitudes.id_usuario_registrado == id_usuario_registrado)
        
        aptitudes = query.all()

        if not aptitudes:
            return {
                "success": True,
                "detail": "No hay aptitudes registradas.",
                "data": []
            }

        aptitudes_list = [
            {
                "id_aptitud": aptitud.id_aptitud,
                "id_usuario_registrado": aptitud.id_usuario_registrado,
                "nombre_usuario_registrado": aptitud.nombre_usuario_registrado,
                "apellido_usuario_registrado": aptitud.apellido_usuario_registrado,
                "titulo": aptitud.titulo,
                "descripcion": aptitud.descripcion
            }
            for aptitud in aptitudes
        ]

        return {
            "success": True,
            "detail": "Aptitudes obtenidas correctamente.",
            "data": aptitudes_list
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
