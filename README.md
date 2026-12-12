# Servos Pi

[![CI](https://github.com/francoparodi/servos_pi/actions/workflows/ci.yml/badge.svg)](https://github.com/francoparodi/servos_pi/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A Flask web application running on a [Raspberry Pi](https://www.raspberrypi.com/)
that positions a micro servo (SG90) from a slider in the browser.

## How it works

The servo is driven with 50 Hz software PWM. The pulse width sets the angle:
about 0.5 ms for 0° and 2.5 ms for 180°, i.e. a duty cycle between 2.5 % and
12.5 %:

```
duty_cycle = 2.5 + 10 × angle / 180
```

After each move the pulse is turned off: the servo holds its position and does
not jitter while idle.

- **`servos_pi/servo.py`** – `Servo` class (setup, move, cleanup) and the
  angle → duty cycle conversion. Moves are serialized with a lock because
  Flask may serve requests on several threads.
- **`servos_pi/views.py`** – the slider page and `POST /angle`, which follows
  the Post/Redirect/Get pattern and reports invalid input with a flash message.
- **`servos_pi/hardware.py`** – imports `RPi.GPIO` when available and falls
  back to an in-memory stub (`gpio_stub.py`) otherwise.

## Hardware

| SG90 wire        | Raspberry Pi            |
| ---------------- | ----------------------- |
| Brown (GND)      | GND (pin 6)             |
| Red (+5 V)       | 5 V (pin 2)             |
| Orange (signal)  | GPIO 17 (physical pin 11) |

![Wiring diagram](docs/servos_pi_schema.png)

The Fritzing source is in [`docs/servos_pi.fzz`](docs/servos_pi.fzz).

## Getting started

Requires Python 3.10 or later.

```sh
git clone https://github.com/francoparodi/servos_pi.git
cd servos_pi
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[pi]"      # on the Raspberry Pi
# pip install -e ".[dev]"   # on a development machine (no GPIO needed)
python wsgi.py              # http://raspberrypi.local:5000
```

### Production

Use a **single** worker: the servo is a physical resource owned by one process.

```sh
SECRET_KEY=change-me gunicorn -w 1 --threads 4 -b 0.0.0.0:8080 wsgi:app
```

### Configuration

| Variable            | Default | Description                                       |
| ------------------- | ------- | ------------------------------------------------- |
| `SECRET_KEY`        | random  | Flask secret key (used by flash messages).        |
| `SERVO_PIN`         | `11`    | Physical (BOARD) pin of the servo signal line.    |
| `SERVO_SETTLE_TIME` | `0.5`   | Seconds the pulse is kept active on each move.    |

## Development

```sh
pip install -e ".[dev]"
pre-commit install
pytest --cov
```

## License

Released under the [MIT License](LICENSE).
