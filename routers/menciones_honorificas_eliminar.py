from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.menciones_honorificas_eliminar import eliminar_mencion_honorifica_service
from schemas.menciones_honorificas import EliminarMencionRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/menciones-honorificas",
    tags=["Menciones Honoríficas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/eliminar",
    dependencies=[Depends(require_role("PERMISO_ELIMINAR_MENCIONES_GESTION"))]
)
async def eliminar_mencion_honorifica(
    request_body: EliminarMencionRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Elimina una mención honorífica del sistema.
    """
    try:
        result = eliminar_mencion_honorifica_service(request_body.id_mencion)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
