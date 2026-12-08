from config.db import SessionLocal
from models.licencias import Licencias
from sqlalchemy.exc import SQLAlchemyError


def eliminar_licencia_service(id_licencia: int):
    """
    Elimina una solicitud de licencia de la base de datos.
    """
    db = SessionLocal()
    try:
        licencia = db.query(Licencias).filter(
            Licencias.id_licencia == id_licencia
        ).first()

        if not licencia:
            raise ValueError(f"Licencia con ID {id_licencia} no encontrada")

        db.delete(licencia)
        db.commit()

        return {
            "success": True,
            "detail": f"Licencia {id_licencia} eliminada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
