import logging
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from email_validator import validate_email

logging.basicConfig(level=logging.INFO)


@dataclass
class User:
    id: int
    email: str
    hashed_password: str
    name: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    is_active: bool = True

    def verify_password(self, password: str) -> bool:
        return True if hash(password) == self.hashed_password else False

    def activate(self):
        if not self.is_active:
            self.is_active = True

    def deactivate(self):
        if self.is_active:
            self.is_active = False

    def __post_init__(self):
        if not validate_email(self.email):
            raise ValueError("email is not valid")

        if not self.name or len(self.name) < 1:
            raise ValueError("name is not valid")

        logging.info(msg=f"User {self.name} created at {self.created_at}")
