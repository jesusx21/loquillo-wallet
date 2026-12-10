from __future__ import annotations
from typing import TYPE_CHECKING

from .v1.sign_up import SignUp

if TYPE_CHECKING:
    from app.app import LoquilloWallet


class LoquilloWalletAPI:
    def __init__(self, app: LoquilloWallet):
        self.__app = app
        self.__database = app.get_database()
        self.__crud = app.get_crud()

    def install(self):
        signUp = SignUp(self.__database, self.__crud)

        self.__app.register_resource('sign-up', signUp)
