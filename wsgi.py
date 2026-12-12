"""WSGI entry point, e.g. ``gunicorn -w 1 -b 0.0.0.0:8080 wsgi:app``."""

from servos_pi import create_app

app = create_app()

if __name__ == "__main__":
    # Development server only; listens on all interfaces so the page is
    # reachable from other devices on the LAN.
    app.run(host="0.0.0.0", port=5000)
