import pytest

from servos_pi import create_app, gpio_stub
from servos_pi.config import TestConfig


@pytest.fixture
def app():
    gpio_stub.cleanup()
    app = create_app(TestConfig)
    yield app
    app.extensions["servo"].stop()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def servo(app):
    return app.extensions["servo"]
