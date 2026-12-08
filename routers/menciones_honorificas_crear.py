from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.menciones_honorificas_crear import crear_mencion_honorifica_service
from schemas.menciones_honorificas import CrearMencionRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/menciones-honorificas",
    tags=["Menciones Honoríficas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/crear",
    dependencies=[Depends(require_role("PERMISO_CREAR_MENCIONES_GESTION"))]
)
async def crear_mencion_honorifica(
    request_body: CrearMencionRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Crea una nueva mención honorífica en el sistema.
    Los datos del usuario mencionado se extraen del request body.
    """
    try:
        result = crear_mencion_honorifica_service(
            id_usuario_mencionado=request_body.id_usuario_mencionado,
            nombre_usuario_mencionado=request_body.nombre_usuario_mencionado,
            apellido_usuario_mencionado=request_body.apellido_usuario_mencionado,
            titulo=request_body.titulo,
            descripcion=request_body.descripcion
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
