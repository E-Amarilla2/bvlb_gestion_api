from config.db import SessionLocal
from models.novedades import Novedades
from sqlalchemy.exc import SQLAlchemyError


def eliminar_novedad_service(id_novedad: int):
    """
    Elimina una novedad de la base de datos.
    """
    db = SessionLocal()
    try:
        novedad = db.query(Novedades).filter(
            Novedades.id_novedad == id_novedad
        ).first()

        if not novedad:
            raise ValueError(f"Novedad con ID {id_novedad} no encontrada")

        db.delete(novedad)
        db.commit()

        return {
            "success": True,
            "detail": f"Novedad {id_novedad} eliminada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
