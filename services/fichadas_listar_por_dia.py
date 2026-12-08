from config.db import SessionLocal
from models.fichadas import Fichadas
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime


def listar_fichadas_por_dia_service(fecha: str, id_usuario: str = None):
    """
    Obtiene el listado de fichadas para un día específico.
    Opcionalmente filtra por usuario.
    fecha: formato YYYY-MM-DD
    """
    db = SessionLocal()
    try:
        # Validar formato de fecha
        try:
            fecha_obj = datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Formato de fecha inválido. Usar YYYY-MM-DD")

        # Crear rango de fechas para el día completo
        fecha_inicio = fecha_obj.replace(hour=0, minute=0, second=0, microsecond=0)
        fecha_fin = fecha_obj.replace(hour=23, minute=59, second=59, microsecond=999999)

        query = db.query(Fichadas).filter(
            Fichadas.hora_fichada >= fecha_inicio,
            Fichadas.hora_fichada <= fecha_fin
        )

        if id_usuario:
            query = query.filter(Fichadas.id_usuario_fichante == id_usuario.strip())

        fichadas = query.all()

        if not fichadas:
            return {
                "success": True,
                "detail": "No hay fichadas registradas para el día y filtros especificados.",
                "data": []
            }

        fichadas_list = [
            {
                "id_fichada": fichada.id_fichada,
                "id_usuario_fichante": fichada.id_usuario_fichante,
                "nombre_usuario_fichante": fichada.nombre_usuario_fichante,
                "apellido_usuario_fichante": fichada.apellido_usuario_fichante,
                "hora_fichada": fichada.hora_fichada.isoformat(),
                "tipo_fichada": fichada.tipo_fichada,
                "id_usuario_registrante": fichada.id_usuario_registrante,
                "nombre_usuario_registrante": fichada.nombre_usuario_registrante,
                "apellido_usuario_registrante": fichada.apellido_usuario_registrante
            }
            for fichada in fichadas
        ]

        return {
            "success": True,
            "detail": f"Fichadas obtenidas correctamente para {fecha}.",
            "data": fichadas_list
        }
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
