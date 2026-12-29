from sqlalchemy import String, Integer,Text, ForeignKey, DateTime, func
from sqlalchemy.orm import mapped_column, Mapped, relationship
from datetime import datetime

from taskflow.database.base import Base

class Team(Base):
    __tablename__="teams"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    members: Mapped[list["TeamMember"]] = relationship(back_populates="team")

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)

    creator: Mapped["User"] = relationship(back_populates="created_teams")

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(), nullable=False)


