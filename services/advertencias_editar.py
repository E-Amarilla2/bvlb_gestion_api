from config.db import SessionLocal
from models.advertencias import Advertencias
from sqlalchemy.exc import SQLAlchemyError
from typing import Optional


def editar_advertencia_service(
    id_advertencia: int,
    motivo: Optional[str] = None,
    detalles: Optional[str] = None
):
    """
    Edita una advertencia.
    No permite editar: id_usuario_advertido, nombre_usuario_advertido, apellido_usuario_advertido
    """
    db = SessionLocal()
    try:
        advertencia = db.query(Advertencias).filter(
            Advertencias.id_advertencia == id_advertencia
        ).first()

        if not advertencia:
            raise ValueError(f"Advertencia con ID {id_advertencia} no encontrada")

        if motivo is not None:
            advertencia.motivo = motivo.strip()

        if detalles is not None:
            advertencia.detalles = detalles.strip()

        db.commit()
        db.refresh(advertencia)

        return {
            "success": True,
            "detail": f"Advertencia {id_advertencia} editada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
