from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security.permissions import require_role
from security.dependencies import get_current_user
from services.fichadas_listar_por_dia import listar_fichadas_por_dia_service
from schemas.fichadas import ListarFichadasPorDiaRequest
from schemas.authenticated_user import AuthenticatedUser

router = APIRouter(
    prefix="/fichadas",
    tags=["Fichadas"]
)

security_scheme = HTTPBearer()


@router.post(
    "/listar-por-dia",
    dependencies=[Depends(require_role("PERMISO_LISTAR_FICHADAS_GESTION"))]
)
async def listar_fichadas_por_dia(
    request_body: ListarFichadasPorDiaRequest,
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    current_user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Obtiene el listado de fichadas para un día específico.
    Opcionalmente se puede filtrar por usuario.
    """
    try:
        result = listar_fichadas_por_dia_service(
            fecha=request_body.fecha,
            id_usuario=request_body.id_usuario
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
