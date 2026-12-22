from app.config.database import Base
from sqlalchemy import String, Integer, Enum as SQLAlchemyEnum, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column

from enum import Enum

class StatusAgendamento(Enum):
  PENDENTE = 'PENDENTE'
  CONFIRMADO = 'CONFIRMADO'
  CANCELADO = 'CANCELADO'
  CONCLUIDO = 'CONCLUIDO'

class Agendamento(Base):
  __tablename__ = "agendamento"
  id_agendamento: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
  cliente_id: Mapped[int] = mapped_column(Integer, ForeignKey("usuario.id_usuario"), nullable=False)
  data_agendada: Mapped[datetime] = mapped_column(DateTime, nullable=False)
  status: Mapped[StatusAgendamento] = mapped_column(SQLAlchemyEnum(StatusAgendamento), nullable=False)
  created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.now)
  updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
  updated_by: Mapped[int] = mapped_column(Integer, ForeignKey("usuario.id_usuario"), nullable=True)