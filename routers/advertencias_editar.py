from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.advertencias_editar import editar_advertencia_service
from schemas.advertencias import EditarAdvertenciaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/advertencias",
    tags=["Advertencias"]
)

security_scheme = HTTPBearer()


@router.post(
    "/editar",
    dependencies=[Depends(require_role("PERMISO_EDITAR_ADVERTENCIAS_GESTION"))]
)
async def editar_advertencia(
    request_body: EditarAdvertenciaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Edita una advertencia.
    No permite editar: id_usuario_advertido, nombre_usuario_advertido, apellido_usuario_advertido
    """
    try:
        result = editar_advertencia_service(
            id_advertencia=request_body.id_advertencia,
            motivo=request_body.motivo,
            detalles=request_body.detalles
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
