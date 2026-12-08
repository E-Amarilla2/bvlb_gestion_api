from config.db import SessionLocal
from models.advertencias import Advertencias
from sqlalchemy.exc import SQLAlchemyError


def eliminar_advertencia_service(id_advertencia: int):
    """
    Elimina una advertencia de la base de datos.
    """
    db = SessionLocal()
    try:
        advertencia = db.query(Advertencias).filter(
            Advertencias.id_advertencia == id_advertencia
        ).first()

        if not advertencia:
            raise ValueError(f"Advertencia con ID {id_advertencia} no encontrada")

        db.delete(advertencia)
        db.commit()

        return {
            "success": True,
            "detail": f"Advertencia {id_advertencia} eliminada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
