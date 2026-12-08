from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.menciones_honorificas_lista_personal import listar_menciones_honorificas_personales_service
from schemas.menciones_honorificas import ListarMencionesPersonalesRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/menciones-honorificas",
    tags=["Menciones Honoríficas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista-personal",
    dependencies=[Depends(require_role("PERMISO_LISTAR_MENCIONES_PERSONALES_GESTION"))]
)
async def listar_menciones_honorificas_personales(
    request_body: ListarMencionesPersonalesRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de menciones honoríficas personales del usuario autenticado.
    Se filtra automáticamente por el id del usuario actual (JWT).
    """
    try:
        result = listar_menciones_honorificas_personales_service(current_user.id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
