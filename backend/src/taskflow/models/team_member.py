from sqlalchemy import Integer, ForeignKey,DateTime, func, Enum as SQLAlchemyEnum, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from datetime import datetime

from taskflow.database.base import Base
from taskflow.core.enums import TeamRole

class TeamMember(Base):
    __tablename__="team_member"

    __table_args__ = (
        UniqueConstraint("team_id","user_id", name="uq_team_user"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index= True)

    team_id: Mapped[int] = mapped_column(Integer, ForeignKey("teams.id"), nullable=False)
    team: Mapped["Team"] = relationship(back_populates="members")

    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    user: Mapped["User"] = relationship(back_populates="team_memberships")

    role: Mapped[TeamRole] = mapped_column(SQLAlchemyEnum(TeamRole, name="team_role",values_callable=lambda enum_cls: [e.value for e in enum_cls]),default=TeamRole.MEMBER, nullable=False)

    joined_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)