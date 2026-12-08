from config.db import SessionLocal
from models.fichadas import Fichadas
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime


def crear_ingreso_fichada_service(
    id_usuario_registrante: str,
    nombre_usuario_registrante: str,
    apellido_usuario_registrante: str,
    id_usuario_fichante: str,
    nombre_usuario_fichante: str,
    apellido_usuario_fichante: str,
    hora_fichada: datetime
):
    """
    Registra un ingreso de un usuario en el sistema.
    """
    db = SessionLocal()
    try:
        nueva_fichada = Fichadas(
            id_usuario_registrante=id_usuario_registrante.strip(),
            nombre_usuario_registrante=nombre_usuario_registrante.strip(),
            apellido_usuario_registrante=apellido_usuario_registrante.strip(),
            hora_fichada=hora_fichada,
            tipo_fichada="INGRESO",
            id_usuario_fichante=id_usuario_fichante.strip(),
            nombre_usuario_fichante=nombre_usuario_fichante.strip(),
            apellido_usuario_fichante=apellido_usuario_fichante.strip()
        )

        db.add(nueva_fichada)
        db.commit()
        db.refresh(nueva_fichada)

        return {
            "success": True,
            "detail": f"Ingreso registrado correctamente para {nombre_usuario_fichante} {apellido_usuario_fichante}"
        }
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
