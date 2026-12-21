
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from datetime import datetime

from app.config.database import get_db
from app.services.agendamento_service import AgendamentoService
from app.schemas.agendamento_schema import CadastroAgendamento
from app.models.usuario_model import Usuario

router = APIRouter(prefix="/agendamentos", tags=["Agendamentos"])


@router.post("/")
def cadastrar_agendamento(
    dados_agendamento: CadastroAgendamento,
    database: Session = Depends(get_db)
):
    service = AgendamentoService(database)

    return service.agendar(dados_agendamento)

@router.patch("/{id_agendamento}/cancelar")
def cancelar_agendamento(
    id_agendamento: int,
    database: Session = Depends(get_db)
):
    service = AgendamentoService(database)

    try:
        resultado = service.cancelar(id_agendamento)

        if not resultado:
            raise HTTPException(
                status_code=404,
                detail="Agendamento não encontrado."
            )

        return {"mensagem": "Agendamento cancelado com sucesso."}

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erro ao cancelar agendamento."
        )



from datetime import datetime
from fastapi import Body

from app.models.usuario_model import Usuario


@router.patch("/{id_agendamento}/data")
def alterar_data_agendamento(
    id_agendamento: int,
    nova_data: datetime = Body(..., embed=True),
    id_usuario: int = Body(..., embed=True),
    database: Session = Depends(get_db)
):
    service = AgendamentoService(database)

    usuario = database.query(Usuario).filter(
        Usuario.id_usuario == id_usuario
    ).first()

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuário não encontrado."
        )

    try:
        agendamento = service.mudar_data(
            id_agendamento,
            nova_data,
            usuario
        )

        return agendamento

    except ValueError as erro:
        raise HTTPException(
            status_code=400,
            detail=str(erro)
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erro ao alterar a data do agendamento."
        )

