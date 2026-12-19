from pydantic import BaseModel
from datetime import datetime
from models.agendamento_model import StatusAgendamento

class SessionUsuario(BaseModel):
  user_id: int
  token_hash: str
  created_at: datetime