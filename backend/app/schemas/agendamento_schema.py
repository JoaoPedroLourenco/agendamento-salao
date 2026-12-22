from pydantic import BaseModel
from datetime import datetime

class CadastroAgendamento(BaseModel):
  cliente_id: int
  data_agendada: datetime
