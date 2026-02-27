from sqlalchemy import Table, Column, ForeignKey
from app.db.base import Base


role_permissions = Table(
    "role_permissions",
    Base.metadata,
    Column("role_id", ForeignKey("roles.id"), primary_key=True),
    Column("permission_id", ForeignKey("permissions.id"), primary_key=True),
)

from app.models.user import User
from app.models.role import Role
from app.models.permission import Permission
from app.models.user_role import user_roles