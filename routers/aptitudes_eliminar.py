from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.aptitudes_eliminar import eliminar_aptitud_service
from schemas.aptitudes import EliminarAptitudRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/aptitudes",
    tags=["Aptitudes"]
)

security_scheme = HTTPBearer()


@router.post(
    "/eliminar",
    dependencies=[Depends(require_role("PERMISO_ELIMINAR_APTITUDES_GESTION"))]
)
async def eliminar_aptitud(
    request_body: EliminarAptitudRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Elimina una aptitud del sistema.
    """
    try:
        result = eliminar_aptitud_service(request_body.id_aptitud)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
