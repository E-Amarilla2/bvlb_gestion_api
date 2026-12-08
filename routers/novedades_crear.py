from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.novedades_crear import crear_novedad_service
from schemas.novedades import CrearNovedadRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/novedades",
    tags=["Novedades"]
)

security_scheme = HTTPBearer()


@router.post(
    "/crear",
    dependencies=[Depends(require_role("PERMISO_CREAR_NOVEDADES_GESTION"))]
)
async def crear_novedad(
    request_body: CrearNovedadRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Crea una nueva novedad en el sistema.
    Los datos del usuario creador se extraen del JWT.
    """
    try:
        result = crear_novedad_service(
            id_usuario_creador=current_user.id,
            nombre_usuario_creador=current_user.first_name or "",
            apellido_usuario_creador=current_user.last_name or "",
            titulo=request_body.titulo,
            descripcion=request_body.descripcion
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
