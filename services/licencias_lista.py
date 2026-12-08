from config.db import SessionLocal
from models.licencias import Licencias
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import func
from typing import Optional


def listar_licencias_service(
    anio: Optional[int] = None,
    id_usuario_solicitante: Optional[str] = None,
    estado: Optional[str] = None
):
    """
    Obtiene el listado de solicitudes de licencias.
    Puede filtrarse por año, personal (id_usuario_solicitante) o estado.
    Si los filtros son None o 0, retorna todas las licencias.
    """
    db = SessionLocal()
    try:
        query = db.query(Licencias)

        # Filtrar por año si se proporciona
        if anio and anio != 0:
            query = query.filter(
                func.year(Licencias.fecha_solicitud) == anio
            )

        # Filtrar por id_usuario_solicitante si se proporciona
        if id_usuario_solicitante and id_usuario_solicitante != "0":
            query = query.filter(
                Licencias.id_usuario_solicitante == id_usuario_solicitante.strip()
            )

        # Filtrar por estado si se proporciona
        if estado and estado != "0":
            query = query.filter(
                Licencias.estado == estado.strip()
            )

        licencias = query.all()

        if not licencias:
            return {
                "success": True,
                "detail": "No hay licencias registradas con los filtros especificados.",
                "data": []
            }

        licencias_list = [
            {
                "id_licencia": licencia.id_licencia,
                "id_usuario_solicitante": licencia.id_usuario_solicitante,
                "nombre_usuario_solicitante": licencia.nombre_usuario_solicitante,
                "apellido_usuario_solicitante": licencia.apellido_usuario_solicitante,
                "estado": licencia.estado,
                "motivo": licencia.motivo,
                "fecha_inicio": licencia.fecha_inicio.isoformat(),
                "fecha_fin": licencia.fecha_fin.isoformat(),
                "fecha_solicitud": licencia.fecha_solicitud.isoformat()
            }
            for licencia in licencias
        ]

        return {
            "success": True,
            "detail": "Licencias obtenidas correctamente.",
            "data": licencias_list
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
