from config.db import SessionLocal
from models.aptitudes import Aptitudes
from sqlalchemy.exc import SQLAlchemyError


def crear_aptitud_service(
    id_usuario_registrado: str,
    nombre_usuario_registrado: str,
    apellido_usuario_registrado: str,
    titulo: str,
    descripcion: str
):
    """
    Crea una nueva aptitud en el sistema.
    """
    if not titulo or not titulo.strip():
        raise ValueError("El título de la aptitud no puede estar vacío.")

    if not descripcion or not descripcion.strip():
        raise ValueError("La descripción de la aptitud no puede estar vacía.")

    db = SessionLocal()
    try:
        nueva_aptitud = Aptitudes(
            id_usuario_registrado=id_usuario_registrado.strip(),
            nombre_usuario_registrado=nombre_usuario_registrado.strip(),
            apellido_usuario_registrado=apellido_usuario_registrado.strip(),
            titulo=titulo.strip(),
            descripcion=descripcion.strip()
        )

        db.add(nueva_aptitud)
        db.commit()
        db.refresh(nueva_aptitud)

        return {
            "success": True,
            "detail": f"Aptitud '{titulo}' creada correctamente para {nombre_usuario_registrado} {apellido_usuario_registrado}"
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
