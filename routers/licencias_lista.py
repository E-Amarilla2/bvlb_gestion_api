from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.licencias_lista import listar_licencias_service
from schemas.licencias import ListarLicenciasRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/licencias",
    tags=["Licencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/lista",
    dependencies=[Depends(require_role("PERMISO_LISTAR_LICENCIAS_GESTION"))]
)
async def listar_licencias(
    request_body: ListarLicenciasRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de solicitudes de licencias.
    Puede filtrarse por año, personal (id_usuario_solicitante) o estado.
    """
    try:
        result = listar_licencias_service(
            anio=request_body.anio,
            id_usuario_solicitante=request_body.id_usuario_solicitante,
            estado=request_body.estado
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
