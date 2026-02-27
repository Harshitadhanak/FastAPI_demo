from sqlalchemy import Table, Column, Integer, ForeignKey
from app.db.base import Base
from typing import Optional, List, TYPE_CHECKING
if TYPE_CHECKING:
    from app.models.user import User
    from app.models.role import Role

user_roles = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id",ondelete="CASCADE",onupdate="CASCADE"), primary_key=True),
    Column("role_id", Integer, ForeignKey("roles.id",ondelete="CASCADE",onupdate="CASCADE"), primary_key=True),
)