from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.licencias_crear import crear_licencia_service
from schemas.licencias import CrearLicenciaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/licencias",
    tags=["Licencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/crear",
    dependencies=[Depends(require_role("PERMISO_CREAR_LICENCIAS_GESTION"))]
)
async def crear_licencia(
    request_body: CrearLicenciaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Crea una nueva solicitud de licencia.
    Los datos del usuario solicitante se extraen del JWT.
    """
    try:
        result = crear_licencia_service(
            id_usuario_solicitante=current_user.id,
            nombre_usuario_solicitante=current_user.first_name or "",
            apellido_usuario_solicitante=current_user.last_name or "",
            motivo=request_body.motivo,
            fecha_inicio=request_body.fecha_inicio,
            fecha_fin=request_body.fecha_fin
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
