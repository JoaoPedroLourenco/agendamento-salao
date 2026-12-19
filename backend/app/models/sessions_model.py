from config.database import Base
from sqlalchemy import String, Integer, Enum, DateTime, ForeignKey, Boolean
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from models.usuario_model import Usuario

class UserSession(Base):
  __tablename__ = "user_session"
  id_session = Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
  user_id = Mapped[int] = mapped_column(Integer, ForeignKey("Usuario.id_usuario"), nullable=False)
  token_hash = Mapped[str] = mapped_column(String(255), nullable=False)
  created_at = Mapped[datetime] = mapped_column(DateTime, nullable=False)
  expired_at = Mapped[datetime] = mapped_column(DateTime, nullable=False)
  revoked = Mapped[bool] = mapped_column(Boolean, nullable=False)
