from config.db import SessionLocal
from models.aptitudes import Aptitudes
from sqlalchemy.exc import SQLAlchemyError


def listar_aptitudes_personales_service(id_usuario_registrado: str):
    """
    Obtiene el listado de aptitudes personales del usuario autenticado.
    Filtra por id_usuario_registrado.
    """
    db = SessionLocal()
    try:
        aptitudes = db.query(Aptitudes).filter(
            Aptitudes.id_usuario_registrado == id_usuario_registrado
        ).all()

        if not aptitudes:
            return {
                "success": True,
                "detail": "No hay aptitudes registradas.",
                "data": []
            }

        aptitudes_list = [
            {
                "id_aptitud": aptitud.id_aptitud,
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
