from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.advertencias_lista import listar_advertencias_service
from schemas.advertencias import ListarAdvertenciasPersonalesRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/advertencias",
    tags=["Advertencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista-personal",
    dependencies=[Depends(require_role("PERMISO_LISTAR_ADVERTENCIAS_PERSONALES_GESTION"))]
)
async def listar_advertencias_personales(
    request_body: ListarAdvertenciasPersonalesRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de advertencias personales del usuario autenticado.
    Se filtra automáticamente por el id del usuario actual (JWT).
    No requiere parámetros adicionales.
    """
    try:
        result = listar_advertencias_service(
            id_usuario_advertido=current_user.id
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
