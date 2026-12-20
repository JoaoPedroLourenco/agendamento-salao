from pydantic import BaseModel
from datetime import datetime
from models.usuario_model import FuncoesUsuario

class CadastroUsuario(BaseModel):
  nome: str
  sobrenome: str
  telefone: str
  senha_hash: str
  tipo_usuario: FuncoesUsuario
  created_at: datetime


class LoginUsuario(BaseModel):
  telefone: str
  senha_hash: str

class AtualizarUsuario(BaseModel):
  nome: str | None = None
  sobrenome: str | None = None
  telefone: str | None = None
  senha_hash: str | None = None