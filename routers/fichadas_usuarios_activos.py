from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.fichadas_usuarios_activos import fichadas_usuarios_activos_service
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/fichadas",
    tags=["Fichadas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/usuarios-activos",
    dependencies=[Depends(require_role("PERMISO_LISTAR_FICHADAS_GESTION"))]
)
async def obtener_usuarios_entrada_pendiente(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Retorna todos los usuarios cuyo último registro de fichada tiene tipo_fichada = "INGRESO".
    """
    try:
        result = fichadas_usuarios_activos_service()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
