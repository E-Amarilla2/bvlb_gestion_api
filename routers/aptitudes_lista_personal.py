from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.aptitudes_lista_personal import listar_aptitudes_personales_service
from schemas.aptitudes import ListarAptitudesPersonalesRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/aptitudes",
    tags=["Aptitudes"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista-personal",
    dependencies=[Depends(require_role("PERMISO_LISTAR_APTITUDES_PERSONALES_GESTION"))]
)
async def listar_aptitudes_personales(
    request_body: ListarAptitudesPersonalesRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de aptitudes personales del usuario autenticado.
    Se filtra automáticamente por el id del usuario actual (JWT).
    """
    try:
        result = listar_aptitudes_personales_service(current_user.id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
