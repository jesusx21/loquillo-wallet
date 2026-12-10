from uuid import UUID

from database.stores.errors import EmailAlreadyExists, NotFound, UserNotFound
from database.stores.sql.store import SQLStore
from database.tables import Users
from domain.entities import User
from domain.entities.password import Password


class SQLUsersStore(SQLStore):
    def __init__(self, database: object):
        super().__init__(database, Users)

    async def create(self, user: User):
        try:
            await self._find_one(email=user.email)

            raise EmailAlreadyExists(user.email)
        except NotFound:
            pass

        return await self._create(
            names=user.names,
            last_names=user.last_names,
            email=user.email,
            password_hash=user.password.hash if user.password else None,
            password_salt=user.password.salt if user.password else None
        )

    async def find_by_id(self, user_id: UUID) -> User:
        try:
            return await self._find_by_id(user_id)
        except NotFound as error:
            raise UserNotFound(user_id) from error

    def _build_entity(self, **kwargs) -> User:
        password = Password(
            hash=kwargs['password_hash'],
            salt=kwargs['password_salt']
        )
        user = User(
            id=kwargs['id'],
            names=kwargs['names'],
            last_names=kwargs['last_names'],
            email=kwargs['email'],
            created_at=kwargs['created_at'],
            updated_at=kwargs['updated_at']
        )

        user.set_password(password)

        return user
