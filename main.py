from app.core.config import Settings
from app.infrastructure.database.repository.user_repository import (
    SQLAlchemyUserRepository,
)


print(Settings.db_url)
