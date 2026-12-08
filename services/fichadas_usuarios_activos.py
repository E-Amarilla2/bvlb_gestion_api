from config.db import SessionLocal
from models.fichadas import Fichadas
from sqlalchemy import func, desc
from sqlalchemy.exc import SQLAlchemyError


def fichadas_usuarios_activos_service():
    """
    Retorna todos los usuarios cuyo último registro de fichada tiene tipo_fichada = "INGRESO".
    Es decir, usuarios que actualmente están "dentro" (entrada pendiente de egreso).
    
    Retorna: nombre_usuario_fichante, apellido_usuario_fichante, hora_fichada, tipo_fichada
    """
    db = SessionLocal()
    try:
        # Subquery para obtener el ID de la última fichada por usuario
        subquery = db.query(
            func.max(Fichadas.id_fichada).label('max_id')
        ).group_by(
            Fichadas.id_usuario_fichante
        ).subquery()
        
        # Query principal para obtener los últimos registros que son INGRESO
        usuarios_entrada_pendiente = db.query(
            Fichadas.id_usuario_fichante,
            Fichadas.nombre_usuario_fichante,
            Fichadas.apellido_usuario_fichante,
            Fichadas.hora_fichada,
            Fichadas.tipo_fichada
        ).join(
            subquery,
            Fichadas.id_fichada == subquery.c.max_id
        ).filter(
            Fichadas.tipo_fichada == "INGRESO"
        ).order_by(
            desc(Fichadas.hora_fichada)
        ).all()
        
        # Convertir resultados a diccionarios
        resultado = []
        for registro in usuarios_entrada_pendiente:
            resultado.append({
                "id_usuario_fichante": registro.id_usuario_fichante,
                "nombre_usuario_fichante": registro.nombre_usuario_fichante,
                "apellido_usuario_fichante": registro.apellido_usuario_fichante,
                "hora_fichada": registro.hora_fichada,
                "tipo_fichada": registro.tipo_fichada
            })
        
        return {
            "success": True,
            "data": resultado,
            "total": len(resultado)
        }
        
    except SQLAlchemyError as e:
        raise Exception(f"Error en la base de datos: {str(e)}")
    finally:
        db.close()
