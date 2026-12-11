from flask import Blueprint, render_template
from flask_login import login_required, current_user

from models.report import ScamReport


my_scam_reports_bp = Blueprint(
    "my_scam_reports",
    __name__,
    url_prefix="/my-scam-reports"
)


@my_scam_reports_bp.route("/")
@login_required
def my_scam_reports():

    reports = (
        ScamReport.query
        .filter_by(user_id=current_user.id)
        .order_by(
            ScamReport.created_at.desc()
        )
        .all()
    )

    return render_template(
        "my_scam_reports.html",
        reports=reports
    )