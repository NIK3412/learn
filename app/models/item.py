
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Boolean
from app.core.database import Base
    
class Tasks(Base):
    __tablename__ = "tasks"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str|None] = mapped_column(String(1024), nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)