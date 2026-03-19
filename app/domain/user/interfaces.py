from abc import ABC, abstractmethod
from typing import Optional
from app.domain.user.entities import User


class UserRepository(ABC):
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        "Get User by email - returns domain User or None"
        pass

    @abstractmethod
    async def create(self, user: User) -> User:
        "Save new user - returns domain User with ID"
        pass
