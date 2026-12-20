from sqlalchemy.orm import Session

from models.agendamento_model import Agendamento, StatusAgendamento

from datetime import datetime

class AgendamentoRepository:

  def __init__(self, database: Session):
    self.database = database

  def agendar(self, agendamento: Agendamento):
    self.database.add(agendamento)
    self.database.flush()
    return agendamento

  def cancelar(self, id_agendamento: int):
    agendamento = self.database.query(Agendamento).filter(Agendamento.id_agendamento == id_agendamento).first()

    if not agendamento:
      return False

    agendamento.status == StatusAgendamento.CANCELADO

    self.database.flush()

    return True

  def mudar_data(self, id_agendamento: int, data, updated_by):
    agendamento = self.database.query(Agendamento).filter(id_agendamento == Agendamento.id_agendamento).first()

    if not agendamento:
      return False

    agendamento.data_agendada = data
    agendamento.updated_at = datetime.now()
    agendamento.updated_by = updated_by

    self.database.flush()

  def listar_agendamentos(self):
    return self.database.query(Agendamento).all()

  def agendamento_por_cliente(self, id_cliente):
    return self.database.query(Agendamento).filter(Agendamento.cliente_id == id_cliente).all()
