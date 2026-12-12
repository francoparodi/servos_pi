# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-12

### Added
- `Servo` class encapsulating PWM setup, movement and cleanup, with a lock
  that serializes concurrent requests.
- `angle_to_duty_cycle`: linear angle → duty cycle conversion with range
  validation, replacing the hard-coded lookup table.
- In-memory `RPi.GPIO` stub so the app runs and is tested on any machine.
- Validation of the submitted angle with a user-facing error message.
- Test suite (pytest) for the conversion, the servo driver and the routes.
- Tooling: `pyproject.toml`, Ruff (lint and format), pre-commit hooks,
  EditorConfig, GitHub Actions CI and Dependabot.

### Changed
- Package renamed from `flaskr` to `servos_pi`.
- GPIO is initialised by the application factory instead of at import time,
  and released with `atexit`.
- The form now posts to `/angle` and follows the Post/Redirect/Get pattern.
- Servo pin, settle time and secret key configurable via environment variables.
- Upgraded to Flask 3 and Bootstrap 5; vendored noUiSlider moved to
  `static/vendor/`.
- Standard `logging` replaces the custom file logger in `/var/tmp`.

### Fixed
- 0° was mapped to a 0 % duty cycle (no pulse), so the servo never moved to
  its minimum position.
- `servo.stop` was referenced but never called on shutdown.

### Removed
- `fake-rpi` dependency and unused pinned packages (numpy, pylint, ...).

## [0.1.0] - 2020-05-16

### Added
- First version: web slider driving an SG90 servo in 45° steps.

[1.0.0]: https://github.com/francoparodi/servos_pi/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/francoparodi/servos_pi/releases/tag/v0.1.0
