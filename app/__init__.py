from api import LoquilloWalletAPI
from app.app import LoquilloWallet


def create_app(config):
    app = LoquilloWallet(config)
    loquillo_wallet_api = LoquilloWalletAPI(app)

    loquillo_wallet_api.install()

    return app
