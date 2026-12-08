from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.licencias_aprobar import aprobar_licencia_service
from schemas.licencias import AprobarLicenciaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/licencias",
    tags=["Licencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/aprobar",
    dependencies=[Depends(require_role("PERMISO_APROBAR_LICENCIAS_GESTION"))]
)
async def aprobar_licencia(
    request_body: AprobarLicenciaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Aprueba una solicitud de licencia.
    Los datos del usuario aprobante se extraen del JWT.
    """
    try:
        result = aprobar_licencia_service(
            id_licencia=request_body.id_licencia,
            id_usuario_aprobante=current_user.id,
            nombre_usuario_aprobante=current_user.first_name or "",
            apellido_usuario_aprobante=current_user.last_name or ""
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
