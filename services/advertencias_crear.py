from config.db import SessionLocal
from models.advertencias import Advertencias
from core.timezone import get_argentina_time
from sqlalchemy.exc import SQLAlchemyError


def crear_advertencia_service(
    id_usuario_advertido: str,
    nombre_usuario_advertido: str,
    apellido_usuario_advertido: str,
    motivo: str,
    detalles: str,
    id_usuario_advirtiente: str,
    nombre_usuario_advirtiente: str,
    apellido_usuario_advirtiente: str
):
    """
    Crea una nueva advertencia en el sistema.
    """
    if not motivo or not motivo.strip():
        raise ValueError("El motivo de la advertencia no puede estar vacío.")

    if not detalles or not detalles.strip():
        raise ValueError("Los detalles de la advertencia no pueden estar vacíos.")

    db = SessionLocal()
    try:
        nueva_advertencia = Advertencias(
            id_usuario_advertido=id_usuario_advertido.strip(),
            nombre_usuario_advertido=nombre_usuario_advertido.strip(),
            apellido_usuario_advertido=apellido_usuario_advertido.strip(),
            fecha=get_argentina_time(),
            motivo=motivo.strip(),
            detalles=detalles.strip(),
            id_usuario_advirtiente=id_usuario_advirtiente.strip(),
            nombre_usuario_advirtiente=nombre_usuario_advirtiente.strip(),
            apellido_usuario_advirtiente=apellido_usuario_advirtiente.strip()
        )

        db.add(nueva_advertencia)
        db.commit()
        db.refresh(nueva_advertencia)

        return {
            "success": True,
            "detail": f"Advertencia creada correctamente para {nombre_usuario_advertido} {apellido_usuario_advertido}"
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
