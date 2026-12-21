
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.usuario_service import UsuarioService
from app.schemas.usuario_schema import CadastroUsuario, AtualizarUsuario

router = APIRouter(prefix="/usuarios", tags=["Usuários"])


@router.post("/")
def cadastrar_usuario(
    dados_usuario: CadastroUsuario,
    database: Session = Depends(get_db)
):
    service = UsuarioService(database)

    try:
        return service.cadastrar(dados_usuario)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Não foi possível cadastrar o usuário."
        )


@router.patch("/{id_usuario}")
def editar_usuario(
    id_usuario: int,
    dados_usuario: AtualizarUsuario,
    database: Session = Depends(get_db)
):
    service = UsuarioService(database)

    try:
        return service.editar(id_usuario, dados_usuario)
    except ValueError as erro:
        raise HTTPException(
            status_code=400,
            detail=str(erro)
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erro ao atualizar usuário."
        )


@router.delete("/{id_usuario}")
def deletar_usuario(
    id_usuario: int,
    database: Session = Depends(get_db)
):
    service = UsuarioService(database)

    try:
        resultado = service.deletar(id_usuario)

        if not resultado:
            raise HTTPException(
                status_code=404,
                detail="Usuário não encontrado."
            )

        return {"mensagem": "Usuário deletado com sucesso."}

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Erro ao deletar usuário."
        )
