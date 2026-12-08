from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.novedades_lista import listar_novedades_service
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/novedades",
    tags=["Novedades"]
)

security_scheme = HTTPBearer()


@router.get(
    "/lista",
    dependencies=[Depends(require_role("PERMISO_LISTAR_NOVEDADES_GESTION"))]
)
async def listar_novedades(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de todas las novedades.
    """
    try:
        result = listar_novedades_service()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
