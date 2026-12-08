from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.menciones_honorificas_lista import listar_menciones_honorificas_service
from schemas.menciones_honorificas import ListarMencionesRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/menciones-honorificas",
    tags=["Menciones Honoríficas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista",
    dependencies=[Depends(require_role("PERMISO_LISTAR_MENCIONES_GESTION"))]
)
async def listar_menciones_honorificas(
    request_body: ListarMencionesRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de todas las menciones honoríficas.
    Se puede filtrar opcionalmente por id_usuario_mencionado.
    """
    try:
        result = listar_menciones_honorificas_service(request_body.id_usuario_mencionado)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
