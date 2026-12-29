from enum import Enum

class UserRole(str, Enum):
    USER="user"
    ADMIN="admin"

class TeamRole(str, Enum):
    OWNER = "owner"
    ADMIN = "admin"
    MEMBER = "member"