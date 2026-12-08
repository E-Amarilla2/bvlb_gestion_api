from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.licencias_lista_personal import listar_licencias_personales_service
from schemas.licencias import ListarLicenciasPersonalesRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/licencias",
    tags=["Licencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista-personal",
    dependencies=[Depends(require_role("PERMISO_LISTAR_LICENCIAS_PERSONALES_GESTION"))]
)
async def listar_licencias_personales(
    request_body: ListarLicenciasPersonalesRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de licencias personales del usuario autenticado.
    Se filtra automáticamente por el id del usuario actual (JWT).
    Retorna solo: estado, fecha_inicio, fecha_fin, motivo
    """
    try:
        result = listar_licencias_personales_service(current_user.id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
