from app.config.database import Base

from sqlalchemy import String, Integer, Enum as SQLAlchemyEnum, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from enum import Enum
from datetime import datetime


class FuncoesUsuario(Enum):
    CLIENTE = 'CLIENTE'
    FUNCIONARIO = 'FUNCIONARIO'
    ADMIN = 'ADMIN'


class Usuario(Base):
    __tablename__ = "usuario"

    id_usuario: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    nome: Mapped[str] = mapped_column(String(255), nullable=False)
    sobrenome: Mapped[str] = mapped_column(String(255), nullable=False)
    telefone: Mapped[str] = mapped_column(String(15), nullable=False)
    senha_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    funcao_usuario: Mapped[FuncoesUsuario] = mapped_column(SQLAlchemyEnum(FuncoesUsuario),nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.now)