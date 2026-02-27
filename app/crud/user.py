from typing import Sequence, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

from app.models.user import User
from app.models.role import Role

async def get_user(db: AsyncSession, user_id: int) -> Optional[User]:
    result = await db.execute(select(User).options(selectinload(User.roles)).where(User.id == user_id))
    return result.scalar_one_or_none()


async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()


async def get_users(db: AsyncSession, skip: int = 0, limit: int = 100) -> Sequence[User]:
    result = await db.execute(select(User).options(selectinload(User.roles)).offset(skip).limit(limit))
    users = result.scalars().all()

    for user in users:
        print(user)  # Should already be populated

    return users

async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    # Fetch roles
    roles = []
    if user_in.role_ids:
        result = await db.execute(
            select(Role).where(Role.id.in_(user_in.role_ids))
        )
        roles = result.scalars().all()

    # Create user
    user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        is_active=user_in.is_active,
        roles=roles,  # attach many-to-many
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)

    return user

async def update_user(db: AsyncSession, db_obj: User, user_in: UserUpdate) -> User:
    update_data = user_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)

    await db.commit()
    await db.refresh(db_obj)
    return db_obj


async def delete_user(db: AsyncSession, db_obj: User) -> None:
    await db.delete(db_obj)
    await db.commit()

