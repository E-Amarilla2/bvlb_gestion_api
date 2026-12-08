from config.db import SessionLocal
from models.novedades import Novedades
from sqlalchemy.exc import SQLAlchemyError


def listar_novedades_service():
    """
    Obtiene el listado de todas las novedades.
    """
    db = SessionLocal()
    try:
        novedades = db.query(Novedades).all()

        if not novedades:
            return {
                "success": True,
                "detail": "No hay novedades registradas.",
                "data": []
            }

        novedades_list = [
            {
                "id_novedad": novedad.id_novedad,
                "id_usuario_creador": novedad.id_usuario_creador,
                "nombre_usuario_creador": novedad.nombre_usuario_creador,
                "apellido_usuario_creador": novedad.apellido_usuario_creador,
                "titulo": novedad.titulo,
                "fecha": novedad.fecha.isoformat(),
                "descripcion": novedad.descripcion
            }
            for novedad in novedades
        ]

        return {
            "success": True,
            "detail": "Novedades obtenidas correctamente.",
            "data": novedades_list
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
