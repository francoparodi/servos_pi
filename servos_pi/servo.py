"""Drive a hobby servo (e.g. SG90) with software PWM."""

from __future__ import annotations

import logging
import threading
import time

from servos_pi.hardware import GPIO

logger = logging.getLogger(__name__)

MIN_ANGLE = 0
MAX_ANGLE = 180


def angle_to_duty_cycle(angle: float, min_duty: float = 2.5, max_duty: float = 12.5) -> float:
    """Convert an angle in degrees into a PWM duty cycle percentage.

    At 50 Hz one period lasts 20 ms; an SG90 expects a pulse between roughly
    0.5 ms (0 degrees, 2.5 %) and 2.5 ms (180 degrees, 12.5 %).
    """
    if not MIN_ANGLE <= angle <= MAX_ANGLE:
        raise ValueError(f"angle must be between {MIN_ANGLE} and {MAX_ANGLE}, got {angle}")
    return min_duty + (max_duty - min_duty) * angle / MAX_ANGLE


class Servo:
    """A servo connected to a single PWM-capable pin.

    After each move the pulse is switched off: the servo holds its position
    mechanically and does not jitter while idle.
    """

    FREQUENCY_HZ = 50

    def __init__(self, pin: int, settle_time: float = 0.5) -> None:
        self.pin = pin
        self.settle_time = settle_time
        self.angle: float | None = None
        self._pwm = None
        self._lock = threading.Lock()

    def start(self) -> None:
        """Configure the pin and start PWM with no pulse (idempotent)."""
        if self._pwm is not None:
            return
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.pin, GPIO.OUT)
        self._pwm = GPIO.PWM(self.pin, self.FREQUENCY_HZ)
        self._pwm.start(0)
        logger.info("Servo ready on pin %s", self.pin)

    def move_to(self, angle: float) -> None:
        """Rotate to ``angle`` degrees and wait for the servo to get there."""
        duty_cycle = angle_to_duty_cycle(angle)
        if self._pwm is None:
            raise RuntimeError("Servo.start() must be called before moving the servo")
        # Requests from concurrent HTTP threads are serialized.
        with self._lock:
            self._pwm.ChangeDutyCycle(duty_cycle)
            time.sleep(self.settle_time)
            self._pwm.ChangeDutyCycle(0)
            self.angle = angle
        logger.debug("Servo on pin %s moved to %s degrees", self.pin, angle)

    def stop(self) -> None:
        """Stop PWM and release the pin."""
        if self._pwm is None:
            return
        self._pwm.stop()
        GPIO.cleanup(self.pin)
        self._pwm = None
