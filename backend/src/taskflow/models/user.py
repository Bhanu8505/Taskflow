from sqlalchemy import String, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum as SQLAlchemyEnum

from taskflow.database.base import Base
from taskflow.core.enums import UserRole

class User(Base):
    __tablename__="users"

    id: Mapped[int] = mapped_column(Integer, primary_key= True, index= True)

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable= False, index= True)

    hashed_password: Mapped[str] = mapped_column(String(255), nullable= False)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable= False)
    
    role: Mapped[UserRole] = mapped_column(SQLAlchemyEnum(UserRole, name="user_role",values_callable=lambda enum_cls: [e.value for e in enum_cls]),default=UserRole.USER, nullable=False)

    created_teams: Mapped[list["Team"]] = relationship(back_populates="creator")

    team_memberships: Mapped[list["TeamMember"]] = relationship(
    back_populates="user"
)