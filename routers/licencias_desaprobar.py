from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.licencias_desaprobar import desaprobar_licencia_service
from schemas.licencias import DesaprobarLicenciaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/licencias",
    tags=["Licencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/desaprobar",
    dependencies=[Depends(require_role("PERMISO_DESAPROBAR_LICENCIAS_GESTION"))]
)
async def desaprobar_licencia(
    request_body: DesaprobarLicenciaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Desaprueba una solicitud de licencia.
    Los datos del usuario desaprobante se extraen del JWT.
    """
    try:
        result = desaprobar_licencia_service(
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
