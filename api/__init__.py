from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.app import LoquilloWallet


class LoquilloWalletAPI:
    def __init__(self, app: LoquilloWallet):
        self.__app = app
        self.__database = app.get_database()
        self.__crud = app.get_crud()

    def install(self):
        pass
