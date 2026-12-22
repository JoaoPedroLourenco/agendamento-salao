from sqlalchemy.orm import Session

from app.repositories.usuario_repository import UsuarioRepository

from app.schemas.usuario_schema import CadastroUsuario, AtualizarUsuario
from app.models.usuario_model import Usuario, FuncoesUsuario

from app.core.security import gerar_hash_senha

class UsuarioService:
  def __init__(self, database):
    self.database = database
    self.repository = UsuarioRepository(database)

  def cadastrar(self, dados_usuario: CadastroUsuario):
    senha_convertida = gerar_hash_senha(dados_usuario.senha_hash)
    
    try:
      
      novo_usuario = Usuario(
        nome = dados_usuario.nome,
        sobrenome = dados_usuario.sobrenome,
        telefone = dados_usuario.telefone,
        senha_hash = senha_convertida,
        funcao_usuario = FuncoesUsuario.CLIENTE
      )


      usuario = self.repository.cadastro_usuario(novo_usuario)

      self.database.commit()
      self.database.refresh(usuario)

      return usuario

    except Exception:
      self.database.rollback()
      raise 

  def deletar(self, id_usuario: int):
    try:
      usuario = self.repository.buscar_por_id(id_usuario)

      if not usuario:
        return False

      self.repository.deletar_usuario(id_usuario)
      self.database.commit()

      return True
    except Exception:
       self.database.rollback()
       raise

  def editar(self, id_usuario: int, dados_usuario: AtualizarUsuario):
    try:
        usuario = self.repository.buscar_por_id(id_usuario)

        if not usuario:
            raise ValueError("Usuário não encontrado.")

        if dados_usuario.telefone:
            usuario_telefone = self.repository.buscar_por_telefone(
                dados_usuario.telefone
            )

            # verifica o id para que não bloqueie o usuário de ter o próprio telefone
            if usuario_telefone and usuario_telefone.id_usuario != id_usuario:
                raise ValueError("Telefone já cadastrado.")

            usuario.telefone = dados_usuario.telefone

        if dados_usuario.nome is not None:
            usuario.nome = dados_usuario.nome

        if dados_usuario.sobrenome is not None:
            usuario.sobrenome = dados_usuario.sobrenome

        self.database.commit()
        self.database.refresh(usuario)

        return usuario

    except Exception:
        self.database.rollback()
        raise