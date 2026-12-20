from sqlalchemy.orm import Session as DBSession
from models.sessions_model import UserSession

class UsuarioSession:

  def __init__(self, database: DBSession):
    self.database = database

  def criar_session(self, user_id: int, token_hash: str, expired_at):
    nova_session = UserSession(
      user_id = user_id,
      token_hash = token_hash,
      expired_at = expired_at
    )

    self.database.add(nova_session)
    self.database.flush()

    return nova_session

  def buscar_por_token_hash(self, token_hash: str):
    return self.database.query(UserSession).filter(UserSession.token_hash == token_hash).first()

  def revogar_session(self, session_id: int):
    sessao = self.database.query(UserSession).filter(UserSession.id_session == session_id).first()

    if not sessao:
      return None

    sessao.revoked = True
    self.database.flush()

    return sessao

  def revogar_todas_sessions(self, user_id: int):
    self.database.query(UserSession).filter(
      UserSession.user_id == user_id,
      UserSession.revoked == False
    ).update({"revoked": True})

    self.database.flush()
