from datetime import datetime
from uuid import UUID

from .entity import Entity
from .password import Password


class User(Entity):
    def __init__(
        self,
        names: str,
        last_names: str,
        email: str,
        id: UUID | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        super().__init__(id, created_at, updated_at)

        self.names = names
        self.last_names = last_names
        self.email = email

        self._password = None

    @property
    def password(self):
        return self._password

    def add_password(self, password: str):
        self._password = Password()
        self._password.encode(password)

    def set_password(self, password: Password):
        self._password = password

    def is_password_match(self, password: str) -> bool:
        if not self._password:
            return False

        return self._password.is_password_match(password)
