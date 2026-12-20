from sqlalchemy.orm import Session

from models.usuario_model import Usuario as UsuarioModel

class UsuarioRepository:

  def __init__(self, database: Session):
    self.database = database

  def cadastro_usuario(self, usuario: UsuarioModel):
    self.database.add(usuario)
    self.database.flush()

    return usuario

  def buscar_por_id(self, id_usuario: int):
    return self.database.query(UsuarioModel).filter(UsuarioModel.id_usuario == id_usuario).first()

  def listar_todos(self):
    return self.database.query(UsuarioModel).all()

  def deletar_usuario(self, id_usuario: int):
    usuario = self.database.query(UsuarioModel).filter(id_usuario == UsuarioModel.id_usuario).first()

    if usuario:
      self.database.delete(usuario)
      self.database.flush()
      return True

    return False

    
  

    