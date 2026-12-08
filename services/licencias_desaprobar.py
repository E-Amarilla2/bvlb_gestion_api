from config.db import SessionLocal
from models.licencias import Licencias
from sqlalchemy.exc import SQLAlchemyError


def desaprobar_licencia_service(
    id_licencia: int,
    id_usuario_aprobante: str,
    nombre_usuario_aprobante: str,
    apellido_usuario_aprobante: str
):
    """
    Desaprueba una solicitud de licencia.
    """
    db = SessionLocal()
    try:
        licencia = db.query(Licencias).filter(
            Licencias.id_licencia == id_licencia
        ).first()

        if not licencia:
            raise ValueError(f"Licencia con ID {id_licencia} no encontrada")

        if licencia.estado != "EN REVISION":
            raise ValueError(f"La licencia ya fue procesada. Estado actual: {licencia.estado}")

        licencia.estado = "RECHAZADA"
        licencia.id_usuario_aprobante = id_usuario_aprobante.strip()
        licencia.nombre_usuario_aprobante = nombre_usuario_aprobante.strip()
        licencia.apellido_usuario_aprobante = apellido_usuario_aprobante.strip()

        db.commit()
        db.refresh(licencia)

        return {
            "success": True,
            "detail": f"Licencia {id_licencia} rechazada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
