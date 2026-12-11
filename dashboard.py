from flask import Blueprint, render_template
from flask_login import login_required, current_user


dashboard_bp = Blueprint(
    "dashboard",
    __name__
)


@dashboard_bp.route("/")
def home():

    return render_template(
        "index.html"
    )


@dashboard_bp.route("/dashboard")
@login_required
def dashboard():

    from models.scan import Scan

    scans = Scan.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Scan.created_at.desc()
    ).all()

    total_checks = len(scans)

    high_risk = sum(
        1 for scan in scans
        if scan.risk_score >= 60
    )

    safe_jobs = sum(
        1 for scan in scans
        if scan.risk_score < 30
    )

    average_risk = (
        round(
            sum(scan.risk_score for scan in scans)
            / total_checks
        )
        if total_checks > 0
        else 0
    )

    recent_scans = scans[:5]

    return render_template(
        "dashboard.html",
        user=current_user,
        total_checks=total_checks,
        high_risk=high_risk,
        safe_jobs=safe_jobs,
        average_risk=average_risk,
        recent_scans=recent_scans
    )