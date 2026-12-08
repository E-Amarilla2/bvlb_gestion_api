from config.db import SessionLocal
from models.licencias import Licencias
from core.timezone import get_argentina_time
from sqlalchemy.exc import SQLAlchemyError


def crear_licencia_service(
    id_usuario_solicitante: str,
    nombre_usuario_solicitante: str,
    apellido_usuario_solicitante: str,
    motivo: str,
    fecha_inicio,
    fecha_fin
):
    """
    Crea una nueva solicitud de licencia.
    """
    if not motivo or not motivo.strip():
        raise ValueError("El motivo de la licencia no puede estar vacío.")

    if len(motivo.strip()) > 50:
        raise ValueError("El motivo no puede exceder 50 caracteres.")

    if fecha_inicio > fecha_fin:
        raise ValueError("La fecha de inicio debe ser anterior a la fecha de fin.")

    db = SessionLocal()
    try:
        nueva_licencia = Licencias(
            id_usuario_solicitante=id_usuario_solicitante.strip(),
            nombre_usuario_solicitante=nombre_usuario_solicitante.strip(),
            apellido_usuario_solicitante=apellido_usuario_solicitante.strip(),
            estado="EN REVISION",
            motivo=motivo.strip(),
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            fecha_solicitud=get_argentina_time()
        )

        db.add(nueva_licencia)
        db.commit()
        db.refresh(nueva_licencia)

        return {
            "success": True,
            "detail": f"Solicitud de licencia creada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
