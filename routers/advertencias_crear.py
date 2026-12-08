from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.advertencias_crear import crear_advertencia_service
from schemas.advertencias import CrearAdvertenciaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/advertencias",
    tags=["Advertencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/crear",
    dependencies=[Depends(require_role("PERMISO_CREAR_ADVERTENCIAS_GESTION"))]
)
async def crear_advertencia(
    request_body: CrearAdvertenciaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Crea una nueva advertencia en el sistema.
    Los datos del usuario advirtiente se extraen del JWT.
    """
    try:
        result = crear_advertencia_service(
            id_usuario_advertido=request_body.id_usuario_advertido,
            nombre_usuario_advertido=request_body.nombre_usuario_advertido,
            apellido_usuario_advertido=request_body.apellido_usuario_advertido,
            motivo=request_body.motivo,
            detalles=request_body.detalles,
            id_usuario_advirtiente=current_user.id,
            nombre_usuario_advirtiente=current_user.first_name or "",
            apellido_usuario_advirtiente=current_user.last_name or ""
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
