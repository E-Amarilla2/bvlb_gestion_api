from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.advertencias_lista import listar_advertencias_service
from schemas.advertencias import ListarAdvertenciasRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/advertencias",
    tags=["Advertencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista",
    dependencies=[Depends(require_role("PERMISO_LISTAR_ADVERTENCIAS_GESTION"))]
)
async def listar_advertencias(
    request_body: ListarAdvertenciasRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de advertencias del usuario autenticado.
    Se filtra obligatoriamente por el id del usuario actual (JWT).
    """
    try:
        result = listar_advertencias_service(
            id_usuario_advertido=request_body.id_usuario_advertido,
            anio=request_body.anio
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
