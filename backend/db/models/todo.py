from db.base import Base
from sqlalchemy import Integer, String, Boolean, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from core.enums import Priority

class TodoORM(Base):
    __tablename__ = "todos"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    title: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str | None] = mapped_column(String, index=True, nullable=True)
    priority: Mapped[Priority] = mapped_column(Enum(Priority), index=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)