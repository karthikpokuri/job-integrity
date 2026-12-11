from flask import Blueprint, render_template
from flask_login import login_required


safety_center_bp = Blueprint(
    "safety_center",
    __name__,
    url_prefix="/safety-center"
)


@safety_center_bp.route("/")
@login_required
def safety_center():

    return render_template(
        "safety_center.html"
    )