from config.db import SessionLocal
from models.aptitudes import Aptitudes
from sqlalchemy.exc import SQLAlchemyError


def eliminar_aptitud_service(id_aptitud: int):
    """
    Elimina una aptitud de la base de datos.
    """
    db = SessionLocal()
    try:
        aptitud = db.query(Aptitudes).filter(
            Aptitudes.id_aptitud == id_aptitud
        ).first()

        if not aptitud:
            raise ValueError(f"Aptitud con ID {id_aptitud} no encontrada")

        db.delete(aptitud)
        db.commit()

        return {
            "success": True,
            "detail": f"Aptitud {id_aptitud} eliminada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
