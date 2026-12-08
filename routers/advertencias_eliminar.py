from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.advertencias_eliminar import eliminar_advertencia_service
from schemas.advertencias import EliminarAdvertenciaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/advertencias",
    tags=["Advertencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/eliminar",
    dependencies=[Depends(require_role("PERMISO_ELIMINAR_ADVERTENCIAS_GESTION"))]
)
async def eliminar_advertencia(
    request_body: EliminarAdvertenciaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Elimina una advertencia del sistema.
    """
    try:
        result = eliminar_advertencia_service(request_body.id_advertencia)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
