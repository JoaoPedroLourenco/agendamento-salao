from datetime import datetime, timedelta


from app.repositories.agendamento_repository import AgendamentoRepository
from app.models.agendamento_model import Agendamento, StatusAgendamento
from app.models.usuario_model import Usuario, FuncoesUsuario


from app.schemas.agendamento_schema import CadastroAgendamento


class AgendamentoService:
  def __init__(self, database):
    self.database = database
    self.repository = AgendamentoRepository(database)

  def agendar(self, dados_agendamento: CadastroAgendamento):
    try:
      novo_agendamento = Agendamento(
        cliente_id = dados_agendamento.cliente_id,
        data_agendada = dados_agendamento.data_agendada,
        status = StatusAgendamento.PENDENTE
      )

      agendamento = self.repository.agendar(novo_agendamento)

      self.database.commit()
      self.database.refresh(agendamento)

      return agendamento
    except Exception:
      self.database.rollback()
      raise

  def cancelar(self, id_agendamento: int):
    try:
      agendamento = self.repository.buscar_por_id(id_agendamento)

      if not agendamento:
        return False

      self.repository.cancelar(id_agendamento)
      self.database.commit()
      return True
    except Exception:
      self.database.rollback()
      raise Exception

  
  def mudar_data(self, id_agendamento: int, nova_data: datetime, usuario: Usuario):
    try:
        agendamento = self.repository.buscar_por_id(id_agendamento)

        if not agendamento:
            raise ValueError("Agendamento não encontrado.")

        if usuario.funcao_usuario == FuncoesUsuario.CLIENTE:
            diferenca = agendamento.data_agendada - datetime.now()

            if diferenca < timedelta(days=2):
                raise ValueError("Prazo mínimo de 2 dias não respeitado.")

        self.repository.mudar_data(
            id_agendamento,
            nova_data,
            usuario.id_usuario
        )

        self.database.commit()
        self.database.refresh(agendamento)

        return agendamento

    except Exception:
        self.database.rollback()
        raise

    





