from config.db import SessionLocal
from models.fichadas import Fichadas
from sqlalchemy.exc import SQLAlchemyError


def eliminar_fichada_service(id_fichada: int):
    """
    Elimina una fichada de la base de datos.
    """
    db = SessionLocal()
    try:
        fichada = db.query(Fichadas).filter(
            Fichadas.id_fichada == id_fichada
        ).first()

        if not fichada:
            raise ValueError(f"Fichada con ID {id_fichada} no encontrada")

        db.delete(fichada)
        db.commit()

        return {
            "success": True,
            "detail": f"Fichada {id_fichada} eliminada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
