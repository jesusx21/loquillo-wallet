from falcon import Request, Response, HTTP_CREATED
from falcon.media.validators import jsonschema

from .schemas import sign_up_schema
from app.errors import HTTPInternalServerError, HTTPConflict
from database.stores import Database
from domain.crud import CRUD
from domain.entities import User
from domain.use_cases import CreateUser
from domain.use_cases.errors import EmailAlreadyUsed


class SignUp:
    def __init__(self, database: Database, crud: CRUD):
        self.__database = database
        self.__crud = crud

    @jsonschema.validate(sign_up_schema)
    async def on_post(self, req: Request, resp: Response):
        data = await req.media

        createUser = CreateUser(
            self.__database,
            self.__crud,
            data.get('name'),
            data.get('lastName'),
            data.get('email'),
            data.get('password')
        )

        try:
            user = await createUser.execute()
        except EmailAlreadyUsed:
            raise HTTPConflict('EMAIL_ALREADY_USED')
        except Exception as error:
            raise HTTPInternalServerError(cause=error)

        resp.status = HTTP_CREATED
        resp.media = await self._format_user(user)

    async def _format_user(self, user: User):
        return {
            'id': str(user.id),
            'name': user.names,
            'lastName': user.last_names,
            'email': user.email,
            'createdAt': str(user.created_at),
            'updatedAt': str(user.updated_at)
        }
