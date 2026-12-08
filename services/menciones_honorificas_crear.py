from config.db import SessionLocal
from models.menciones_honorificas import MencionesHonorificas
from sqlalchemy.exc import SQLAlchemyError


def crear_mencion_honorifica_service(
    id_usuario_mencionado: str,
    nombre_usuario_mencionado: str,
    apellido_usuario_mencionado: str,
    titulo: str,
    descripcion: str
):
    """
    Crea una nueva mención honorífica en el sistema.
    """
    if not titulo or not titulo.strip():
        raise ValueError("El título de la mención no puede estar vacío.")

    if not descripcion or not descripcion.strip():
        raise ValueError("La descripción de la mención no puede estar vacía.")

    db = SessionLocal()
    try:
        nueva_mencion = MencionesHonorificas(
            id_usuario_mencionado=id_usuario_mencionado.strip(),
            nombre_usuario_mencionado=nombre_usuario_mencionado.strip(),
            apellido_usuario_mencionado=apellido_usuario_mencionado.strip(),
            titulo=titulo.strip(),
            descripcion=descripcion.strip()
        )

        db.add(nueva_mencion)
        db.commit()
        db.refresh(nueva_mencion)

        return {
            "success": True,
            "detail": f"Mención honorífica '{titulo}' creada correctamente para {nombre_usuario_mencionado} {apellido_usuario_mencionado}"
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
