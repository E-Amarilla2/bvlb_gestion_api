from config.db import SessionLocal
from models.licencias import Licencias
from sqlalchemy.exc import SQLAlchemyError


def listar_licencias_personales_service(id_usuario_solicitante: str):
    """
    Obtiene el listado de licencias personales.
    Retorna solo: estado, fecha_inicio, fecha_fin, motivo
    """
    db = SessionLocal()
    try:
        licencias = db.query(Licencias).filter(
            Licencias.id_usuario_solicitante == id_usuario_solicitante.strip()
        ).all()

        if not licencias:
            return {
                "success": True,
                "detail": "No hay licencias registradas para este usuario.",
                "data": []
            }

        licencias_list = [
            {
                "estado": licencia.estado,
                "fecha_inicio": licencia.fecha_inicio.isoformat(),
                "fecha_fin": licencia.fecha_fin.isoformat(),
                "motivo": licencia.motivo
            }
            for licencia in licencias
        ]

        return {
            "success": True,
            "detail": "Licencias personales obtenidas correctamente.",
            "data": licencias_list
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
