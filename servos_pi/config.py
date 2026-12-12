"""Application configuration, overridable through environment variables."""

import os
import secrets


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", secrets.token_hex(32))

    # Physical (BOARD) pin wired to the servo signal line.
    SERVO_PIN = int(os.environ.get("SERVO_PIN", "11"))

    # Seconds to keep the pulse active so the servo reaches its target.
    SERVO_SETTLE_TIME = float(os.environ.get("SERVO_SETTLE_TIME", "0.5"))

    # Angles offered by the slider.
    ANGLE_STEP = 45


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test"
    SERVO_SETTLE_TIME = 0
