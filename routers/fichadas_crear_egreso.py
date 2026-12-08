from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.fichadas_crear_egreso import crear_egreso_fichada_service
from schemas.fichadas import CrearFichadaEgresoRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/fichadas",
    tags=["Fichadas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/crear-egreso",
    dependencies=[Depends(require_role("PERMISO_CREAR_FICHADAS_GESTION"))]
)
async def crear_egreso_fichada(
    request_body: CrearFichadaEgresoRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Registra un egreso de un usuario.
    El registrante se extrae del JWT, el fichante viene en el request.
    """
    try:
        result = crear_egreso_fichada_service(
            id_usuario_registrante=current_user.id,
            nombre_usuario_registrante=current_user.first_name or "",
            apellido_usuario_registrante=current_user.last_name or "",
            id_usuario_fichante=request_body.id_usuario_fichante,
            nombre_usuario_fichante=request_body.nombre_usuario_fichante,
            apellido_usuario_fichante=request_body.apellido_usuario_fichante,
            hora_fichada=request_body.hora_fichada
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
