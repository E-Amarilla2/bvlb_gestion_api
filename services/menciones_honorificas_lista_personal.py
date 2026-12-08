from config.db import SessionLocal
from models.menciones_honorificas import MencionesHonorificas
from sqlalchemy.exc import SQLAlchemyError


def listar_menciones_honorificas_personales_service(id_usuario_mencionado: str):
    """
    Obtiene el listado de menciones honoríficas personales del usuario autenticado.
    Filtra por id_usuario_mencionado.
    """
    db = SessionLocal()
    try:
        menciones = db.query(MencionesHonorificas).filter(
            MencionesHonorificas.id_usuario_mencionado == id_usuario_mencionado
        ).all()

        if not menciones:
            return {
                "success": True,
                "detail": "No hay menciones honoríficas registradas.",
                "data": []
            }

        menciones_list = [
            {
                "id_mencion": mencion.id_mencion,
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
