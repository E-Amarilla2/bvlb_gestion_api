from config.db import SessionLocal
from models.menciones_honorificas import MencionesHonorificas
from sqlalchemy.exc import SQLAlchemyError


def eliminar_mencion_honorifica_service(id_mencion: int):
    """
    Elimina una mención honorífica de la base de datos.
    """
    db = SessionLocal()
    try:
        mencion = db.query(MencionesHonorificas).filter(
            MencionesHonorificas.id_mencion == id_mencion
        ).first()

        if not mencion:
            raise ValueError(f"Mención con ID {id_mencion} no encontrada")

        db.delete(mencion)
        db.commit()

        return {
            "success": True,
            "detail": f"Mención {id_mencion} eliminada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
