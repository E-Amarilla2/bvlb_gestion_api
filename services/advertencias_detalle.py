from config.db import SessionLocal
from models.advertencias import Advertencias
from sqlalchemy.exc import SQLAlchemyError


def detalle_advertencia_service(id_advertencia: int):
    """
    Obtiene todos los detalles de una advertencia específica.
    """
    db = SessionLocal()
    try:
        advertencia = db.query(Advertencias).filter(
            Advertencias.id_advertencia == id_advertencia
        ).first()

        if not advertencia:
            raise ValueError(f"Advertencia con ID {id_advertencia} no encontrada")

        advertencia_detail = {
            "id_advertencia": advertencia.id_advertencia,
            "id_usuario_advertido": advertencia.id_usuario_advertido,
            "nombre_usuario_advertido": advertencia.nombre_usuario_advertido,
            "apellido_usuario_advertido": advertencia.apellido_usuario_advertido,
            "fecha": advertencia.fecha.isoformat(),
            "motivo": advertencia.motivo,
            "detalles": advertencia.detalles,
            "id_usuario_advirtiente": advertencia.id_usuario_advirtiente,
            "nombre_usuario_advirtiente": advertencia.nombre_usuario_advirtiente,
            "apellido_usuario_advirtiente": advertencia.apellido_usuario_advirtiente
        }

        return {
            "success": True,
            "detail": "Detalles de la advertencia obtenidos correctamente.",
            "data": advertencia_detail
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
