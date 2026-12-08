from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.licencias_eliminar import eliminar_licencia_service
from schemas.licencias import EliminarLicenciaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/licencias",
    tags=["Licencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/eliminar",
    dependencies=[Depends(require_role("PERMISO_ELIMINAR_LICENCIAS_GESTION"))]
)
async def eliminar_licencia(
    request_body: EliminarLicenciaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Elimina una solicitud de licencia.
    """
    try:
        result = eliminar_licencia_service(request_body.id_licencia)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
