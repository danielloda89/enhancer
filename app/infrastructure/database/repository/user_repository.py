from dataclasses import asdict
from typing import Optional


from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text, select, update
from app.domain.user.entities import User as DomainUser, User
from app.domain.user.interfaces import UserRepository
from app.infrastructure.database.models.user import User as UserModel


class SQLAlchemyUserRepository(UserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user: DomainUser) -> DomainUser | None:
        db_user_to_add = UserModel(
            email=user.email,
            hashed_password=user.hashed_password,
            name=user.name,
            is_active=user.is_active,
        )
        self.session.add(db_user_to_add)
        await self.session.commit()
        await self.session.refresh(db_user_to_add)
        return self._to_domain_user(db_user_to_add)

    @staticmethod
    def _to_domain_user(db_user: UserModel) -> DomainUser:
        return DomainUser(
            id=db_user.id,
            email=db_user.email,
            hashed_password=db_user.hashed_password,
            name=db_user.name,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at,
            is_active=db_user.is_active,
        )

    async def get_by_id(self, user_id: int) -> DomainUser | None:
        result = await self.session.execute(
            select(UserModel).where(UserModel.id == user_id)
        )
        user_by_id = result.scalar_one_or_none()
        if user_by_id:
            return self._to_domain_user(user_by_id)

        return None

    async def update(self, user: DomainUser) -> DomainUser | None:
        user_update = asdict(user)
        user_update.pop("id", None)

        await self.session.execute(
            update(UserModel).where(UserModel.id == user.id).values(**user_update)
        )
        await self.session.commit()

        return await self.get_by_id(user.id)

    async def delete(self, user: DomainUser) -> DomainUser | None:
        id = user.id
        await self.session.delete(user)
        await self.session.commit()


