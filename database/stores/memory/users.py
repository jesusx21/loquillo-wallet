from uuid import UUID

from database.stores.errors import EmailAlreadyExists, NotFound, UserNotFound
from database.stores.memory.store import MemoryStore
from domain.entities import User


class MemoryUsersStore(MemoryStore[User]):
    async def create(self, user: User):
        try:
            await self._find_one(email=user.email)

            raise EmailAlreadyExists(user.email)
        except NotFound:
            pass

        return await super().create(user)

    async def update(self, user: User):
        try:
            return await super().update(user)
        except NotFound as error:
            raise UserNotFound(user.id) from error

    async def find_by_id(self, id: UUID):
        try:
            return await super().find_by_id(id)
        except NotFound as error:
            raise UserNotFound(id) from error
