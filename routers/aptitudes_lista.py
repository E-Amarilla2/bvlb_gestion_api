from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.aptitudes_lista import listar_aptitudes_service
from schemas.aptitudes import ListarAptitudesRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/aptitudes",
    tags=["Aptitudes"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista",
    dependencies=[Depends(require_role("PERMISO_LISTAR_APTITUDES_GESTION"))]
)
async def listar_aptitudes(
    request_body: ListarAptitudesRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de todas las aptitudes.
    Se puede filtrar opcionalmente por id_usuario_registrado.
    """
    try:
        result = listar_aptitudes_service(request_body.id_usuario_registrado)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
