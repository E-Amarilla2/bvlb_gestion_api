import importlib

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import os
from dotenv import load_dotenv

from config import db
from config.sql_loader import cargar_datos_iniciales

from models.advertencias import Advertencias
from models.aptitudes import Aptitudes
from models.fichadas import Fichadas
from models.licencias import Licencias
from models.menciones_honorificas import MencionesHonorificas
from models.novedades import Novedades

from routers.fichadas_crear_ingreso import router as fichadas_crear_ingreso_router
from routers.fichadas_crear_egreso import router as fichadas_crear_egreso_router
from routers.fichadas_eliminar import router as fichadas_eliminar_router
from routers.fichadas_listar_por_dia import router as fichadas_listar_por_dia_router
from routers.fichadas_usuarios_activos import router as fichadas_usuarios_activos_router

from routers.novedades_crear import router as novedades_crear_router
from routers.novedades_eliminar import router as novedades_eliminar_router
from routers.novedades_lista import router as novedades_lista_router

from routers.advertencias_lista import router as advertencias_lista_router
from routers.advertencias_lista_personal import router as advertencias_lista_personal_router
from routers.advertencias_detalle import router as advertencias_detalle_router
from routers.advertencias_editar import router as advertencias_editar_router
from routers.advertencias_eliminar import router as advertencias_eliminar_router
from routers.advertencias_crear import router as advertencias_crear_router

from routers.licencias_lista import router as licencias_lista_router
from routers.licencias_aprobar import router as licencias_aprobar_router
from routers.licencias_desaprobar import router as licencias_desaprobar_router
from routers.licencias_eliminar import router as licencias_eliminar_router
from routers.licencias_crear import router as licencias_crear_router
from routers.licencias_lista_personal import router as licencias_lista_personal_router

from routers.aptitudes_lista import router as aptitudes_lista_router
from routers.aptitudes_lista_personal import router as aptitudes_lista_personal_router
from routers.aptitudes_crear import router as aptitudes_crear_router
from routers.aptitudes_eliminar import router as aptitudes_eliminar_router

from routers.menciones_honorificas_lista import router as menciones_lista_router
from routers.menciones_honorificas_lista_personal import router as menciones_lista_personal_router
from routers.menciones_honorificas_crear import router as menciones_crear_router
from routers.menciones_honorificas_eliminar import router as menciones_eliminar_router

load_dotenv()
    
with create_engine(
    f"mysql+pymysql://{os.getenv('DB_USER')}:{quote_plus(os.getenv('DB_PASSWORD', ''))}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}"
).connect() as connection:
    connection.execute(text(f"CREATE DATABASE IF NOT EXISTS {os.getenv('DB_NAME')}"))
    print(f"✓ Base de datos '{os.getenv('DB_NAME')}' verificada o creada exitosamente")

#db.Base.metadata.drop_all(bind=db.engine)
#db.Base.metadata.create_all(bind=db.engine)
#cargar_datos_iniciales()

app = FastAPI(title="API BVLB Gestión", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(fichadas_crear_ingreso_router)
app.include_router(fichadas_crear_egreso_router)
app.include_router(fichadas_eliminar_router)
app.include_router(fichadas_listar_por_dia_router)
app.include_router(fichadas_usuarios_activos_router)

app.include_router(novedades_crear_router)
app.include_router(novedades_eliminar_router)
app.include_router(novedades_lista_router)

app.include_router(advertencias_lista_router)
app.include_router(advertencias_lista_personal_router)
app.include_router(advertencias_detalle_router)
app.include_router(advertencias_editar_router)
app.include_router(advertencias_eliminar_router)
app.include_router(advertencias_crear_router)

app.include_router(licencias_lista_router)
app.include_router(licencias_aprobar_router)
app.include_router(licencias_desaprobar_router)
app.include_router(licencias_eliminar_router)
app.include_router(licencias_crear_router)
app.include_router(licencias_lista_personal_router)

app.include_router(aptitudes_lista_router)
app.include_router(aptitudes_lista_personal_router)
app.include_router(aptitudes_crear_router)
app.include_router(aptitudes_eliminar_router)

app.include_router(menciones_lista_router)
app.include_router(menciones_lista_personal_router)
app.include_router(menciones_crear_router)
app.include_router(menciones_eliminar_router)