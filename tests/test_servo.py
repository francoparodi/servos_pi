import pytest

from servos_pi import gpio_stub
from servos_pi.servo import Servo, angle_to_duty_cycle


@pytest.mark.parametrize(
    ("angle", "duty_cycle"),
    [(0, 2.5), (45, 5.0), (90, 7.5), (135, 10.0), (180, 12.5)],
)
def test_angle_to_duty_cycle(angle, duty_cycle):
    assert angle_to_duty_cycle(angle) == pytest.approx(duty_cycle)


@pytest.mark.parametrize("angle", [-1, 181, 360])
def test_angle_out_of_range(angle):
    with pytest.raises(ValueError, match="between 0 and 180"):
        angle_to_duty_cycle(angle)


@pytest.fixture
def servo():
    gpio_stub.cleanup()
    servo = Servo(pin=11, settle_time=0)
    yield servo
    servo.stop()


def test_start_configures_pin(servo):
    servo.start()
    assert gpio_stub.getmode() == gpio_stub.BOARD
    assert gpio_stub._pins[11]["direction"] == gpio_stub.OUT
    assert servo._pwm.frequency == 50
    assert servo._pwm.duty_cycle == 0


def test_move_sends_pulse_then_idles(servo, monkeypatch):
    servo.start()
    duty_cycles = []
    monkeypatch.setattr(servo._pwm, "ChangeDutyCycle", duty_cycles.append)

    servo.move_to(90)

    assert duty_cycles == [7.5, 0]
    assert servo.angle == 90


def test_move_before_start_fails(servo):
    with pytest.raises(RuntimeError):
        servo.move_to(90)


def test_invalid_move_keeps_previous_angle(servo):
    servo.start()
    servo.move_to(45)
    with pytest.raises(ValueError):
        servo.move_to(200)
    assert servo.angle == 45


def test_stop_releases_pin(servo):
    servo.start()
    pwm = servo._pwm
    servo.stop()
    assert not pwm.running
    assert 11 not in gpio_stub._pins
    servo.stop()  # stopping twice is harmless
