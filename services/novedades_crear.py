from config.db import SessionLocal
from models.novedades import Novedades
from core.timezone import get_argentina_time
from sqlalchemy.exc import SQLAlchemyError


def crear_novedad_service(
    id_usuario_creador: str,
    nombre_usuario_creador: str,
    apellido_usuario_creador: str,
    titulo: str,
    descripcion: str
):
    """
    Crea una nueva novedad en el sistema.
    """
    if not titulo or not titulo.strip():
        raise ValueError("El título de la novedad no puede estar vacío.")

    if not descripcion or not descripcion.strip():
        raise ValueError("La descripción de la novedad no puede estar vacía.")

    db = SessionLocal()
    try:
        nueva_novedad = Novedades(
            id_usuario_creador=id_usuario_creador.strip(),
            nombre_usuario_creador=nombre_usuario_creador.strip(),
            apellido_usuario_creador=apellido_usuario_creador.strip(),
            titulo=titulo.strip(),
            fecha=get_argentina_time(),
            descripcion=descripcion.strip()
        )

        db.add(nueva_novedad)
        db.commit()
        db.refresh(nueva_novedad)

        return {
            "success": True,
            "detail": f"Novedad '{titulo}' creada correctamente."
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
