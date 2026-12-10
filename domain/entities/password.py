import hashlib
import secrets


class Password:
    def __init__(self, hash=None, salt=None):
        self._hash = hash
        self._salt = salt

    @property
    def hash(self):
        return self._hash

    @property
    def salt(self):
        return self._salt

    def encode(self, password):
        self._salt = secrets.token_hex(32)
        self._hash = hashlib.sha256(
            f'{password}{self._salt}'.encode()
        ).hexdigest()

    def is_password_match(self, password):
        password_hash = hashlib.sha256(
            f'{password}{self._salt}'.encode()
        ).hexdigest()

        return self._hash == password_hash
