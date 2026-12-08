from config.db import SessionLocal
from models.advertencias import Advertencias
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import func
from typing import Optional


def listar_advertencias_service(id_usuario_advertido: Optional[str] = None, anio: Optional[int] = None):
    """
    Obtiene el listado de advertencias.
    Puede filtrarse opcionalmente por id_usuario_advertido y/o año.
    Si no se especifica id_usuario_advertido, retorna todas las advertencias.
    """
    db = SessionLocal()
    try:
        query = db.query(Advertencias)

        # Filtro opcional por id_usuario_advertido
        if id_usuario_advertido and id_usuario_advertido != "0":
            query = query.filter(
                Advertencias.id_usuario_advertido == id_usuario_advertido.strip()
            )

        # Filtro opcional por año
        if anio and anio != 0:
            query = query.filter(
                func.year(Advertencias.fecha) == anio
            )

        advertencias = query.all()

        if not advertencias:
            return {
                "success": True,
                "detail": "No hay advertencias registradas con los filtros especificados.",
                "data": []
            }

        advertencias_list = [
            {
                "id_advertencia": advertencia.id_advertencia,
                "id_usuario_advertido": advertencia.id_usuario_advertido,
                "nombre_usuario_advertido": advertencia.nombre_usuario_advertido,
                "apellido_usuario_advertido": advertencia.apellido_usuario_advertido,
                "fecha": advertencia.fecha.isoformat(),
                "motivo": advertencia.motivo
            }
            for advertencia in advertencias
        ]

        return {
            "success": True,
            "detail": "Advertencias obtenidas correctamente.",
            "data": advertencias_list
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
