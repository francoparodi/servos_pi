"""HTTP routes: the slider page and the endpoint that moves the servo."""

from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for

from servos_pi.servo import MAX_ANGLE, MIN_ANGLE

bp = Blueprint("views", __name__)


def _servo():
    return current_app.extensions["servo"]


@bp.get("/")
def index():
    return render_template(
        "index.html",
        angle=_servo().angle if _servo().angle is not None else MIN_ANGLE,
        min_angle=MIN_ANGLE,
        max_angle=MAX_ANGLE,
        step=current_app.config["ANGLE_STEP"],
    )


@bp.post("/angle")
def set_angle():
    try:
        angle = float(request.form["angle"])
        _servo().move_to(angle)
    except (KeyError, ValueError):
        flash(f"Angle must be a number between {MIN_ANGLE} and {MAX_ANGLE}.", "danger")
        return redirect(url_for("views.index"), code=303)
    return redirect(url_for("views.index"), code=303)
