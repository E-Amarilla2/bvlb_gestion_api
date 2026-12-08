from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.advertencias_detalle import detalle_advertencia_service
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/advertencias",
    tags=["Advertencias"]
)

security_scheme = HTTPBearer()


@router.get(
    "/detalle/{id_advertencia}",
    dependencies=[Depends(require_role("PERMISO_LISTAR_ADVERTENCIAS_GESTION"))]
)
async def detalle_advertencia(
    id_advertencia: int,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene todos los detalles de una advertencia específica.
    """
    try:
        result = detalle_advertencia_service(id_advertencia)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
