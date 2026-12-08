from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.aptitudes_crear import crear_aptitud_service
from schemas.aptitudes import CrearAptitudRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/aptitudes",
    tags=["Aptitudes"]
)

security_scheme = HTTPBearer()


@router.post(
    "/crear",
    dependencies=[Depends(require_role("PERMISO_CREAR_APTITUDES_GESTION"))]
)
async def crear_aptitud(
    request_body: CrearAptitudRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Crea una nueva aptitud en el sistema.
    Los datos del usuario registrado se extraen del request body.
    """
    try:
        result = crear_aptitud_service(
            id_usuario_registrado=request_body.id_usuario_registrado,
            nombre_usuario_registrado=request_body.nombre_usuario_registrado,
            apellido_usuario_registrado=request_body.apellido_usuario_registrado,
            titulo=request_body.titulo,
            descripcion=request_body.descripcion
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
