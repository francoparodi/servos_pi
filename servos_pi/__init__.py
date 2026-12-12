"""Servos Pi: position a servo motor from a web slider on a Raspberry Pi."""

from __future__ import annotations

import atexit
import logging

from flask import Flask

from servos_pi import views
from servos_pi.config import Config
from servos_pi.servo import Servo

__version__ = "1.0.0"

LOG_FORMAT = "%(asctime)s %(levelname)s %(name)s: %(message)s"


def create_app(config: type[Config] = Config) -> Flask:
    """Application factory."""
    logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)

    app = Flask(__name__)
    app.config.from_object(config)

    servo = Servo(app.config["SERVO_PIN"], settle_time=app.config["SERVO_SETTLE_TIME"])
    servo.start()
    atexit.register(servo.stop)
    app.extensions["servo"] = servo

    app.register_blueprint(views.bp)
    return app
