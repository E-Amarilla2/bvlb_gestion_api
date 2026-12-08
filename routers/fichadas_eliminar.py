from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.fichadas_eliminar import eliminar_fichada_service
from schemas.fichadas import EliminarFichadaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/fichadas",
    tags=["Fichadas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/eliminar",
    dependencies=[Depends(require_role("PERMISO_ELIMINAR_FICHADAS_GESTION"))]
)
async def eliminar_fichada(
    request_body: EliminarFichadaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Elimina una fichada registrada.
    """
    try:
        result = eliminar_fichada_service(request_body.id_fichada)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
