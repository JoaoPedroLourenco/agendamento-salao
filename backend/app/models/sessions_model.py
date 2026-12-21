from config.database import Base
from sqlalchemy import String, Integer, DateTime, ForeignKey, Boolean
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from models.usuario_model import Usuario

class UserSession(Base):
  __tablename__ = "user_session"
  id_session = Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
  user_id = Mapped[int] = mapped_column(Integer, ForeignKey("usuario.id_usuario"), nullable=False)
  token_hash = Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
  created_at = Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.now)
  expires_at = Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
  revoked = Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
