from pydantic import BaseModel
from datetime import datetime
from models.agendamento_model import StatusAgendamento

class CadastroAgendamento(BaseModel):
  cliente_id: int
  data_agendada: datetime
  status: StatusAgendamento
  created_at: datetime
