from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.novedades_eliminar import eliminar_novedad_service
from schemas.novedades import EliminarNovedadRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/novedades",
    tags=["Novedades"]
)

security_scheme = HTTPBearer()


@router.post(
    "/eliminar",
    dependencies=[Depends(require_role("PERMISO_ELIMINAR_NOVEDADES_GESTION"))]
)
async def eliminar_novedad(
    request_body: EliminarNovedadRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Elimina una novedad del sistema.
    """
    try:
        result = eliminar_novedad_service(request_body.id_novedad)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
